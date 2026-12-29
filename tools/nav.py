"""Rewrite the main navigation on every page with the dropdown header.

To add a future page, append it to SERVICES / INDUSTRIES / LOCATIONS / ABOUT and re-run.
"""
import glob, re, sys, os

os.chdir(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

SERVICES = [
    ("/services/seo/", "SEO Services", "Full SEO program for Google and AI answers"),
    ("/services/local-seo/", "Local SEO", "Win the map pack and local AI answers"),
    ("/services/seo-audit/", "SEO Audit", "A prioritized fix list for Google and AI"),
    ("/services/technical-seo/", "Technical SEO", "Crawling, indexing, speed and schema fixed"),
    ("/services/link-building/", "Link Building", "White-hat links, digital PR and mentions"),
    ("/services/enterprise-seo/", "Enterprise SEO", "SEO for large sites and many teams"),
    ("/services/national-seo/", "National SEO", "Rank across the US, not just one city"),
    ("/services/youtube-seo/", "YouTube SEO", "Videos found on YouTube, Google and AI"),
    ("/services/fractional-cmo/", "Fractional CMO", "Senior marketing leadership, part time"),
    ("/services/fractional-marketing-agency/", "Fractional Marketing Agency", "A part-time senior marketing team on one retainer"),
    ("/services/growth-marketing-consultant/", "Growth Marketing Consultant", "Hands-on growth advisor for startups"),
    ("/services/content-marketing/", "Content Marketing", "Content that ranks on Google and gets cited by AI"),
    ("/services/social-media-marketing/", "Social Media Marketing", "Organic and paid social, tied to search"),
    ("/services/white-label-seo/", "White Label SEO", "Resell SEO and AI search under your brand"),
    ("/services/reddit-marketing-agency/", "Reddit Marketing Agency", "Compliant posts, comments, AMAs and Reddit Ads"),
    ("/services/chatgpt-ads-agency/", "ChatGPT Ads Agency", "Plan, launch and measure ads inside ChatGPT"),
    ("/services/fintech-seo/", "Fintech SEO", "SEO and AI visibility for fintech and neobanks"),
    ("/services/white-label-aeo/", "White Label AEO", "Resell AI search optimization under your brand"),
    ("/services/b2b-seo/", "B2B SEO", "SEO and AI shortlists for SaaS and services"),
    ("/services/conversion-rate-optimization/", "Conversion Rate Optimization", "CRO testing that turns traffic into leads"),
    ("/services/saas-seo/", "SaaS SEO", "Organic and AI search growth for software"),
    ("/services/saas-seo-consultant/", "SaaS SEO Consultant", "Senior SaaS SEO advice for in-house teams"),
    ("/services/international-seo/", "International SEO", "Multilingual SEO and hreflang done right"),
    ("/services/seo-consulting/", "SEO Consulting", "Senior SEO and AI search advice, hands-on"),
    ("/services/shopify-seo/", "Shopify SEO", "SEO and AI shopping visibility for Shopify"),
    ("/services/answer-engine-optimization/", "Answer Engine Optimization", "AEO: be the answer in Google and ChatGPT"),
    ("/services/lead-generation/", "Lead Generation", "Inbound leads from search, ads and AI"),
    ("/services/inbound-marketing/", "Inbound Marketing", "Content, SEO and nurture that bring buyers to you"),
    ("/services/account-based-marketing/", "Account-Based Marketing", "ABM for B2B teams selling to named accounts"),
    ("/services/ppc-management/", "PPC Management", "Paid search and social across every platform"),
    ("/services/geofencing-marketing/", "Geofencing Marketing", "Location-based mobile ads, privacy first"),
    ("/services/ctv-advertising/", "CTV Advertising", "Streaming TV ads for local and national brands"),
    ("/services/copywriting/", "Copywriting", "Website, ad and email copy that converts"),
    ("/services/landing-page-design/", "Landing Page Design", "Fast, focused pages built to convert"),
    ("/services/digital-pr/", "Digital PR", "Earned links and mentions AI engines cite"),
    ("/services/content-creation/", "Content Creation", "Video, photo and social content produced for you"),
    ("/services/programmatic-advertising/", "Programmatic Advertising", "Display, video and CTV bought by audience"),
    ("/services/generative-engine-optimization/", "Generative Engine Optimization", "GEO: engineer content AI engines cite"),
    ("/services/ai-voice-agents/", "AI Voice Agents", "AI phone answering that books and routes calls"),
    ("/services/website-migration-seo/", "Website Migration SEO", "Redesigns and replatforms without losing rankings"),
    ("/services/linkedin-ads/", "LinkedIn Ads", "B2B LinkedIn ads judged on pipeline"),
    ("/services/google-shopping-ads/", "Google Shopping Ads", "Feeds, Shopping and Performance Max"),
    ("/services/website-design/", "Website Design", "SEO-first websites built to rank and convert"),
    ("/services/shopify-plus-agency/", "Shopify Plus Agency", "Shopify Plus migration, SEO and growth"),
    ("/services/chatgpt-seo-agency/", "ChatGPT SEO Agency", "Get found and cited in ChatGPT"),
    ("/services/bigcommerce-seo/", "BigCommerce SEO", "BigCommerce SEO audits and ongoing growth"),
    ("/services/entity-optimization/", "Entity Optimization", "Schema, sameAs and brand facts AI can trust"),
    ("/services/ai-visibility-tracking/", "AI Visibility Tracking", "Monthly reports on AI mentions, citations and accuracy"),
    ("/services/google-ai-mode-optimization/", "Google AI Mode Optimization", "Get linked in Google AI Overviews and AI Mode"),
    ("/services/ai-marketing-agency/", "AI Marketing Agency", "All our AI search, agent and automation services"),
    ("/services/ai-search-visibility/", "AI Search Visibility", "Get mentioned and cited in AI answers"),
    ("/services/ai-seo/", "AI SEO & Content", "Rank on Google and get quoted by AI"),
    ("/services/ai-lead-agents/", "AI Lead Agents", "Answer and qualify inquiries 24/7"),
    ("/services/marketing-automation/", "Marketing Automation", "Forms, CRM and follow-up connected"),
    ("/services/marketing-ops-agency/", "Marketing Ops Agency", "Lifecycle, scoring, CRM and reporting as one system"),
    ("/services/email-marketing/", "Email Marketing", "Sequences that turn leads into calls"),
    ("/services/google-ads-management/", "Google Ads Management", "PPC judged on cost per lead"),
    ("/services/ecommerce-seo/", "Ecommerce SEO", "Category, product and feed SEO for stores"),
    ("/services/franchise-seo/", "Franchise SEO", "SEO for franchise brands and every location"),
    ("/services/online-reputation-management/", "Reputation Management", "Honest review, search and AI answer work"),
]
INDUSTRIES = [
    ("/seo-for-healthcare/", "Healthcare", "SEO for medical practices, clinics and hospitals"),
    ("/personal-injury-seo/", "Personal Injury Law Firms", "SEO and AI visibility for injury lawyers"),
    ("/dental-seo-cypress-tx/", "Dental Practices", "Dental SEO for Cypress, TX practices"),
    ("/seo-for-investment-firms/", "Investment Firms", "SEO for RIAs, funds and real estate firms"),
    ("/seo-for-electricians/", "Electricians", "SEO for electrical contractors"),
    ("/seo-for-orthodontists/", "Orthodontists", "SEO for orthodontic practices"),
    ("/seo-for-hvac/", "HVAC Companies", "SEO for heating and cooling contractors"),
    ("/seo-for-real-estate/", "Real Estate", "SEO for realtors, teams and brokerages"),
    ("/seo-for-roofers/", "Roofing Contractors", "SEO for roofing contractors"),
    ("/seo-for-contractors/", "Contractors", "SEO for remodelers, pool builders and GCs"),
    ("/seo-for-plastic-surgeons/", "Plastic Surgeons", "SEO for plastic surgeons and med spas"),
    ("/seo-for-restaurants/", "Restaurants", "SEO for restaurants, groups and ghost kitchens"),
    ("/seo-for-veterinarians/", "Veterinarians", "SEO for vet clinics and animal hospitals"),
    ("/seo-for-manufacturers/", "Manufacturers", "SEO for manufacturers and industrial suppliers"),
    ("/seo-for-educational-institutions/", "Education", "SEO for schools, colleges and universities"),
    ("/seo-for-msps/", "MSPs and IT Companies", "SEO for managed service and IT providers"),
    ("/seo-for-banks/", "Banks and Credit Unions", "SEO for community banks and credit unions"),
    ("/seo-for-car-dealerships/", "Car Dealerships", "SEO for franchise and independent auto dealers"),
    ("/seo-for-hotels/", "Hotels and Resorts", "Hotel SEO that wins direct bookings"),
    ("/seo-for-nonprofits/", "Nonprofits", "SEO for charities and foundations"),
    ("/seo-for-architecture-firms/", "Architecture Firms", "SEO for architects and design practices"),
    ("/seo-for-cosmetic-dentists/", "Cosmetic Dentists", "SEO for veneers, whitening and smile makeovers"),
    ("/seo-for-logistics-companies/", "Logistics Companies", "SEO for 3PLs, brokers, carriers and warehouses"),
    ("/geo-for-family-law-firms/", "Family Law Firms", "GEO and AI visibility for divorce and custody lawyers"),
]
LOCATIONS = [
    ("/seo-by-city/", "SEO by City", "Local SEO programs in US cities"),
    ("/seo-by-city/seattle-seo-agency/", "Seattle, WA", "Local SEO for Seattle and the Eastside"),
    ("/seo-company-cypress-tx/", "Cypress, TX", "Local SEO for Cypress businesses"),
]
BLOG = [
    ("/blog/category/ai-search-geo/", "AI Search & GEO", "Get cited and recommended by AI"),
    ("/blog/category/ai-marketing/", "AI Marketing & Automation", "LLMs, AI agents and AI ads"),
    ("/blog/category/local-industry-seo/", "Local & Industry SEO", "Guides for local businesses by industry"),
    ("/llm-news/", "LLM News", "LLM news, events and new AI features"),
    ("/report/", "Reports & Insights", "Original research and trend reports"),
    ("/free-tools/", "Free SEO Tools", "AI crawler checker, schema and llms.txt generators"),
]
ABOUT = [
    ("/about-us/", "About Us", "Who we are and how we work"),
    ("/our-approach/", "Our Approach", "Our testing-led SEO process"),
    ("/author/mohd-adil-kazmi/", "Our Founder", "Mohd Adil Kazmi, 8+ years in SEO"),
]

# Services mega menu: (group label, [service URLs]); any service not listed lands in the last group.
SERVICE_GROUPS = [
    ("Core SEO", ["/services/seo/", "/services/local-seo/", "/services/technical-seo/", "/services/seo-audit/", "/services/link-building/",
                  "/services/website-migration-seo/", "/services/seo-consulting/", "/services/white-label-seo/", "/services/white-label-aeo/"]),
    ("SEO by Business", ["/services/ecommerce-seo/", "/services/shopify-seo/", "/services/bigcommerce-seo/", "/services/saas-seo/", "/services/saas-seo-consultant/", "/services/b2b-seo/",
                         "/services/enterprise-seo/", "/services/national-seo/", "/services/international-seo/", "/services/franchise-seo/",
                         "/services/youtube-seo/", "/services/shopify-plus-agency/", "/services/fintech-seo/"]),
    ("AI Search & GEO", ["/services/ai-marketing-agency/", "/services/ai-search-visibility/", "/services/chatgpt-seo-agency/", "/services/generative-engine-optimization/", "/services/answer-engine-optimization/",
                         "/services/google-ai-mode-optimization/", "/services/entity-optimization/", "/services/ai-visibility-tracking/",
                         "/services/ai-seo/", "/services/ai-lead-agents/", "/services/ai-voice-agents/"]),
    ("Paid Media", ["/services/google-ads-management/", "/services/ppc-management/", "/services/google-shopping-ads/", "/services/linkedin-ads/",
                    "/services/programmatic-advertising/", "/services/ctv-advertising/", "/services/geofencing-marketing/", "/services/chatgpt-ads-agency/"]),
    ("Content & Brand", ["/services/content-marketing/", "/services/content-creation/", "/services/copywriting/", "/services/digital-pr/",
                         "/services/social-media-marketing/", "/services/website-design/", "/services/landing-page-design/", "/services/conversion-rate-optimization/",
                         "/services/online-reputation-management/", "/services/reddit-marketing-agency/"]),
    ("Growth & Automation", ["/services/lead-generation/", "/services/inbound-marketing/", "/services/account-based-marketing/",
                             "/services/email-marketing/", "/services/marketing-automation/", "/services/marketing-ops-agency/", "/services/fractional-cmo/", "/services/fractional-marketing-agency/", "/services/growth-marketing-consultant/"]),
]

# Footer columns: (title, [(url, label)])
FOOTER_COLS = [
    ("Services", [("/services/seo/", "SEO Services"), ("/services/local-seo/", "Local SEO"), ("/services/technical-seo/", "Technical SEO"),
                  ("/services/seo-audit/", "SEO Audit"), ("/services/ecommerce-seo/", "Ecommerce SEO"), ("/services/google-ads-management/", "Google Ads"),
                  ("/services/content-marketing/", "Content Marketing"), ("/our-services/", "All services →")]),
    ("AI Search", [("/services/ai-search-visibility/", "AI Search Visibility"), ("/services/generative-engine-optimization/", "Generative Engine Optimization"),
                   ("/services/answer-engine-optimization/", "Answer Engine Optimization"), ("/services/ai-seo/", "AI SEO &amp; Content"),
                   ("/services/ai-lead-agents/", "AI Lead Agents"), ("/services/ai-voice-agents/", "AI Voice Agents")]),
    ("Industries", [("/seo-for-healthcare/", "Healthcare"), ("/personal-injury-seo/", "Law Firms"), ("/seo-for-real-estate/", "Real Estate"),
                    ("/seo-for-hvac/", "Home Services"), ("/seo-for-restaurants/", "Restaurants"), ("/seo-by-city/", "SEO by City"),
                    ("/industries/", "All industries →")]),
    ("Resources", [("/blog/", "Blog"), ("/llm-news/", "LLM News"), ("/report/", "Research Reports"), ("/case-studies/", "Case Studies"),
                   ("/free-tools/", "Free SEO Tools"), ("/blog/free-backlink-checker/", "Free Backlink Checker"), ("/blog/how-much-does-seo-cost/", "SEO Pricing Guide")]),
    ("Company", [("/about-us/", "About Us"), ("/our-approach/", "Our Approach"), ("/author/mohd-adil-kazmi/", "Our Founder"),
                 ("/contact/", "Contact"), ("/book-a-call/", "Book a Call"), ("/privacy-policy/", "Privacy Policy")]),
]

CHEVRON = '<svg viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
esc = lambda s: s.replace("&", "&amp;")

def section_for(path):
    if path.startswith(("/our-services/", "/services/")): return "services"
    if path.startswith(("/industries/", "/seo-by-city/")) or path in [u for u, *_ in INDUSTRIES + LOCATIONS]: return "industries"
    if path.startswith("/case-studies/"): return "case"
    if path.startswith(("/blog/", "/report/", "/llm-news/", "/free-tools/")): return "blog"
    if path.startswith(("/about-us/", "/our-approach/", "/author/")): return "about"
    if path.startswith("/contact/"): return "contact"
    return None

def links(items, path):
    out = []
    for u, t, d in items:
        cur = ' aria-current="page"' if path == u else ""
        out.append(f'<a href="{u}" class="nav-dd-link"{cur}><strong>{esc(t)}</strong><span>{esc(d)}</span></a>')
    return "".join(out)

def dropdown(key, label, href, inner, active, wide=False, mega=False):
    cls = "nav-link active" if active else "nav-link"
    li = "nav-item has-dropdown nav-item--mega" if mega else "nav-item has-dropdown"
    dd = "nav-dropdown nav-dropdown--mega" if mega else ("nav-dropdown nav-dropdown--wide" if wide else "nav-dropdown")
    return (f'<li class="{li}"><a href="{href}" class="{cls}">{label}</a>'
            f'<button type="button" class="nav-dd-toggle" aria-expanded="false" aria-controls="dd-{key}" aria-label="Show {label} menu">{CHEVRON}</button>'
            f'<div class="{dd}" id="dd-{key}"><div class="nav-dropdown-inner">{inner}</div></div></li>')

def compact(items, path):
    out = []
    for u, t, d in items:
        cur = ' aria-current="page"' if path == u else ""
        out.append(f'<a href="{u}" class="nav-dd-link nav-dd-link--compact"{cur}><strong>{esc(t)}</strong></a>')
    return "".join(out)

def col(label, items, path):
    return f'<div class="nav-dd-col"><p class="nav-dd-group-label">{esc(label)}</p>{compact(items, path)}</div>'

def services_mega(path):
    by = {u: (u, t, d) for u, t, d in SERVICES}
    seen = set(u for _, us in SERVICE_GROUPS for u in us)
    cols = []
    for i, (label, urls) in enumerate(SERVICE_GROUPS):
        items = [by[u] for u in urls if u in by]
        if i == len(SERVICE_GROUPS) - 1:
            items += [x for x in SERVICES if x[0] not in seen]
        cols.append(col(label, items, path))
    return "".join(cols) + '<a href="/our-services/" class="nav-dd-all">See all services →</a>'

def industries_mega(path):
    n = len(INDUSTRIES); k = (n + 2) // 3
    parts = [INDUSTRIES[i:i + k] for i in range(0, n, k)]
    cols = [col("Industries" if i == 0 else "\u00a0", part, path) for i, part in enumerate(parts)]
    cols.append(col("Locations", LOCATIONS, path))
    return "".join(cols) + '<a href="/industries/" class="nav-dd-all">All industries and locations →</a>'

# Company profiles: shown as badges in the footer (and on /about-us/ and /contact/). (name, url, brand color, svg)
PROFILES = [
    ("LinkedIn", "https://www.linkedin.com/company/llms-marketing/", "#0a66c2", '<path d="M4.7 3.4A2.3 2.3 0 1 1 0 3.4a2.3 2.3 0 0 1 4.7 0ZM.3 8h4.4v14H.3V8Zm7.1 0h4.2v1.9h.1c.6-1.1 2-2.3 4.2-2.3 4.5 0 5.3 2.9 5.3 6.7V22h-4.4v-6.8c0-1.6 0-3.7-2.3-3.7s-2.7 1.8-2.7 3.6V22H7.4V8Z"/>'),
    ("X", "https://x.com/llmsmarketing", "#000000", '<path d="M18.24 2.25h3.31l-7.23 8.26 8.5 11.24h-6.66l-5.21-6.82-5.97 6.82H1.68l7.73-8.84L1.25 2.25h6.83l4.71 6.23 5.45-6.23Zm-1.16 17.52h1.83L7.08 4.13H5.12l11.96 15.64Z"/>'),
    ("Clutch", "https://clutch.co/profile/llms-marketing", "#17313b", '<path d="M17.6 16.2A7 7 0 1 1 17.6 7.8" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linecap="round"/><circle cx="12" cy="12" r="2.6" fill="#ff3d2e"/>'),
    ("Trustpilot", "https://www.trustpilot.com/review/llmsmarketing.com", "#00b67a", '<path d="m12 1.8 2.75 7.05 7.55.42-5.86 4.78 1.94 7.31L12 17.25l-6.38 4.11 1.94-7.31L1.7 9.27l7.55-.42L12 1.8Z"/>'),
    ("Instagram", "https://www.instagram.com/llms_marketing/", "#d62976", '<rect x="3" y="3" width="18" height="18" rx="5.2" fill="none" stroke="currentColor" stroke-width="2.2"/><circle cx="12" cy="12" r="4.1" fill="none" stroke="currentColor" stroke-width="2.2"/><circle cx="17.1" cy="6.9" r="1.35"/>'),
]


def profile_badges():
    return '<ul class="profile-badges">' + "".join(
        f'<li><a href="{u}" class="profile-badge" target="_blank" rel="noopener" aria-label="LLM\'s Marketing on {n} (opens in a new tab)">'
        f'<span class="profile-badge-icon" style="background:{c}"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false">{s}</svg></span>{n}</a></li>'
        for n, u, c, s in PROFILES) + '</ul>'


def footer():
    cols = "".join(f'''
        <div class="footer-col">
          <h4 class="footer-title">{t}</h4>
          <ul class="footer-links">
{"".join(f'            <li><a href="{u}">{l}</a></li>' + chr(10) for u, l in links_)}          </ul>
        </div>''' for t, links_ in FOOTER_COLS)
    return f'''<footer class="footer footer--v2">
    <div class="container">
      <div class="footer-grid footer-grid--v2">
        <div class="footer-brand">
          <a href="/" class="logo">LLM’s Marketing<span class="logo-dot"></span></a>
          <p>LLM marketing agency helping brands get found on Google and recommended by ChatGPT, Google AI Mode, Perplexity, Gemini and Claude.</p>
          <a href="/book-a-call/" class="btn btn-primary footer-cta">Book a free call</a>
          <div class="footer-contact">
            <p>Email: <a href="mailto:adil@llmsmarketing.com">adil@llmsmarketing.com</a></p>
            <p>Address: 165 Madison Avenue, New York, NY</p>
          </div>
        </div>{cols}
      </div>
      <div class="footer-profiles">
        <span class="footer-profiles-label">Find us on</span>
        {profile_badges()}
      </div>
      <div class="footer-bottom">
        <span class="footer-copy">© 2026 LLM's Marketing. All Rights Reserved.</span>
        <div class="footer-bottom-links">
          <a href="/privacy-policy/">Privacy</a>
          <a href="/sitemap.xml">Sitemap</a>
          <a href="/contact/">Contact</a>
        </div>
      </div>
    </div>
  </footer>'''


def nav(path):
    sec = section_for(path)
    simple = lambda href, label, key: f'<li><a href="{href}" class="nav-link{" active" if sec == key else ""}">{label}</a></li>'
    services = services_mega(path)
    industries = industries_mega(path)
    about = links(ABOUT, path)
    items = [
        dropdown("services", "Services", "/our-services/", services, sec == "services", mega=True),
        dropdown("industries", "Industries", "/industries/", industries, sec == "industries", mega=True),
        simple("/case-studies/", "Case Studies", "case"),
        dropdown("blog", "Resources", "/blog/", links(BLOG, path) + '<a href="/blog/" class="nav-dd-all">All articles →</a>', sec == "blog"),
        dropdown("about", "About", "/about-us/", about, sec == "about"),
        simple("/contact/", "Contact", "contact"),
        '<li><a href="/book-a-call/" class="btn btn-nav-cta">Book a free call <span class="btn-nav-arrow" aria-hidden="true">→</span></a></li>',
    ]
    body = "\n".join("          " + i for i in items)
    return f'<nav class="nav-container" aria-label="Main">\n        <ul class="nav-menu">\n{body}\n        </ul>\n      </nav>'

files = [f for f in glob.glob("**/index.html", recursive=True) if not f.startswith(("dist/", "node_modules/", "public/", "tools/"))]
n = 0
for f in files:
    s = open(f, encoding="utf-8").read()
    m = re.search(r'<nav class="nav-container" aria-label="Main">.*?</nav>', s, re.S)
    if not m: continue
    path = "/" + f[:-len("index.html")] if f != "index.html" else "/"
    new = s[:m.start()] + nav(path) + s[m.end():]
    new = re.sub(r'<footer class="footer[^"]*">.*?</footer>', lambda _m: footer(), new, count=1, flags=re.S)
    if new != s:
        open(f, "w", encoding="utf-8").write(new); n += 1
print("headers rewritten:", n, "of", len(files))
