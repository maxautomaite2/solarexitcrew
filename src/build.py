"""Static site generator for the Solar Exit Crew SEO/AEO site.

Change BRAND below to rebrand the whole site, then run:  python3 build.py
Outputs:
  ../site/     deploy-ready static site (Netlify / any static host)
  ../preview/  same pages, packaged for the Claude artifact preview
"""
import json, os, re, shutil
from content import PAGES, FAQ_ALL

BRAND = {
    "linkedin": "",                                # LinkedIn page URL. Empty = hidden.
    "youtube": "",                                 # YouTube channel URL. Empty = hidden.
    "offer_url": "https://rtk.solar-contract-cancellation.com/6aeb8d1da88357253bc932bd",  # RedTrack campaign "Solar Exit Crew SEO | Stonegate | Solar Cancellation" -> Stonegate solar offer (sub1=page, sub2=answers, sub3=source). Required.
    "offer_subparam": "sub1",                      # query param that carries the page slug for per-page tracking ("" = off)
    "name": "Solar Exit Crew",
    "url": "https://www.solarexitcrew.com",       # canonical base, no trailing slash
    "short": "Exit Crew",
    "email": "info@solarexitcrew.com",
    "buyer": "The Stonegate Firm, LLC",           # partner named in privacy and terms
    "meta_pixel": "",                              # Meta Pixel ID for retargeting. Empty = no pixel. Skipped for visitors who send Global Privacy Control.
    "ahrefs_key": "",                              # Ahrefs Web Analytics site key. Empty = no tracking script.
    "indexnow_key": "c056ef90f21c180abe0dfb31465b3159",   # IndexNow key; served as /<key>.txt (not in sitemap, not linked)
    "updated": "2026-12-14",
    "updated_h": "December 14, 2026",
}

# Per-page sitemap lastmod overrides (pages changed after BRAND["updated"])
LASTMOD = {}

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "..", "site")
PREV = os.path.join(HERE, "..", "preview")

LOGO = """<img class="mark" src="images/logo-mark.png" alt="" width="48" height="47"><span class="wordmark"><b>Solar</b><small>Exit Crew</small></span>"""
LOGO_FULL = """<img class="full-logo" src="images/logo-full.png" alt="Solar Exit Crew" width="104" height="120" loading="lazy">"""

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@600;700;800&family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,700;1,9..40,400&display=swap">'

def org_schema():
    return {
        "@type": "Organization", "@id": BRAND["url"] + "/#org", "name": BRAND["name"],
        "logo": BRAND["url"] + "/images/icon-512.png",
        "url": BRAND["url"] + "/", "email": BRAND["email"],
        "description": "Independent consumer guide for US homeowners who want out of a residential solar contract: cancellation rights, lease, loan and PPA exit options, sales red flags and solar loan payments.",
        "sameAs": [u for u in (BRAND["linkedin"], BRAND["youtube"]) if u],
    }

def href(slug):
    return "index.html" if slug == "index" else slug + ".html"

def canonical(slug):
    return BRAND["url"] + ("/" if slug == "index" else "/" + slug)

def offer_link(slug):
    from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
    url = BRAND["offer_url"] or "#offer-link-missing"
    if not BRAND["offer_url"]:
        print("WARNING: BRAND['offer_url'] is empty: the eligibility button has no partner link yet (check.py fails until it is set)")
        return url
    if not BRAND.get("offer_subparam"):
        return url
    parts = urlsplit(url)
    q = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True) if k != BRAND["offer_subparam"]]
    q.append((BRAND["offer_subparam"], "seo-" + slug))
    return urlunsplit(parts._replace(query=urlencode(q)))

def fill(text):
    for k, v in BRAND.items():
        text = text.replace("{{" + k + "}}", v)
    return text

def og_tags(p):
    if p.get("og"):
        return f'<meta property="og:image" content="{BRAND["url"]}/{p["og"]}">'
    return f'<meta property="og:image" content="{BRAND["url"]}/images/og-image.jpg">\n<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'

def ahrefs_tag():
    k = BRAND.get("ahrefs_key", "")
    return f'<script src="https://analytics.ahrefs.com/analytics.js" data-key="{k}" async></script>' if k else ""

