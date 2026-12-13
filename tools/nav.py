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
    ("/services/content-marketing/", "Content Marketing", "Content that ranks on Google and gets cited by AI"),
    ("/services/social-media-marketing/", "Social Media Marketing", "Organic and paid social, tied to search"),
    ("/services/white-label-seo/", "White Label SEO", "Resell SEO and AI search under your brand"),
    ("/services/b2b-seo/", "B2B SEO", "SEO and AI shortlists for SaaS and services"),
    ("/services/conversion-rate-optimization/", "Conversion Rate Optimization", "CRO testing that turns traffic into leads"),
    ("/services/saas-seo/", "SaaS SEO", "Organic and AI search growth for software"),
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
    ("/services/ai-search-visibility/", "AI Search Visibility", "Get mentioned and cited in AI answers"),
    ("/services/ai-seo/", "AI SEO & Content", "Rank on Google and get quoted by AI"),
    ("/services/ai-lead-agents/", "AI Lead Agents", "Answer and qualify inquiries 24/7"),
    ("/services/marketing-automation/", "Marketing Automation", "Forms, CRM and follow-up connected"),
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
]
LOCATIONS = [
    ("/seo-by-city/", "SEO by City", "Local SEO programs in US cities"),
    ("/seo-by-city/seattle-seo-agency/", "Seattle, WA", "Local SEO for Seattle and the Eastside"),
    ("/seo-company-cypress-tx/", "Cypress, TX", "Local SEO for Cypress businesses"),
]
BLOG = [
    ("/blog/category/ai-search-geo/", "AI Search & GEO", "Get cited and recommended by AI"),
    ("/blog/category/ai-marketing/", "AI Marketing & Automation", "LLMs, AI agents and AI ads"),
    ("/blog/category/llm-news/", "LLM News", "LLM and AI news explained for marketers"),
    ("/blog/category/local-industry-seo/", "Local & Industry SEO", "Guides for local businesses by industry"),
    ("/report/", "Reports & Insights", "Original research and trend reports"),
]
ABOUT = [
    ("/about-us/", "About Us", "Who we are and how we work"),
    ("/our-approach/", "Our Approach", "Our testing-led SEO process"),
    ("/author/mohd-adil-kazmi/", "Our Founder", "Mohd Adil Kazmi, 8+ years in SEO"),
]

CHEVRON = '<svg viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
esc = lambda s: s.replace("&", "&amp;")

def section_for(path):
    if path.startswith(("/our-services/", "/services/")): return "services"
    if path.startswith(("/industries/", "/seo-by-city/")) or path in [u for u, *_ in INDUSTRIES + LOCATIONS]: return "industries"
    if path.startswith("/case-studies/"): return "case"
    if path.startswith(("/blog/", "/report/")): return "blog"
    if path.startswith(("/about-us/", "/our-approach/", "/author/")): return "about"
    if path.startswith("/contact/"): return "contact"
    return None

def links(items, path):
    out = []
    for u, t, d in items:
        cur = ' aria-current="page"' if path == u else ""
        out.append(f'<a href="{u}" class="nav-dd-link"{cur}><strong>{esc(t)}</strong><span>{esc(d)}</span></a>')
    return "".join(out)

def dropdown(key, label, href, inner, active, wide=False):
    cls = "nav-link active" if active else "nav-link"
    return (f'<li class="nav-item has-dropdown"><a href="{href}" class="{cls}">{label}</a>'
            f'<button type="button" class="nav-dd-toggle" aria-expanded="false" aria-controls="dd-{key}" aria-label="Show {label} menu">{CHEVRON}</button>'
            f'<div class="nav-dropdown{" nav-dropdown--wide" if wide else ""}" id="dd-{key}"><div class="nav-dropdown-inner">{inner}</div></div></li>')

def nav(path):
    sec = section_for(path)
    simple = lambda href, label, key: f'<li><a href="{href}" class="nav-link{" active" if sec == key else ""}">{label}</a></li>'
    services = links(SERVICES, path) + '<a href="/our-services/" class="nav-dd-all">All services →</a>'
    industries = ('<p class="nav-dd-group-label">Industries</p>' + links(INDUSTRIES, path)
                  + '<p class="nav-dd-group-label">Locations</p>' + links(LOCATIONS, path)
                  + '<a href="/industries/" class="nav-dd-all">All industries and locations →</a>')
    about = links(ABOUT, path)
    items = [
        dropdown("services", "Services", "/our-services/", services, sec == "services"),
        dropdown("industries", "Industries", "/industries/", industries, sec == "industries", wide=True),
        simple("/case-studies/", "Case Studies", "case"),
        dropdown("blog", "Blog", "/blog/", links(BLOG, path) + '<a href="/blog/" class="nav-dd-all">All articles →</a>', sec == "blog"),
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
    if new != s:
        open(f, "w", encoding="utf-8").write(new); n += 1
print("headers rewritten:", n, "of", len(files))
