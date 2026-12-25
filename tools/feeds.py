"""Build RSS feeds and the Google News sitemap from the published articles.

Run after every publish (it is idempotent):

    python3 tools/feeds.py

It writes, at the repo root AND in public/ (both deploys serve them):
  * feed.xml            newest 50 articles across /blog/, /llm-news/ and /report/
  * llm-news/feed.xml   newest 50 LLM News stories
  * news-sitemap.xml    Google News sitemap: /llm-news/ stories published in the last 2 days
                        (Google asks for only the last 2 days; older stories stay in sitemap.xml)
It also adds the feed <link rel="alternate"> tags to every page head, the
max-image-preview:large robots meta where an article is missing it, and the
news sitemap line to robots.txt.
"""
import datetime as dt
import glob
import html
import json
import os
import re
from email.utils import format_datetime
from xml.sax.saxutils import escape

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(REPO)
SITE = "https://llmsmarketing.com"
NAME = "LLM's Marketing"
TODAY = dt.date.fromisoformat(os.environ.get("TODAY", dt.date.today().isoformat()))
FEED_TAGS = (
    f'<link rel="alternate" type="application/rss+xml" title="{NAME}: articles" href="{SITE}/feed.xml">\n'
    f'  <link rel="alternate" type="application/rss+xml" title="{NAME}: LLM News" href="{SITE}/llm-news/feed.xml">'
)


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(p, s):
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


def meta(s, attr, key):
    m = re.search(rf'<meta {attr}="{re.escape(key)}" content="([^"]*)"', s)
    return html.unescape(m.group(1)) if m else ""


def jsonld_article(s):
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            data = json.loads(m.group(1))
        except ValueError:
            continue
        stack = [data]
        while stack:
            o = stack.pop()
            if isinstance(o, list):
                stack.extend(o)
            elif isinstance(o, dict):
                t = o.get("@type")
                t = t if isinstance(t, list) else [t]
                if any(x in ("BlogPosting", "NewsArticle", "Article", "Report", "ScholarlyArticle") for x in t):
                    return o
                stack.extend(v for v in o.values() if isinstance(v, (dict, list)))
    return {}


def articles():
    out = []
    files = glob.glob("blog/*/index.html") + glob.glob("llm-news/*/index.html") + glob.glob("report/*/index.html")
    for f in files:
        if "/category/" in f:
            continue
        s = read(f)
        if 'http-equiv="refresh"' in s or re.search(r'<meta name="robots" content="[^"]*noindex', s):
            continue
        a = jsonld_article(s)
        pub = str(a.get("datePublished", ""))[:10]
        if not re.match(r"\d{4}-\d{2}-\d{2}$", pub):
            continue
        mod = str(a.get("dateModified", pub))[:10] or pub
        title = meta(s, "property", "og:title") or html.unescape(re.search(r"<title>(.*?)</title>", s, re.S).group(1))
        title = re.sub(r"\s*\|\s*LLM.s Marketing\s*$", "", title).strip()
        out.append({
            "url": SITE + "/" + f[: -len("index.html")],
            "section": f.split("/")[0],
            "title": title,
            "desc": meta(s, "name", "description"),
            "image": meta(s, "property", "og:image"),
            "pub": pub,
            "mod": mod if re.match(r"\d{4}-\d{2}-\d{2}$", mod) else pub,
        })
    out.sort(key=lambda x: (x["pub"], x["url"]), reverse=True)
    return out


def rfc822(day):
    d = dt.datetime.combine(dt.date.fromisoformat(day), dt.time(9, 0), dt.timezone(dt.timedelta(hours=-5)))
    return format_datetime(d)