def meta_pixel_tag():
    pid = BRAND.get("meta_pixel", "")
    if not pid:
        return ""
    return ("<script>if(!navigator.globalPrivacyControl){!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?"
            "n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';"
            "n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}"
            "(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');"
            f"fbq('init','{pid}');fbq('track','PageView');}}</script>")

def header():
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site-head"><div class="wrap">
  <a class="brand" href="index.html" aria-label="{BRAND['name']} home">{LOGO}</a>
  <nav class="nav" id="site-nav" aria-label="Main">
    <a href="how-to-get-out-of-a-solar-contract.html">Exit options</a>
    <a href="solar-contract-cancellation-period.html">Cancel a new contract</a>
    <a href="solar-scams-and-misrepresentation.html">Red flags</a>
    <a href="faq.html">FAQ</a>
    <a href="blog.html">Articles</a>
  </nav>
  <div class="head-actions">
    <a class="btn small" href="free-solar-review.html">Free review</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav"><span class="vh">Menu</span><i></i><i></i><i></i></button>
  </div>
</div></header>"""

def socials():
    out = []
    if BRAND["linkedin"]:
        out.append(f'<a class="social" href="{BRAND["linkedin"]}" target="_blank" rel="noopener">LinkedIn</a>')
    if BRAND["youtube"]:
        out.append(f'<a class="social" href="{BRAND["youtube"]}" target="_blank" rel="noopener">YouTube</a>')
    return f"<p>{' '.join(out)}</p>" if out else ""

def footer():
    return fill(f"""<footer class="site-foot"><div class="wrap">
  <div class="cols">
    <div><a class="foot-logo" href="index.html" aria-label="{BRAND['name']} home">{LOGO_FULL}</a>
      <p>Plain-language guides for US homeowners who want out of a solar contract. Written for homeowners, not for installers or lenders.</p>
      {socials()}</div>
    <div><strong>Guides</strong><ul>
      <li><a href="how-to-get-out-of-a-solar-contract.html">How to get out of a solar contract</a></li>
      <li><a href="solar-contract-cancellation-period.html">Cancellation periods by state</a></li>
      <li><a href="solar-lease-vs-loan-vs-ppa.html">Lease vs loan vs PPA</a></li>
      <li><a href="solar-scams-and-misrepresentation.html">Solar sales red flags</a></li>
      <li><a href="stop-paying-solar-loan.html">If you stop paying a solar loan</a></li>
      <li><a href="blog.html">All articles</a></li></ul></div>
    <div><strong>About</strong><ul>
      <li><a href="about.html">About and how we're paid</a></li>
      <li><a href="faq.html">FAQ</a></li>
      <li><a href="free-solar-review.html">Free solar review</a></li>
      <li><a href="privacy.html">Privacy policy</a></li>
      <li><a href="privacy.html#do-not-sell">Do Not Sell or Share My Personal Information</a></li>
      <li><a href="terms.html">Terms of use</a></li></ul></div>
  </div>
  <div class="disclose">
    <p><strong>Disclosure:</strong> {{{{name}}}} is a consumer information and referral service. We are not a law firm and do not give legal advice. The free eligibility check is on the website of our partner, an independent solar exit company that pays us for referrals (named in our <a href="terms.html">Terms</a>); what you enter there goes directly to them. We don't provide or control their services, fees or results. Ask them directly about costs, timelines and refund terms before signing anything. Results are never guaranteed and depend on your contract, your state and your situation.</p>
    <p>Questions: <a href="mailto:{{{{email}}}}">{{{{email}}}}</a>. This site is form-only and has no phone line.</p>
    <p>General information about state law is not legal advice.</p>
    <p>&copy; 2026 {{{{name}}}}</p>
  </div>
