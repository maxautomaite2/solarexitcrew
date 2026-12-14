"""Page content. Copy rules: plain language, no guarantees, no invented stats,
no testimonials, no em dashes, no solar company names. {{name}} etc. are filled
from BRAND in build.py. The core guides' copy lives in core.py; routine articles
live in src/articles/*.json."""
import core

def cta(h="See which exit options fit your contract", p="Answer three quick questions about your solar contract. It's free, and there's no obligation.", href="free-solar-review.html"):
    return f"""<div class="cta-box"><h3>{h}</h3><p>{p}</p><a class="btn" href="{href}">Start my free check</a></div>"""

def related(*items):
    links = "".join(f'<a href="{s}.html"><span class="ch-num">{n}</span>{t}</a>' for s, n, t in items)
    return f'<div class="related"><span class="eyebrow">Keep reading</span>{links}</div>'

# Header images for pages, keyed by slug: (src, w, h, alt[, caption]). Routine articles add theirs.
IMG = {}

def figure(key, cls="scene"):
    src, w, h, alt = IMG[key][:4]
    cap = f"<figcaption>{IMG[key][4]}</figcaption>" if len(IMG[key]) > 4 else ""
    return f'<figure class="{cls}"><img src="{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async">{cap}</figure>'

def video_embed(vid, title, caption):
    """Lightweight YouTube embed: thumbnail until clicked (srcdoc), then the privacy-enhanced player."""
    thumb_url = f"https://i.ytimg.com/vi/{vid}/maxresdefault.jpg"
    fallback = f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"
    onerr = 'this.onerror=null;this.src="' + fallback + '"'
    play = f"https://www.youtube-nocookie.com/embed/{vid}?autoplay=1&rel=0"
    srcdoc = (f"<style>*{{padding:0;margin:0;overflow:hidden}}html,body{{height:100%}}img,span{{position:absolute;inset:0;margin:auto}}"
              f"img{{width:100%;height:100%;object-fit:cover}}span{{height:68px;width:68px;font:44px/68px sans-serif;text-align:center;color:#fff;"
              f"background:rgba(51,21,66,.85);border-radius:50%}}</style><a href='{play}'><img src='{thumb_url}' alt='{title}' onerror='{onerr}'><span>&#9654;</span></a>")
    srcdoc = srcdoc.replace('"', "&quot;")
    return (f'<figure class="video-embed"><div class="video-frame"><iframe src="https://www.youtube-nocookie.com/embed/{vid}?rel=0" '
            f'srcdoc="{srcdoc}" title="{title}" loading="lazy" allow="accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture" '
            f'allowfullscreen></iframe></div><figcaption>{caption}</figcaption></figure>')

def sources_list(items):
    lis = "".join(f'<li><a href="{u}" rel="nofollow noopener" target="_blank">{t}</a></li>' for t, u in items)
    return f"<ol>{lis}</ol>"

def article(slug, crumb, eyebrow, h1, lede, minutes, answer, toc, prose, aside_extra="", sources="", date=None, date_h=None, early_cta=True):
    toc_html = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in toc)
    src = f'<section class="sources"><h2 id="sources">Sources</h2>{sources}</section>' if sources else ""
    return f"""<div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / {crumb}</nav>
<header class="article-head">
  <span class="eyebrow">{eyebrow}</span>
  <h1>{h1}</h1>
  <p class="lede">{lede}</p>
  <div class="byline"><span>By the {{{{name}}}} editorial team</span><span>Updated <time datetime="{date or "{{updated}}"}">{date_h or "{{updated_h}}"}</time></span><span>{minutes} min read</span></div>
</header>
{figure(slug) if slug in IMG else ""}
<div class="article">
  <div class="prose">
    <section class="answer" aria-label="Short answer"><span class="eyebrow"><i class="sun-dot" aria-hidden="true"></i>Short answer</span>{answer}</section>
    <div class="article-quiz">{offer(compact=True)}</div>
    {prose}
    {cta("Ready to see which exit fits you?", "Answer three quick questions about your solar contract. It's free, and there's no obligation.", href="#free-review")}
    {src}
  </div>
  <aside><nav class="toc" aria-label="On this page"><span class="eyebrow">On this page</span><ol>{toc_html}</ol></nav>{aside_extra}</aside>
</div>
</div>"""

