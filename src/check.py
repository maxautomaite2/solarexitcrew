"""Site rule checks for Solar Exit Crew. Run after build.py.
Usage: python3 src/check.py [slug ...]   (no slug = check every page)
Exits 1 if any hard rule fails."""
import json, os, re, sys, json, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
ART = os.path.join(ROOT, "src", "articles")

# Solar companies, installers, lenders and brands: never in page content (also the agency and the partner).
BRANDS = ["Sunrun", "SunPower", "Tesla", "Vivint", "Sunnova", "GoodLeap", "Mosaic", "Sunlight Financial", "Freedom Forever",
          "Momentum Solar", "Trinity Solar", "Palmetto", "Titan Solar", "PosiGen", "Lumio", "SunStrong", "ION Solar", "Blue Raven",
          "SolarCity", "Spruce Power", "Dividend Finance", "Service Finance", "EnFin", "Sungage", "Loanpal", "Sunrun", "Ygrene",
          "Renovate America", "Solar Mosaic", "Solar Exit Help", "Automaite", "Soro"]
PHRASES = [(r"\bevery state\b", "say 'most states', never 'every state'"),
           (r"\bguarantee[sd]?\b(?![^.]*\b(no|never|not|won't|cannot|can't)\b)", "check 'guarantee' is only used negatively"),
           (r"\b(stop|quit) paying\b", "check this never advises stopping payments"),
           (r"\b\d{1,3}% of (owners|timeshare)", "possible invented statistic"),
           (r"\bget your money back\b", "use 'potentially get money back'"),
           (r"(?<!potentially )\b(refund|money back)\b", "write 'potentially' before any refund or money-back statement"),
           (r"\b30% (federal )?(solar )?tax credit\b(?![^.]*\b(ended|no longer|not available|does not apply|after 2025|expired)\b)", "the 25D credit ended for installs after Dec 31, 2025: check this sentence")]
DISCLOSURE = "is a free consumer guide, not a law firm. Our partner, an independent solar exit company, pays us for referrals."

def visible_text(html):
    html = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S)
    return re.sub(r"<[^>]+>", " ", html)

def check(slug):
    errs, warns = [], []
    fp = os.path.join(SITE, slug + ".html")
    if not os.path.exists(fp):
        return [f"{slug}: page not built"], []
    html = open(fp, encoding="utf-8").read()
    # new slugs must keep the Netlify preview hostname (draft-<slug>--solarexitcrew) under the 63-character DNS label limit
    ajson = os.path.join(os.path.dirname(SITE), "src", "articles", slug + ".json")
    if os.path.exists(ajson):
        try:
            adate = json.load(open(ajson)).get("date", "")
        except Exception:
            adate = ""
        label = f"draft-{slug}--solarexitcrew"
        if len(label) > 63:
            errs.append(f"slug too long: preview hostname label is {len(label)} characters, DNS allows 63; shorten the slug by {len(label) - 63}")
        elif len(slug) > 40:
            warns.append(f"slug is {len(slug)} characters; keep new slugs at 40 or fewer")
    text = visible_text(html)
    main = text.split("Questions:")[0]  # body before the footer
    if "—" in html or "–" in html:
        errs.append("em or en dash found")
    if "{{" in html:
        errs.append("unfilled {{placeholder}}")
    for b in BRANDS:
        if re.search(r"\b" + re.escape(b) + r"\b", main, flags=re.I):
            errs.append(f"brand or banned name: {b}")
    for pat, msg in PHRASES:
        for m in re.finditer(pat, main, flags=re.I):
            warns.append(f"{msg}: ...{main[max(0,m.start()-50):m.end()+50].strip()}...")
    if os.path.exists(os.path.join(ART, slug + ".json")):
        if re.search(r"stonegate", main, flags=re.I):
            errs.append("never name the partner company in article text")
        if main.count(DISCLOSURE) != 1:
            errs.append(f"referral disclosure must appear exactly once in the body (found {main.count(DISCLOSURE)})")
        for t in ('"@type": "Article"', '"@type": "FAQPage"', '"@type": "BreadcrumbList"'):
            if t not in html:
                errs.append(f"missing schema {t}")
        if f'/{slug}</loc>' not in open(os.path.join(SITE, "sitemap.xml")).read():
            errs.append("not in sitemap.xml")
        if f'href="{slug}.html"' not in open(os.path.join(SITE, "blog.html")).read():
            errs.append("no card on blog.html")
    if '"@type": "Article"' in html and html.count('class="quiz offer-card') != 1:
        errs.append(f"article must contain the eligibility check card exactly once (found {html.count('class=\"quiz offer-card')})")
    if "{{offer_url}}" in html or 'href=""' in html or "#offer-link-missing" in html:
        errs.append("eligibility check button has no affiliate link")
    for link in set(re.findall(r'href="([a-z0-9-]+\.html)"', html)):
        if not os.path.exists(os.path.join(SITE, link)):
            errs.append(f"broken internal link: {link}")
    for src in set(re.findall(r'src="(images/[^"]+)"', html)):
        if not os.path.exists(os.path.join(SITE, src)):
            errs.append(f"missing image: {src}")
    return [f"{slug}: {e}" for e in errs], [f"{slug}: {w}" for w in warns]

if __name__ == "__main__":
    slugs = sys.argv[1:] or [os.path.basename(f)[:-5] for f in glob.glob(os.path.join(SITE, "*.html"))]
    E, W = [], []
    for s in slugs:
        e, w = check(s); E += e; W += w
    for w in W: print("WARN ", w)
    for e in E: print("FAIL ", e)
    print("OK" if not E else f"{len(E)} failure(s)")
    sys.exit(1 if E else 0)