</div></footer>""")

def faq_html(items):
    out = ['<div class="faq">']
    for q, a in items:
        out.append(f"<details><summary>{q}</summary><p>{a}</p></details>")
    out.append("</div>")
    return "\n".join(out)

def faq_schema(items):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}}
        for q, a in items]}

def crumbs_schema(slug, title):
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": canonical("index")}]
    if slug != "index":
        items.append({"@type": "ListItem", "position": 2, "name": title, "item": canonical(slug)})
    return {"@type": "BreadcrumbList", "itemListElement": items}

def video_schema(v):
    """VideoObject with chapter clips (key moments) for an embedded YouTube video."""
    watch = "https://www.youtube.com/watch?v=" + v["id"]
    ch = v.get("chapters", [])
    clips = []
    for i, (start, name) in enumerate(ch):
        end = ch[i + 1][0] if i + 1 < len(ch) else v["seconds"]
        clips.append({"@type": "Clip", "name": name, "startOffset": start, "endOffset": end, "url": f"{watch}&t={start}s"})
    m, s = divmod(v["seconds"], 60)
    d = {"@type": "VideoObject", "name": v["name"], "description": v["description"],
         "thumbnailUrl": [f"https://i.ytimg.com/vi/{v['id']}/maxresdefault.jpg", f"https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg"],
         "uploadDate": v["upload"], "duration": f"PT{m}M{s}S",
         "embedUrl": "https://www.youtube.com/embed/" + v["id"], "url": watch,
         "publisher": {"@id": BRAND["url"] + "/#org"}}
    if clips:
        d["hasPart"] = clips
    return d

def build_page(p, preview=False):
    slug = p["slug"]
    graph = [org_schema(), crumbs_schema(slug, p["crumb"])]
    if slug == "index":
        graph.append({"@type": "WebSite", "@id": BRAND["url"] + "/#site", "name": BRAND["name"], "url": BRAND["url"] + "/", "publisher": {"@id": BRAND["url"] + "/#org"}})
    if p.get("article"):
        graph.append({
            "@type": "Article", "headline": fill(p["h1"]), "description": fill(p["desc"]),
            "mainEntityOfPage": canonical(slug), "datePublished": p.get("date", BRAND["updated"]), "dateModified": p.get("date", BRAND["updated"]),
            "author": {"@type": "Organization", "name": BRAND["name"] + " Editorial Team", "url": canonical("about")},
            **({"image": BRAND["url"] + "/" + p["og"]} if p.get("og") else {}),
            "publisher": {"@id": BRAND["url"] + "/#org"},
        })
    if p.get("faq"):
        graph.append(faq_schema(p["faq"]))
    if p.get("video"):
        graph.append(video_schema(p["video"]))
    ld = fill(json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1))

    body = p["body"]
    if p.get("faq"):
        body = body.replace("{{FAQ}}", faq_html(p["faq"]))
    if "{{offer_url}}" in body:
        body = body.replace("{{offer_url}}", offer_link(slug).replace("&", "&amp;"))
    body = fill(body)
    head = f"""<title>{fill(p['title'])}</title>
<meta name="description" content="{fill(p['desc'])}">
<link rel="canonical" href="{canonical(slug)}">
<meta name="robots" content="{'noindex, follow' if p.get('noindex') else 'index, follow, max-snippet:-1'}">
<meta property="og:type" content="{'article' if p.get('article') else 'website'}">
<meta property="og:title" content="{fill(p['title'])}">
<meta property="og:description" content="{fill(p['desc'])}">
<meta property="og:url" content="{canonical(slug)}">
<meta property="og:site_name" content="{BRAND['name']}">
{og_tags(p)}
<link rel="icon" type="image/png" sizes="32x32" href="images/favicon-32.png">
<link rel="preload" as="image" href="images/logo-mark.png">
<link rel="apple-touch-icon" href="images/apple-touch-icon.png">
<meta name="theme-color" content="#ffffff">
<meta name="color-scheme" content="light only">
<meta name="twitter:card" content="{'summary_large_image' if p.get('og') else 'summary'}">
<script>document.documentElement.classList.add("js")</script>
{FONTS}
<link rel="stylesheet" href="styles.css">
{ahrefs_tag()}
{meta_pixel_tag()}
<script type="application/ld+json">
{ld}
</script>"""
    scripts = '<script src="site.js" defer></script>'
    inner = f"""{header()}
<main id="main">
{body}
</main>
{footer()}
{scripts}"""
    if preview and slug == "index":
        # artifact main page: the host adds doctype/head/body
        return head + "\n" + inner
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{head}
</head>
<body>
{inner}
</body>
</html>
"""

def site_js():
    return open(os.path.join(HERE, "site.js")).read()