def offer(compact=False):
    """Eligibility check card. The button goes to the partner's own quiz through our
    affiliate tracking link; build.py fills {{offer_url}} per page (with a sub ID).
    Mini quiz: 3 taps, a short "checking" screen, then on to the partner's form.
    Without JavaScript the card falls back to the plain button."""
    def opts(q, items):
        return "".join(f'<button type="button" class="mq-opt" data-q="{q}" data-v="{v}">{t}</button>' for v, t in items)
    return f"""<div class="quiz offer-card{' compact' if compact else ''}" id="free-review" data-mq>
  <div class="quiz-head"><span class="eyebrow">Free 60-second check</span><h2 class="quiz-title">Could you get out of your solar contract?</h2></div>
  <div class="mq-fallback">
    <p class="offer-lede">Answer a few quick questions about your solar contract, how it is financed and how it was sold to see if you may qualify for a free review. It's free and there's no obligation.</p>
    <a class="btn btn-lg offer-btn" href="{{{{offer_url}}}}" rel="sponsored nofollow">Check my eligibility</a>
  </div>
  <div class="mq" hidden>
    <div class="mq-bar" aria-hidden="true"><i></i></div>
    <div class="mq-step" data-step="1"><p class="mq-q"><span class="mq-n">1 of 3</span>When did you sign your solar contract?</p>
      <div class="mq-opts">{opts("signed", [("2w", "In the last 2 weeks"), ("1y", "Less than a year ago"), ("1-5y", "1 to 5 years ago"), ("5y+", "More than 5 years ago")])}</div></div>
    <div class="mq-step" data-step="2" hidden><p class="mq-q"><span class="mq-n">2 of 3</span>How is your solar system paid for?</p>
      <div class="mq-opts">{opts("type", [("lease", "Lease"), ("loan", "Loan"), ("ppa", "Power purchase agreement (PPA)"), ("unsure", "Not sure")])}</div></div>
    <div class="mq-step" data-step="3" hidden><p class="mq-q"><span class="mq-n">3 of 3</span>Were you misled about savings, tax credits or payments during the sale?</p>
      <div class="mq-opts">{opts("misled", [("yes", "Yes"), ("no", "No"), ("unsure", "Not sure")])}</div></div>
    <div class="mq-step mq-check" data-step="4" hidden aria-live="polite">
      <div class="mq-spin" aria-hidden="true"></div>
      <ul class="mq-list"><li>Checking when you signed</li><li>Checking how it is financed</li><li>Reviewing how it was sold</li></ul></div>
    <div class="mq-step mq-done" data-step="5" hidden aria-live="polite">
      <p class="mq-good">Good news: homeowners in your situation can get a free contract review.</p>
      <p class="mq-urgent" hidden>You signed recently, so you may still be inside your state's cancellation window. Don't wait.</p>
      <p class="mq-go">Taking you to the free eligibility check<span class="mq-dots"></span></p>
      <a class="btn btn-lg offer-btn mq-link" href="{{{{offer_url}}}}" rel="sponsored nofollow">Continue to my free check</a>
    </div>
  </div>
  <p class="offer-note">Free, no obligation. You'll continue on our partner's website. They pay us for referrals.</p>
</div>"""

def P(slug, crumb, title, desc, h1, body, **kw):
    d = dict(slug=slug, crumb=crumb, title=title, desc=desc, h1=h1, body=body); d.update(kw); return d

def _date_h(d):
    import datetime
    t = datetime.date.fromisoformat(d)
    return t.strftime("%B ") + str(t.day) + t.strftime(", %Y")

def _faq_heading(body):
    return body + '\n<h2 id="faq">FAQ</h2>\n{{FAQ}}\n'