def rss(items, title, link, self_url, desc):
    body = []
    for it in items[:50]:
        img = ""
        if it["image"]:
            img = (f'\n      <media:content url="{escape(it["image"])}" medium="image" width="1600" height="900"/>'
                   f'\n      <enclosure url="{escape(it["image"])}" type="image/jpeg" length="0"/>')
        body.append(f"""    <item>
      <title>{escape(it["title"])}</title>
      <link>{escape(it["url"])}</link>
      <guid isPermaLink="true">{escape(it["url"])}</guid>
      <description>{escape(it["desc"])}</description>
      <dc:creator>Mohd Adil Kazmi</dc:creator>
      <pubDate>{rfc822(it["pub"])}</pubDate>{img}
    </item>""")
    last = rfc822(max((i["mod"] for i in items), default=TODAY.isoformat()))
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:media="http://search.yahoo.com/mrss/">
  <channel>
    <title>{escape(title)}</title>
    <link>{escape(link)}</link>
    <atom:link href="{escape(self_url)}" rel="self" type="application/rss+xml"/>
    <description>{escape(desc)}</description>
    <language>en-us</language>
    <lastBuildDate>{last}</lastBuildDate>
    <image>
      <url>{SITE}/icon-192.png</url>
      <title>{escape(title)}</title>
      <link>{escape(link)}</link>
    </image>
{chr(10).join(body)}
  </channel>
</rss>
"""


def news_sitemap(items):
    cutoff = TODAY - dt.timedelta(days=2)
    urls = []
    for it in items:
        if it["section"] != "llm-news" or dt.date.fromisoformat(it["pub"]) < cutoff:
            continue
        urls.append(f"""  <url>
    <loc>{escape(it["url"])}</loc>
    <news:news>
      <news:publication>
        <news:name>{escape(NAME)}</news:name>
        <news:language>en</news:language>
      </news:publication>
      <news:publication_date>{it["pub"]}</news:publication_date>
      <news:title>{escape(it["title"])}</news:title>
    </news:news>
  </url>""")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n'
            + "\n".join(urls) + ("\n" if urls else "") + "</urlset>\n"), len(urls)


def patch_heads():
    changed = 0
    for f in glob.glob("**/index.html", recursive=True):
        if f.startswith(("dist/", "node_modules/", "public/")):
            continue
        s = read(f)
        if 'http-equiv="refresh"' in s:
            continue
        o = s
        if "/feed.xml" not in s:
            s = re.sub(r'(<link rel="canonical"[^>]*>)', lambda m: m.group(1) + "\n  " + FEED_TAGS, s, count=1)
        is_article = f.startswith(("blog/", "llm-news/", "report/")) and "/category/" not in f
        if is_article and '<meta name="robots"' not in s:
            s = re.sub(r'(<meta name="viewport"[^>]*>)',
                       lambda m: m.group(1) + '\n  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">',
                       s, count=1)
        if s != o:
            write(f, s)
            changed += 1
    return changed


def main():
    items = articles()
    news = [i for i in items if i["section"] == "llm-news"]
    site_feed = rss(items, f"{NAME}: AI search, GEO and LLM marketing", SITE + "/", SITE + "/feed.xml",
                    "Guides, original research and LLM news on getting found and cited in Google AI Mode, ChatGPT, Gemini and other AI search.")
    news_feed = rss(news, f"{NAME}: LLM News", SITE + "/llm-news/", SITE + "/llm-news/feed.xml",
                    "Original analysis of LLM news, model releases, events and new AI features, and what each means for marketers.")
    nsm, n = news_sitemap(items)
    for base in ("", "public/"):
        write(base + "feed.xml", site_feed)
        write(base + "llm-news/feed.xml", news_feed)
        write(base + "news-sitemap.xml", nsm)
    for rp in ("robots.txt", "public/robots.txt"):
        if os.path.exists(rp):
            r = read(rp)
            if "news-sitemap.xml" not in r:
                r = r.rstrip("\n") + f"\nSitemap: {SITE}/news-sitemap.xml\n"
                write(rp, r)
    print(f"feed items: {min(len(items), 50)} of {len(items)}; news feed: {min(len(news), 50)}; "
          f"news sitemap: {n} stories; heads patched: {patch_heads()}")


if __name__ == "__main__":
    main()