def extras():
    indexable = [p for p in PAGES if not p.get("noindex")]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in indexable:
        sm.append(f"  <url><loc>{canonical(p['slug'])}</loc><lastmod>{p.get("lastmod") or LASTMOD.get(p["slug"], BRAND["updated"])}</lastmod></url>")
    sm.append("</urlset>")
    robots = f"""User-agent: *
Allow: /

# AI answer engines are welcome to read and cite these guides
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-User
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /

Sitemap: {BRAND['url']}/sitemap.xml
"""
    llms = [f"# {BRAND['name']}", "",
            f"> Independent, plain-language guides for US homeowners who want out of a residential solar contract: cancelling a new contract during the cooling-off period, how lease, loan and PPA exits differ, solar sales red flags, and what happens if you stop paying a solar loan. {BRAND['name']} is a consumer information and referral service, not a law firm.", "",
            "## Core guides"]
    for p in indexable:
        if p["slug"] in ("index", "privacy", "terms"):
            continue
        llms.append(f"- [{p['crumb']}]({canonical(p['slug'])}): {fill(p['desc'])}")
    llms += ["", "## Key facts",
             "- FTC Cooling-Off Rule (16 CFR Part 429): sales of $25 or more made at the buyer's home can be cancelled until midnight of the third business day; Saturdays count, Sundays and federal holidays do not.",
             "- Several states give more time for solar: Texas 5 business days (Occupations Code 1806.156), Rhode Island 7 days (R.I. Gen. Laws 5-93-11). California gives buyers 65 and older 5 business days on home improvement contracts.",
             "- Loans secured by a principal dwelling generally carry a 3 business day right of rescission under Regulation Z (12 CFR 1026.23), extended up to 3 years if required notices or disclosures were not delivered.",
             "- The federal residential clean energy credit (26 U.S.C. 25D) does not apply to expenditures made after December 31, 2025; an expenditure is made when installation is completed.",
             "- With a solar lease or PPA, the company that owns the system claims the tax credits, not the homeowner.",
             "- Solar lenders commonly record UCC fixture filings that can complicate a home sale or refinance (CFPB, 2024).",
             "- Stopping payments does not cancel a solar contract and can lead to collections and negative credit reporting for up to 7 years (15 U.S.C. 1681c).", ""]
    return "\n".join(sm) + "\n", robots, "\n".join(llms)

# v1/v2 URLs that moved
REDIRECTS = """/articles /blog 301!
"""

NETLIFY = """[build]
  publish = "site"
  command = ""

[[redirects]]
  from = "/index"
  to = "/"
  status = 301

[[headers]]
  for = "/*"
  [headers.values]
    X-Content-Type-Options = "nosniff"
    Referrer-Policy = "strict-origin-when-cross-origin"
"""

def main():
    for d in (SITE, PREV):
        shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    sm, robots, llms = extras()
    for p in PAGES:
        open(os.path.join(SITE, href(p["slug"])), "w").write(build_page(p))
        name = "index.html" if p["slug"] == "index" else href(p["slug"])
        open(os.path.join(PREV, name), "w").write(build_page(p, preview=True))
    for d in (SITE, PREV):
        os.makedirs(os.path.join(d, "images"), exist_ok=True)
        for f in os.listdir(os.path.join(HERE, "assets")):
            shutil.copy(os.path.join(HERE, "assets", f), os.path.join(d, "images", f))
        shutil.copy(os.path.join(HERE, "styles.css"), d)
        open(os.path.join(d, "site.js"), "w").write(site_js())
    open(os.path.join(SITE, "sitemap.xml"), "w").write(sm)
    open(os.path.join(SITE, "robots.txt"), "w").write(robots)
    open(os.path.join(SITE, "llms.txt"), "w").write(llms)
    open(os.path.join(HERE, "..", "netlify.toml"), "w").write(NETLIFY)
    open(os.path.join(SITE, "_redirects"), "w").write(REDIRECTS)
    if BRAND.get("indexnow_key"):
        with open(os.path.join(SITE, BRAND["indexnow_key"] + ".txt"), "w", newline="") as fh:
            fh.write(BRAND["indexnow_key"])
    print("built", len(PAGES), "pages")

if __name__ == "__main__":
    main()