# ---------------------------------------------------------------- CORE GUIDES (copy in core.py)
GUIDES = [core.G1, core.G2, core.G3, core.G4, core.G5]

def _related_from(g):
    by = {x["slug"]: x for x in GUIDES}
    return related(*[(s, by[s]["eyebrow_short"], by[s]["card_title"]) for s in g["related"]])

def guide_page(g):
    toc = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', g["body"]) + [("faq", "FAQ")]
    words = len(re.sub(r"<[^>]+>", " ", g["body"]).split())
    body = article(g["slug"], g["crumb"], g["eyebrow"], g["h1"], g["dek"], max(4, round(words / 220)),
                   f"<p>{g['answer']}</p>", toc, _faq_heading(g["body"]), _related_from(g),
                   sources_list(g["sources"]), date=g["updated"], date_h=_date_h(g["updated"]))
    return P(g["slug"], g["crumb"], g["title"], g["desc"], g["h1"], body, article=True,
             faq=list(g["faqs"]), date=g["updated"], lastmod=g["updated"])

import re

# ---------------------------------------------------------------- HOME
H = core.HOME
HOME_FAQ = list(H["faqs"])

def _chapters():
    rows = []
    for i, g in enumerate(GUIDES):
        rows.append(f'<li><a href="{g["slug"]}.html"><span class="ch-num">{i + 1:02d}</span><div><h3>{g["card_title"]}</h3><p>{g["card_desc"]}</p></div><span class="go">Read</span></a></li>')
    return "\n    ".join(rows)

HOME = f"""
<section class="hero">
  <svg class="orbit" viewBox="0 0 600 600" aria-hidden="true" focusable="false">
    <circle class="orbit-ring" cx="300" cy="300" r="240"/>
    <circle class="orbit-ring orbit-ring-2" cx="300" cy="300" r="290"/>
    <g class="orbit-sun"><g class="rays"><path d="M462 70 l10 -46"/><path d="M500 98 l34 -30"/><path d="M516 140 l44 -8"/></g><circle cx="460" cy="140" r="58"/></g>
  </svg>
  <div class="wrap hero-grid">
  <div class="hero-copy">
    <span class="eyebrow">{H["eyebrow"]}</span>
    <h1>{H["h1"]}</h1>
    <p class="lede">{H["dek"]}</p>
  </div>
  <div class="hero-quiz">{offer(compact=True)}</div>
  <section class="answer hero-answer" aria-label="Short answer">
    <span class="eyebrow"><i class="sun-dot" aria-hidden="true"></i>Short answer</span>
    <p><strong>Can you get out of a solar contract?</strong> Often, yes. Your options depend on when you signed and how it is financed:</p>
    <ul>
      <li><strong>Signed in the last few days:</strong> cancel in writing during the cooling-off period, at least 3 business days for most sales made at your home, and longer in some states.</li>
      <li><strong>Signed longer ago:</strong> look at what your lease, loan or PPA allows (buyout, transfer, payoff), and whether the sale was misrepresented.</li>
      <li><strong>Before you stop paying anything:</strong> read <a href="stop-paying-solar-loan.html">what can happen if you stop paying</a>.</li>
    </ul>
    <a href="how-to-get-out-of-a-solar-contract.html">Read the full exit guide</a>
  </section>
</div></section>

<section class="chapters"><div class="wrap">
  <span class="eyebrow">The guides, in reading order</span>
  <h2>Start with the guide that matches where you are</h2>
  <ol>
    {_chapters()}
  </ol>
</div></section>

<section class="band"><div class="wrap">
  <span class="eyebrow">How a free review works</span>
  <h2>Three steps, no obligation</h2>
  <div class="grid3">
    <div><span class="ch-num">Step 1</span><h3>Answer three questions</h3><p>When you signed, how it is financed, and how the sale went. It takes about a minute.</p></div>
    <div><span class="ch-num">Step 2</span><h3>Continue with our partner</h3><p>You finish the free eligibility check on the website of our partner, an independent solar exit company that reviews your contract.</p></div>
    <div><span class="ch-num">Step 3</span><h3>Decide on your own terms</h3><p>Ask about fees, timelines and refund terms in writing. You choose whether to go ahead.</p></div>
  </div>
</div></section>

<section class="chapters"><div class="wrap" style="max-width:860px">
  <span class="eyebrow">Common questions</span>
  <h2>Quick answers</h2>
  {{{{FAQ}}}}
  <p style="margin-top:20px"><a href="faq.html">See all solar contract questions</a></p>
</div></section>
"""

