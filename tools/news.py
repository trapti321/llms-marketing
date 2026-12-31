"""LLM News section for llmsmarketing.com (/llm-news/).

News posts live at /llm-news/<slug>/index.html (not under /blog/). The hub at
/llm-news/ lists every story, newest first. To publish a story, add its slug to
the TOP of NEWS and run:

    python3 tools/news.py

It rewrites, idempotently:
  * the hub's story cards (between <!-- news:cards:start/end -->) and its ItemList schema
  * each post's "Keep reading" rail (3 other stories)
  * each post's "More LLM news" block (between <!-- news:start/end -->), up to 6 other stories
"""
import html
import json
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(REPO)
SITE = "https://llmsmarketing.com"

# Newest first.
NEWS = [
    "amazon-ergo-open-weight-model",
    "enterprise-ai-agents-2027",
    "prompt-engineering-for-content",
    "llm-release-timeline-2026",
    "future-of-large-language-models",
    "pratham-llm-indian-army",
    "n1n-llm-api-gateway-launch",
    "lecun-109m-text-jepa-study",
    "multi-llm-semantic-collapse-study",
    "how-to-reduce-llm-hallucinations",
    "india-ai-developer-base",
    "indiaai-foundation-model-startups-second-cohort",
]

esc = lambda s: html.escape(s, quote=True)


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(p, s):
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


def info(slug):
    s = read(f"llm-news/{slug}/index.html")
    h1 = re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1)).strip()
    desc = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    date = re.search(r'"datePublished":\s*"([\d-]+)', s)
    return {"slug": slug, "url": f"/llm-news/{slug}/", "h1": html.unescape(h1),
            "desc": html.unescape(desc), "date": date.group(1) if date else ""}


def nice_date(d):
    import datetime
    try:
        return datetime.date.fromisoformat(d).strftime("%B %-d, %Y")
    except ValueError:
        return ""


def main():
    items = [info(s) for s in NEWS]

    # Hub cards + ItemList
    hub = "llm-news/index.html"
    s = read(hub)
    cards = "\n".join(f'''          <a href="{x["url"]}" class="svc-card reveal-fade-up">
            <span class="num-card-num">{nice_date(x["date"])}</span>
            <h3>{esc(x["h1"])}</h3>
            <p>{esc(x["desc"])}</p>
            <span class="link-arrow">Read the story <span>→</span></span>
          </a>''' for x in items)
    s, n = re.subn(r"(<!-- news:cards:start -->).*?(\n\s*<!-- news:cards:end -->)",
                   lambda m: m.group(1) + "\n" + cards + m.group(2), s, count=1, flags=re.S)
    assert n == 1, "hub card markers missing"

    def fix_ld(m):
        data = json.loads(m.group(2))
        for node in data.get("@graph", [data]):
            if node.get("@type") == "CollectionPage":
                node["mainEntity"] = {"@type": "ItemList", "itemListElement": [
                    {"@type": "ListItem", "position": i + 1, "url": SITE + x["url"], "name": x["h1"]}
                    for i, x in enumerate(items)]}
        return m.group(1) + json.dumps(data, indent=2, ensure_ascii=False) + m.group(3)
    s = re.sub(r'(<script type="application/ld\+json">\s*)(.*?)(\s*</script>)', fix_ld, s, flags=re.S)
    write(hub, s)

    # Per-post rail + More LLM news block
    for x in items:
        p = f"llm-news/{x['slug']}/index.html"
        s = read(p)
        others = [o for o in items if o["slug"] != x["slug"]]
        rail = "\n".join(f'            <li><a href="{o["url"]}">{esc(o["h1"])}</a></li>' for o in others[:3])
        s = re.sub(r'(<p class="rail-heading">Keep reading</p>\s*<ul class="rail-list">\n).*?(\n\s*</ul>)',
                   lambda m: m.group(1) + rail + m.group(2), s, count=1, flags=re.S)
        lis = "\n".join(f'          <li><a href="{o["url"]}">{esc(o["h1"])}</a></li>' for o in others[:6])
        block = f'''<!-- news:start -->
      <aside class="silo-nav" aria-labelledby="news-nav-title">
        <p class="silo-eyebrow">LLM News</p>
        <h2 id="news-nav-title">More <a href="/llm-news/">LLM news</a></h2>
        <ul class="silo-list">
{lis}
        </ul>
        <p class="silo-links"><span>Related:</span> <a href="/services/generative-engine-optimization/">Generative Engine Optimization</a> · <a href="/services/ai-search-visibility/">AI Search Visibility</a> · <a href="/llm-news/" class="silo-all">All LLM news →</a></p>
      </aside>
      <!-- news:end -->'''
        s, n = re.subn(r"<!-- news:start -->.*?<!-- news:end -->", lambda m: block, s, count=1, flags=re.S)
        assert n == 1, f"news block markers missing in {p}"
        write(p, s)
    print(f"llm-news: {len(items)} stories")


if __name__ == "__main__":
    main()