# ---------------------------------------------------------------- FAQ PAGE
FAQ_ALL = list(core.FAQ["faqs"])
FAQ_PAGE = """<div class="wrap" style="max-width:860px">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / FAQ</nav>
<header class="article-head"><span class="eyebrow">Questions homeowners ask</span><h1>Solar contract questions, answered</h1>
<p class="lede">Short, sourced answers to the questions homeowners ask most. Each one links to a full guide.</p></header>
{{FAQ}}
<div style="margin-block:40px 64px">""" + cta() + """</div>
</div>"""

# ---------------------------------------------------------------- REVIEW
REVIEW = """<div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / Free solar review</nav>
<header class="article-head"><span class="eyebrow">Free, no obligation</span><h1>See if you qualify for a free solar contract review</h1>
<p class="lede">Three quick questions, about a minute. If your situation looks like a fit, a solar exit specialist from our partner reviews your contract and explains which options may fit.</p></header>
<div class="review">
""" + offer() + """
<aside class="answer" style="align-self:start"><span class="eyebrow">What to expect</span>
  <ul><li>A short call to review your contract and how it is financed.</li><li>An explanation of the options that may fit, and the costs, in writing.</li><li>No obligation. You decide whether to go ahead.</li></ul>
  <p><strong>Have ready:</strong> your solar contract, any loan, lease or PPA agreement, a recent utility bill, and any notes on what the salesperson promised.</p>
  <p style="font-size:.85rem;color:var(--ink-soft)">{{name}} is not a law firm. Results depend on your contract and state and are not guaranteed.</p></aside>
</div>
</div>"""

# ---------------------------------------------------------------- BLOG HUB
def _guide_cards():
    return "\n  ".join(f'<a href="{g["slug"]}.html"><span class="ch-num">{g["eyebrow_short"]}</span><h2>{g["card_title"]}</h2><p>{g["card_desc"]}</p></a>' for g in GUIDES)

BLOG = f"""<div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / Articles</nav>
<header class="article-head"><span class="eyebrow">Articles</span><h1>Solar contract articles and guides</h1>
<p class="lede">Plain-language articles on cancelling, exiting and living with a residential solar contract.</p></header>
<section class="hub" aria-labelledby="latest-h"><span class="eyebrow">New</span><h2 id="latest-h">Latest articles</h2>
<div class="cards">
</div></section>
<section aria-labelledby="guides-h"><span class="eyebrow">Start here</span><h2 id="guides-h">Core guides</h2>
<div class="cards" id="articles">
  {_guide_cards()}
</div></section>
</div>"""

# ---------------------------------------------------------------- ABOUT
ABOUT = """<div class="wrap legal">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / About</nav>
<header class="article-head"><span class="eyebrow">About us</span><h1>About {{name}}</h1>
<p class="lede">A small crew that writes plain-language guides for homeowners who want out of a solar contract, and connects homeowners who ask for help with a solar exit specialist.</p></header>
<div class="prose">
<h2>What we do</h2>
<p>Solar contracts are long, the sales pitch is fast, and the rules on cancelling, financing and tax credits keep changing. Our guides explain homeowners' options in plain language and link every legal fact to its source, such as the Code of Federal Regulations, the IRS or a state statute.</p>
<h2>How we're paid</h2>
<p>Reading our guides is free. Our free eligibility check is run by our partner, {{buyer}}, an independent solar exit company, on their own website. When you click through from our pages and request a review, they pay us for the referral. We don't provide or control their services, fees or results. That relationship never changes what our guides say about your options, including options that don't involve any company at all.</p>
<h2>What we are not</h2>
<p>{{name}} is not a law firm and does not give legal advice. No result is guaranteed. For advice on your contract, talk to an attorney licensed in your state.</p>
<h2>Editorial standards</h2>
<ul><li>We cite laws and primary sources, and date every update.</li><li>We don't name or rank solar companies, installers or lenders.</li><li>We don't publish testimonials or success rates.</li><li>We include free and do-it-yourself options alongside paid ones.</li><li>We correct errors quickly. Email <span>{{email}}</span> if you spot one.</li></ul>
<h2>Contact</h2>
<p>Questions: <span>{{email}}</span>. This site is form-only and has no phone line.</p>
</div></div>"""

# ---------------------------------------------------------------- PRIVACY / TERMS
PRIVACY = """<div class="wrap legal">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / Privacy policy</nav>
<header class="article-head"><h1>Privacy policy</h1><p style="font-size:.85rem;color:var(--ink-soft)">Last updated {{updated_h}}.</p></header>
<div class="prose">
<p>This policy explains how {{name}} ("we," "us") collects, uses and shares information when you visit this site or click through to the free solar contract eligibility check.</p>

<h2>Information we collect</h2>
<ul>
<li><strong>Your answers to our three quick questions:</strong> when you use the short check on our pages, we record your answers (when you signed, how your system is financed, whether you felt misled), the page you were on, your device type and the site or campaign that sent you. We do not collect your name, email or phone number on this site.</li>
<li><strong>Information you enter in the eligibility check:</strong> the free eligibility check is on the website of our partner, {{buyer}}. When you continue to it, you leave this site, and the answers and contact details you enter there (such as your name, email address and phone number) go directly to {{buyer}}, not to us. See "Who we share it with" below.</li>
<li><strong>Information you send us directly:</strong> if you email us, we keep your message and contact details so we can reply.</li>
<li><strong>Automatic information:</strong> device and browser details, IP address, pages viewed, referring site and similar data, collected with cookies and similar technologies.</li>
</ul>

<h2>How we use it</h2>
<ul>
<li>To answer questions and handle privacy requests you send us.</li>
<li>To understand which pages and sources lead people to request a review, so {{buyer}} can pay us for referrals.</li>
<li>To run, measure and improve the site, and to prevent fraud and abuse.</li>
</ul>

<h2 id="sharing">Who we share it with</h2>
<p><strong>Our partner, {{buyer}}.</strong> The eligibility check is {{buyer}}'s own form, on their website. When you click through from this site, the link tells them you came from us, which page you came from and your answers to our three quick questions, so they can credit and pay us for the referral. What you enter in their form goes directly to {{buyer}}, an independent solar exit company, which uses it to contact you about solar contract exit services. <strong>{{buyer}} pays us for each referral</strong> that comes from this site. Their collection and use of your information is governed by their own privacy policy, and they are responsible for their own services, fees and contracts.</p>
<p><strong>Service providers</strong> who host the site, store our records and provide analytics, under agreements that limit how they can use the data.</p>
<p><strong>Advertising partners.</strong> We may use the Meta Pixel, a tool from Meta Platforms, on this site to measure our ads and show our ads to past visitors on Facebook and Instagram. We do not load the Meta Pixel if your browser sends a Global Privacy Control signal.</p>
<p><strong>Legal and safety reasons:</strong> when required by law, or to protect our rights, users or others.</p>
<p>We do not share your information with any other lead buyer. We do not sell your information to data brokers.</p>

<h2>Your choices</h2>
<ul>
<li><strong>Stop calls or texts:</strong> reply STOP to any text, tell the caller you no longer want to be contacted, or email us. Consent is never a condition of purchase.</li>
<li><strong>Access, correct or delete:</strong> email us to request a copy of the information we hold, a correction, or deletion. For information you entered in the eligibility form, contact {{buyer}} directly; if you email us, we will forward your request to them.</li>
</ul>

<h2 id="do-not-sell">Do Not Sell or Share My Personal Information</h2>
<p>Because our partner pays us for referrals that come from this site, a referral may count as a "sale" or "sharing" of personal information under California law and similar laws in other states. You have the right to opt out.</p>
<ul>
<li><strong>To opt out,</strong> email <span>{{email}}</span> with the subject line "Do Not Sell or Share" and include the name, email and phone number you used. We will stop any further sale or sharing of your information, pass your request to {{buyer}}, and confirm by email.</li>
<li><strong>Global Privacy Control:</strong> if your browser sends a Global Privacy Control signal, we treat it as a request to opt out of the sale or sharing of information collected through cookies and similar technologies on this site.</li>
<li>If you don't want to be referred, please don't complete the eligibility check on {{buyer}}'s website. Completing it sends your information directly to them.</li>
</ul>

<h2>Your state privacy rights</h2>
<p>Depending on where you live, including California, Colorado, Connecticut, Texas, Virginia and other states, you may have rights to know what information we hold about you, to get a copy, to correct or delete it, and to opt out of its sale or sharing. We won't treat you differently for using these rights. You can make a request yourself or through an authorized agent by emailing {{email}}. We will verify your request by matching the details you give us to our records.</p>

<h2>How long we keep it</h2>
<p>We keep quiz answers, emails and privacy requests for as long as needed to measure referrals, respond to you, meet our legal obligations and resolve disputes, and then delete or de-identify them. {{buyer}} decides how long it keeps the information you enter in its eligibility check.</p>

<h2>Children</h2>
<p>This site is for adults. We do not knowingly collect information from anyone under 18.</p>

<h2>Changes</h2>
<p>We will post any changes on this page and update the date at the top.</p>

<h2>Contact</h2>
<p>Questions or requests: <span>{{email}}</span>. This site is form-only and has no phone line.</p>
</div></div>"""

TERMS = """<div class="wrap legal">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / Terms of use</nav>
<header class="article-head"><h1>Terms of use</h1><p style="font-size:.85rem;color:var(--ink-soft)">Last updated {{updated_h}}.</p></header>
<div class="prose">
<p>By using this site you agree to these terms.</p>
<h2>Information only</h2>
<p>Content on {{name}} is general information about solar contracts and consumer protection laws, not legal, financial or tax advice. Laws change and every contract is different. {{name}} is not a law firm and no attorney-client relationship is formed by using this site.</p>
<h2>Referrals</h2>
<p>When you request a review, we refer you to our partner, {{buyer}}, an independent solar exit company that pays us for referrals. They are responsible for their own services, fees and contracts. Review any agreement carefully before signing.</p>
<h2>No guarantees</h2>
<p>We do not guarantee that any contract can be cancelled, that any payment will be reduced, or that any money will be refunded. Outcomes depend on your contract, your state and your situation.</p>
<h2>Limitation of liability</h2>
<p>The site is provided "as is." To the extent allowed by law, we are not liable for decisions made based on its content or for services provided by third parties.</p>
<h2>Contact</h2>
<p>{{email}}</p>
</div></div>"""

NOT_FOUND = """<div class="wrap legal">
<header class="article-head"><span class="eyebrow">404</span><h1>This page wandered off</h1>
<p class="lede">The link may be old or mistyped. Try the <a href="blog.html">list of all guides</a> or go back to the <a href="index.html">home page</a>.</p></header>
</div>"""

PAGES = [
    P("index", "Home", "How to Get Out of a Solar Contract | {{name}}", H["desc"], "Stuck with solar you regret?", HOME, faq=HOME_FAQ),
] + [guide_page(g) for g in GUIDES] + [
    P("faq", "FAQ", "Solar Contract Cancellation FAQ | {{name}}", core.FAQ["desc"], "Solar contract questions, answered", FAQ_PAGE, faq=FAQ_ALL),
    P("free-solar-review", "Free solar review", "Free Solar Contract Review | {{name}}",
      "Answer three quick questions to see if you may qualify for a free, no-obligation review of your solar lease, loan or PPA by an independent solar exit company.",
      "See if you qualify for a free solar contract review", REVIEW),
    P("blog", "Articles", "Solar Contract Articles and Guides | {{name}}", core.HUB["desc"], "Solar contract articles", BLOG),
    P("about", "About", "About {{name}} and How We're Paid", core.ABOUT["desc"], "About {{name}}", ABOUT),
    P("privacy", "Privacy policy", "Privacy Policy | {{name}}",
      "What Solar Exit Crew collects, what our partner receives when you continue to the eligibility check, how to opt out, and your state privacy rights.",
      "Privacy policy", PRIVACY),
    P("terms", "Terms of use", "Terms of Use | {{name}}", core.TERMS["desc"], "Terms of use", TERMS),
    P("404", "Page not found", "Page Not Found | {{name}}", core.NOT_FOUND["desc"], "This page wandered off", NOT_FOUND, noindex=True),
]


# ---------------------------------------------------------------- ARTICLES FROM src/articles/*.json
# The publishing routine adds one JSON file per new article. Everything else
# (page, schema, sitemap, llms.txt, blog card) is generated from it.
import json as _json, os as _os, glob as _glob

_ART_DIR = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "articles")

def _load_articles():
    arts = []
    for fp in sorted(_glob.glob(_os.path.join(_ART_DIR, "*.json"))):
        a = _json.load(open(fp))
        if a.get("status", "live") != "live":
            continue
        arts.append(a)
    arts.sort(key=lambda a: a["date"], reverse=True)
    return arts

JSON_ARTICLES = _load_articles()
_new_cards = []
for a in JSON_ARTICLES:
    slug = a["slug"]
    img = a.get("image")
    if img:
        IMG[slug] = (img["src"], img.get("width", 1536), img.get("height", 864), img["alt"])
    faq = [tuple(x) for x in a.get("faq", [])]
    vid = a.get("video")
    if vid:
        vid = dict(vid, chapters=[tuple(c) for c in vid.get("chapters", [])])
        a = dict(a, body_html=a["body_html"].replace("[[VIDEO]]", video_embed(vid["id"], vid["name"], vid["caption"])))
    else:
        a = dict(a, body_html=a["body_html"].replace("[[VIDEO]]", ""))
    rel = related(*[tuple(x) for x in a.get("related", [])]) if a.get("related") else ""
    body = article(slug, a["crumb"], a["eyebrow"], a["h1"], a["lede"], a["minutes"], a["answer_html"],
                   [tuple(x) for x in a["toc"]], a["body_html"], rel, a.get("sources_html", ""),
                   date=a["date"], date_h=_date_h(a["date"]), early_cta=a.get("early_cta", True))
    extra = dict(article=True, faq=faq, date=a["date"], lastmod=a["date"])
    if vid:
        extra["video"] = vid
    if img and img.get("og"):
        extra["og"] = img["og"]
    PAGES.insert(next(i for i, p in enumerate(PAGES) if p["slug"] == "faq"),
                 P(slug, a["crumb"], a["title"], a["desc"], a["h1"], body, **extra))
    c = a["card"]
    pic = f'<img class="card-img" src="{img["src"]}" alt="" width="{img.get("width",1536)}" height="{img.get("height",864)}" loading="lazy" decoding="async">' if img else ""
    _new_cards.append(f'<a href="{slug}.html">{pic}<span class="ch-num">{c["tag"]}</span><h2>{c["title"]}</h2><p>{c["blurb"]}</p></a>')

_bp = next(p for p in PAGES if p["slug"] == "blog")
if _new_cards:
    _bp["body"] = _bp["body"].replace('<div class="cards">\n', '<div class="cards">\n  ' + "\n  ".join(_new_cards) + "\n", 1)
    _bp["lastmod"] = JSON_ARTICLES[0]["date"]
else:
    # no routine articles yet: hide the empty "Latest articles" block
    _bp["body"] = re.sub(r'<section class="hub".*?</section>\n', "", _bp["body"], flags=re.S)
