# -*- coding: utf-8 -*-
"""Core page copy for Solar Exit Crew (home, the five core guides, FAQ, review, about).
Used by content.py. Routine articles live in src/articles/*.json instead.

Rules: no company/installer/lender names, no guarantees, write "potentially"
before any refund or money-back statement, no em dashes, cite primary sources.
When you edit a page, change its "updated" date (that drives sitemap lastmod).
"""

SITE_VERSION = "20261012b"

# ---------------------------------------------------------------------------
# Primary sources (verified October 2026)
# ---------------------------------------------------------------------------
S = {
    "ftc_rule": ("16 CFR Part 429, Rule Concerning Cooling-Off Period for Sales Made at Homes or at Certain Other Locations (eCFR)",
                 "https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-429"),
    "ftc_cool": ("FTC Consumer Advice: Buyer's remorse and the FTC's Cooling-Off Rule",
                 "https://consumer.ftc.gov/articles/buyers-remorse-ftcs-cooling-rule-may-help"),
    "ftc_solar": ("FTC Consumer Advice: Solar power for your home",
                  "https://consumer.ftc.gov/articles/solar-power-your-home"),
    "ftc_blog": ("FTC Business Blog: Don't waste your energy on a solar scam (August 2024)",
                 "https://www.ftc.gov/business-guidance/blog/2024/08/dont-waste-your-energy-solar-scam"),
    "cfpb_solar": ("CFPB Issue Spotlight: Solar financing (August 2024)",
                   "https://www.consumerfinance.gov/data-research/research-reports/issue-spotlight-solar-financing/"),
    "regz": ("CFPB: Regulation Z, 12 CFR 1026.23, Right of rescission",
             "https://www.consumerfinance.gov/rules-policy/regulations/1026/23/"),
    "pace": ("CFPB: Residential Property Assessed Clean Energy financing final rule, executive summary",
             "https://files.consumerfinance.gov/f/documents/cfpb_PACE_rule_executive_summary.pdf"),
    "25d": ("26 U.S.C. 25D, Residential clean energy credit (as amended by Public Law 119-21)",
            "https://www.law.cornell.edu/uscode/text/26/25D"),
    "irs_credit": ("IRS: Residential Clean Energy Credit",
                   "https://www.irs.gov/credits-deductions/residential-clean-energy-credit"),
    "irs_faq": ("IRS: FAQs for modification of sections 25C, 25D and other credits under Public Law 119-21",
                "https://www.irs.gov/newsroom/faqs-for-modification-of-sections-25c-25d-25e-30c-30d-45l-45w-and-179d-under-public-law-119-21-139-stat-72-july-4-2025-commonly-known-as-the-one-big-beautiful-bill-act-obbb"),
    "48e": ("26 U.S.C. 48E, Clean electricity investment credit",
            "https://www.law.cornell.edu/uscode/text/26/48E"),
    "ucc102": ("UCC 9-102, Definitions (fixtures, fixture filing)", "https://www.law.cornell.edu/ucc/9/9-102"),
    "ucc334": ("UCC 9-334, Priority of security interests in fixtures", "https://www.law.cornell.edu/ucc/9/9-334"),
    "ucc502": ("UCC 9-502, Contents of financing statement", "https://www.law.cornell.edu/ucc/9/9-502"),
    "ucc604": ("UCC 9-604, Procedure if security agreement covers fixtures", "https://www.law.cornell.edu/ucc/9/9-604"),
    "fcra": ("15 U.S.C. 1681c, Requirements relating to information contained in consumer reports",
             "https://www.law.cornell.edu/uscode/text/15/1681c"),
    "cfpb_credit": ("CFPB: How long does negative information remain on my credit report?",
                    "https://www.consumerfinance.gov/ask-cfpb/how-long-does-negative-information-remain-on-my-credit-report-en-323/"),
    "doe_fin": ("U.S. Department of Energy: Homeowner's Guide to Solar Financing: Leases, Loans and PPAs",
                "https://www.energy.gov/eere/solar/downloads/homeowners-guide-solar-financing-leases-loans-and-ppas"),
    "cesa_pdf": ("Clean Energy States Alliance, Homeowner's Guide to Solar Financing (DOE-funded, hosted by South Carolina ORS)",
                 "https://solar.sc.gov/sites/orssolar/files/Documents/financing-a-system/documents/homeowners-guide-to-solar-financing.pdf"),
    "ca_cpuc": ("California Public Utilities Commission: Solar Consumer Protection Guide (2025)",
                "https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/solar-guide/2025-versions/solarguide25.pdf"),
    "ca_cslb_doc": ("California CSLB: Solar Energy System Disclosure Document",
                    "https://web.cslb.ca.gov/Resources/Contractors/SolarDisclosureDoc.pdf"),
    "ca_cslb_rtc": ("California CSLB: Notice of the three-day right to cancel (seniors: five business days)",
                    "https://www.cslb.ca.gov/Resources/Contractors/RightToCancel.Dec2020.Eng.pdf"),
    "nv_sb293": ("Nevada SB 293 (2023), residential solar agreements", "https://archive.leg.state.nv.us/Session/82nd2023/Bills/SB/SB293_EN.pdf"),
    "nv_ag": ("Nevada Attorney General: warning about solar scams (2023)",
              "https://ag.nv.gov/News/PR/2023/For_National_Consumer_Protection_Week,_Attorney_General_Ford_Warns_Nevadans_about_Solar_Scams/"),
    "az_1763": ("Arizona Revised Statutes 44-1763, solar energy device sales and leases", "https://www.azleg.gov/ars/44/01763.htm"),
    "az_5004": ("Arizona Revised Statutes 44-5004, home solicitation sales, buyer's right to cancel", "https://www.azleg.gov/ars/44/05004.htm"),
    "tx_tdlr": ("Texas Department of Licensing and Regulation: Residential solar retailers", "https://www.tdlr.texas.gov/residential-solar-retailers/effect.htm"),
    "tx_sb1036": ("Texas Legislature: SB 1036 bill analysis (2025)", "https://capitol.texas.gov/tlodocs/89R/analysis/html/SB01036F.htm"),
    "fl_501": ("Florida Statutes 501.025, home solicitation sale, buyer's right to cancel", "https://www.flsenate.gov/Laws/Statutes/2025/501.025"),
    "fl_520": ("Florida Statutes 520.72, home improvement finance, right to cancel", "https://www.flsenate.gov/Laws/Statutes/2025/520.72"),
    "ri": ("Rhode Island General Laws 5-93-11, residential solar, right to cancel", "https://webserver.rilegislature.gov/Statutes/TITLE5/5-93/5-93-11.htm"),
    "co": ("Colorado General Assembly: SB25-299, residential solar consumer protections", "https://leg.colorado.gov/bills/SB25-299"),
    "md": ("Maryland Department of Labor: Door-to-Door Sales Act", "https://labor.maryland.gov/license/mhic/mhicdoortodoor.shtml"),
    "ma": ("Massachusetts General Laws chapter 93, section 48", "https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter93/Section48"),
    "ny": ("New York Personal Property Law section 428", "https://www.nysenate.gov/legislation/laws/PEP/428"),
    "or": ("Oregon Revised Statutes chapter 83 (83.710 to 83.730)", "https://www.oregonlegislature.gov/bills_laws/ors/ors083.html"),
    "nc": ("North Carolina General Statutes 25A-39", "https://www.ncleg.gov/enactedlegislation/statutes/html/bysection/chapter_25a/gs_25a-39.html"),
    "mn": ("Minnesota Statutes 325G.07", "https://www.revisor.mn.gov/statutes/cite/325G.07"),
    "mi": ("Michigan Compiled Laws 445.113", "https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-445-113"),
    "reportfraud": ("FTC: ReportFraud.ftc.gov", "https://reportfraud.ftc.gov"),
    "cfpb_complaint": ("CFPB: Submit a complaint", "https://www.consumerfinance.gov/complaint/"),
    "cslb_cons": ("California CSLB: Consumers", "https://www.cslb.ca.gov/consumers"),
}


def src(*keys):
    return [S[k] for k in keys]


UPDATED = "2026-12-14"

# ---------------------------------------------------------------------------
# HOME
# ---------------------------------------------------------------------------
HOME = {
    "slug": "",
    "kind": "home",
    "crumb": "Home",
    "updated": UPDATED,
    "title": "How to Get Out of a Solar Contract | Solar Exit Crew",
    "desc": "Stuck in a solar lease, loan or PPA? Plain answers on cancelling a new contract, spotting misleading sales and the exit options that may fit yours.",
    "eyebrow": "A field guide for US solar homeowners",
    "h1": "Stuck with solar you regret? Find the exit that fits your contract.",
    "dek": ("Maybe the savings never showed up, the tax credit was not what you were told, or the payment "
            "jumped. Our crew breaks down how to cancel a new contract, what your lease, loan or power purchase "
            "agreement allows, and the red flags worth acting on."),
    "points": [
        "Federal and state cancellation windows, with the statute for each",
        "Lease, loan and PPA exit options side by side",
        "Free review with an independent solar exit company, if you want one",
    ],
    "answer": ("You may be able to get out of a solar contract, but the path depends on when you signed and how it is "
               "financed. A contract signed in the last few days can often be cancelled in writing under federal "
               "and state cooling-off rules. Older contracts usually mean a buyout, transfer, payoff or a claim "
               "that the sale was misrepresented."),
    "body": """
<h2 id="how-it-works">How a free review works</h2>
<ol class="steps">
<li><strong>Answer four questions.</strong> How the sale started, whether you lease or own, and whether you were misled.</li>
<li><strong>A specialist reaches out.</strong> Our partner, an independent solar exit company, reviews your contract details for free.</li>
<li><strong>You decide.</strong> They explain which options may fit and what they charge. You are never obligated to sign anything.</li>
</ol>
<p>We are a consumer information and referral service, not a law firm. Read <a href="about.html">how we are paid</a> before you request a review.</p>
""",
    "faqs": [
        ("Can I cancel a solar contract after signing?",
         "<p>Often yes, if you act fast. When a solar contract is signed at your home, the FTC Cooling-Off Rule generally gives you until midnight of the third business day to cancel in writing, and several states give more time. See <a href=\"solar-contract-cancellation-period.html\">cancellation periods by state</a>.</p>"),
        ("What if the cancellation window has passed?",
         "<p>You still have options, but they depend on your contract. A lease or PPA may allow a buyout or a transfer to a home buyer, a loan can be paid off or refinanced, and a sale built on false statements may support a complaint or a claim. Our guide to <a href=\"how-to-get-out-of-a-solar-contract.html\">every way out</a> compares them.</p>"),
        ("Is the 30% federal solar tax credit still available?",
         "<p>Not for systems you own that were installed after 2025. Under 26 U.S.C. 25D as amended in July 2025, the residential clean energy credit does not apply to expenditures made after December 31, 2025, and the IRS treats an expenditure as made when installation is completed.</p>"),
        ("Do I have to pay for the review?",
         "<p>No. The review is free and there is no obligation. If you later hire the exit company, ask them about their fees and potentially refundable amounts in writing before you sign.</p>"),
        ("Are you a law firm?",
         "<p>No. Solar Exit Crew is a consumer information and referral service. We do not give legal advice. For advice on your contract, talk to a licensed attorney in your state.</p>"),
    ],
}

# ---------------------------------------------------------------------------
# GUIDE 01
# ---------------------------------------------------------------------------
G1 = {
    "slug": "how-to-get-out-of-a-solar-contract",
    "kind": "guide",
    "crumb": "How to get out of a solar contract",
    "published": UPDATED, "updated": UPDATED,
    "title": "How to Get Out of a Solar Contract: Every Option Compared",
    "desc": "Every legitimate way out of a solar contract compared: cooling-off cancellation, loan rescission, buyouts, transfers, payoffs and misrepresentation claims.",
    "eyebrow": "Guide 01 / Exit options",
    "eyebrow_short": "Guide 01",
    "card_title": "How to get out of a solar contract",
    "card_desc": "Every legitimate option compared, from a three-day cancellation to a buyout or a misrepresentation claim.",
    "h1": "How to get out of a solar contract: every legitimate option, compared",
    "dek": ("There is no single escape hatch. Whether you can walk away, and what it costs, depends on how long ago you "
            "signed, whether you lease, finance or own, and what you were told at the kitchen table."),
    "img_alt": "Illustration of a house with rooftop solar panels, a contract and a calendar linked by curved arrows",
    "img_caption": "Your exit route depends on timing, financing type and how the sale was made.",
    "answer": ("The fastest way out is cancelling within the cooling-off period, which is at least three business days "
               "for most solar contracts signed at home. After that, your options are the ones your contract allows, "
               "such as a buyout, transfer or payoff, or a complaint or claim if the sale was misrepresented."),
    "related": ["solar-contract-cancellation-period", "solar-lease-vs-loan-vs-ppa", "solar-scams-and-misrepresentation"],
    "body": """
<h2 id="first-three-questions">Start with three questions</h2>
<p>Before you call anyone, pull out your contract and any loan documents and answer these:</p>
<ul>
<li><strong>When did you sign?</strong> If it was in the last few days, a cancellation window may still be open. Check our <a href="solar-contract-cancellation-period.html">cancellation periods by state</a> today, not tomorrow.</li>
<li><strong>Do you lease, finance or own outright?</strong> A lease or power purchase agreement (PPA) means a company owns the panels. A loan means you own them and owe a lender. Our <a href="solar-lease-vs-loan-vs-ppa.html">lease vs loan vs PPA guide</a> explains how that changes your exit.</li>
<li><strong>What were you told?</strong> Write down every promise about savings, tax credits, rebates and monthly payments, and compare it to the paperwork.</li>
</ul>

<h2 id="options-compared">Your options at a glance</h2>
<div class="table-wrap"><table>
<thead><tr><th>Option</th><th>When it may fit</th><th>What to watch</th></tr></thead>
<tbody>
<tr><td>Cooling-off cancellation</td><td>You signed at home or away from the seller's business in the last 3 to 7 business days, depending on your state</td><td>Must be in writing and sent before the deadline</td></tr>
<tr><td>Loan rescission</td><td>Your loan put a security interest on your main home</td><td>Usually 3 business days, longer if required notices were never delivered</td></tr>
<tr><td>Missing notice</td><td>You never received the required cancellation notice</td><td>In some states the clock has not started yet</td></tr>
<tr><td>Buyout or early termination</td><td>Lease or PPA that allows it</td><td>The price is set by your contract and can be high</td></tr>
<tr><td>Transfer on home sale</td><td>You are selling the house</td><td>The buyer may need to qualify and fees may apply</td></tr>
<tr><td>Payoff or refinance</td><td>You own the system with a loan</td><td>Removes the solar loan but not the system</td></tr>
<tr><td>Complaint or claim</td><td>You were misled about savings, credits or terms</td><td>Needs documents; outcomes are never certain</td></tr>
</tbody></table></div>

<h2 id="cooling-off">1. Cancel inside the cooling-off window</h2>
<p>The FTC Cooling-Off Rule covers sales of $25 or more made at your home. You can cancel until midnight of the third business day after the sale, and for this rule Saturdays count as business days while Sundays and federal holidays do not. The seller has to give you a dated contract, a cancellation statement and two copies of a Notice of Cancellation form.</p>
<p>Several states go further for solar. Texas gives five business days for residential solar purchases and leases, Rhode Island gives seven, and California gives buyers 65 and older five business days. If you cancel in time, you can potentially get back what you paid: the federal rule gives the seller 10 business days to return payments and cancel any security interest.</p>

<h2 id="loan-rescission">2. Rescind a loan secured by your home</h2>
<p>If your solar financing put a security interest on your principal dwelling, such as a home equity loan, federal Truth in Lending rules generally let you rescind until midnight of the third business day after the latest of signing, receiving the rescission notice or receiving the key loan disclosures. If the notice or disclosures were never delivered, the right can last up to three years. Rescinding voids the security interest, and the lender has 20 calendar days to potentially return fees you paid.</p>

<h2 id="missing-notice">3. Check whether you got the required notice</h2>
<p>Many sellers skip or rush the paperwork. That matters, because in some states the window does not start until the notice is given. In New York and Oregon, for example, a buyer who never received a compliant notice can cancel by any written means until the seller complies. In Massachusetts the three days do not start until the required terms and a signed copy are provided. In Nevada, a solar agreement can be voidable if the company knowingly fails to follow the state's solar rules.</p>

<h2 id="buyout-transfer">4. Buy out or transfer a lease or PPA</h2>
<p>With a lease or PPA you do not own the panels, so you cannot just remove them. Read the early termination, purchase option and transfer sections. The FTC notes that these contracts may require notice before a home sale and may limit transfers to buyers who meet credit requirements, with fees.</p>

<h2 id="payoff-refinance">5. Pay off or refinance a solar loan</h2>
<p>If you own the system with a loan, paying it off ends the debt. The CFPB found that many solar loans assume you will make a large prepayment, often tied to a tax credit, and re-amortize to a higher payment around month 19 if you do not. If your payment jumped, that is likely why. Compare the payoff amount with other financing, and ask the lender in writing whether a UCC fixture filing will be released when the loan is paid.</p>

<h2 id="misrepresentation">6. Act on misrepresentation</h2>
<p>If the salesperson promised savings that never appeared, described a loan as a lease, called the tax credit a rebate, or said the panels were free, document it. Federal regulators flag these exact pitches as warning signs. Our guide to <a href="solar-scams-and-misrepresentation.html">solar sales red flags</a> covers where to report and how to vet anyone offering to help.</p>

<h2 id="what-not-to-do">What not to do</h2>
<ul>
<li><strong>Do not just stop paying.</strong> Missed payments can lead to collections, credit damage and in some cases action against the equipment. Read <a href="stop-paying-solar-loan.html">what happens if you stop paying</a> first.</li>
<li><strong>Do not pay anyone who guarantees a result.</strong> No company can promise that a contract will be cancelled.</li>
<li><strong>Do not miss a deadline while you research.</strong> If you are inside a cancellation window, send the written notice first.</li>
</ul>
""",
    "faqs": [
        ("Can I get out of a solar lease early?",
         "<p>Usually only on the terms your lease allows, such as a buyout, early termination fee or transfer to a new homeowner. If the lease was signed in the last few days, a cooling-off cancellation may still be possible.</p>"),
        ("Can I cancel a solar contract after installation?",
         "<p>The cooling-off window is short and some states end it before installation. After that, cancellation usually depends on whether required notices were given, whether the sale was misrepresented, and what your contract allows.</p>"),
        ("Will getting out of a solar contract hurt my credit?",
         "<p>Cancelling within a legal window should not. Stopping payments on a loan or lease can, because late and collection accounts can be reported for up to seven years.</p>"),
        ("Do I need a lawyer to get out of a solar contract?",
         "<p>Not always. A timely cooling-off cancellation is a letter you can send yourself. For older contracts or misrepresentation claims, many homeowners speak with a consumer protection attorney or an exit company.</p>"),
    ],
    "sources": src("ftc_rule", "ftc_cool", "regz", "ftc_solar", "cfpb_solar", "tx_tdlr", "ri", "ca_cslb_rtc", "ny", "or", "ma", "nv_sb293"),
}

# ---------------------------------------------------------------------------
# GUIDE 02
# ---------------------------------------------------------------------------
G2 = {
    "slug": "solar-contract-cancellation-period",
    "kind": "guide",
    "crumb": "Cancellation periods by state",
    "published": UPDATED, "updated": UPDATED,
    "title": "Solar Contract Cancellation Period by State + Sample Letter",
    "desc": "How long you have to cancel a new solar contract, state by state, how business days are counted, and a sample cancellation letter you can send today.",
    "eyebrow": "Guide 02 / Cancel a new contract",
    "eyebrow_short": "Guide 02",
    "card_title": "Cancel a new solar contract",
    "card_desc": "Cooling-off periods by state, how to count the days, and a sample cancellation letter.",
    "h1": "Cancelling a new solar contract: cooling-off periods by state",
    "dek": ("Signed at the kitchen table and regretting it? You may be able to cancel for any reason. The clock is short, "
            "so read the deadline in your paperwork and send your notice in writing today."),
    "img_alt": "Illustration of a calendar, a solar contract marked with a red X and a house with rooftop panels",
    "img_caption": "Cooling-off windows are counted in business days and start when you sign.",
    "answer": ("Under the FTC Cooling-Off Rule you can cancel a solar sale made at your home until midnight of the third "
               "business day after signing. Some states give more time for solar, such as five business days in Texas "
               "and seven days in Rhode Island. Send a signed written notice before the deadline."),
    "related": ["how-to-get-out-of-a-solar-contract", "solar-lease-vs-loan-vs-ppa", "stop-paying-solar-loan"],
    "body": """
<h2 id="how-it-works">How the cooling-off period works</h2>
<p>The federal Cooling-Off Rule applies when a seller personally solicits you and you agree to buy, lease or rent somewhere other than the seller's place of business, such as your home, for $25 or more. You do not need a reason to cancel. You only need to tell the seller in writing, on time.</p>
<ul>
<li><strong>Business days.</strong> For the federal rule, every day except Sundays and federal holidays counts, so Saturday counts.</li>
<li><strong>Deadline.</strong> Midnight of the third business day after the sale. Mailing your notice by that deadline is enough; use certified mail with a return receipt so you can prove the date.</li>
<li><strong>Paperwork.</strong> The seller must give you a dated contract in the language of the sales pitch, a bold cancellation statement and two copies of a Notice of Cancellation, and must tell you about the right out loud.</li>
<li><strong>Money back.</strong> After a valid cancellation you can potentially recover what you paid: the seller has 10 business days to refund payments, return any trade-in and cancel any security interest.</li>
</ul>
<p>State law can add rights on top of the federal rule but cannot take them away. If your state gives you longer, the longer window applies.</p>

<h2 id="by-state">Cancellation windows by state</h2>
<p>This table covers states with longer windows, solar-specific rules or rules about missing notices. Always confirm the deadline printed in your own contract, since laws change and some windows start later than signing.</p>
<div class="table-wrap"><table>
<thead><tr><th>Where you signed</th><th>Window</th><th>Notes and citation</th></tr></thead>
<tbody>
<tr><td>Any state (federal rule)</td><td>3 business days</td><td>Sales of $25 or more at your home. 16 CFR Part 429</td></tr>
<tr><td>Arizona</td><td>At least 3 business days</td><td>Solar sales and leases must give a separately acknowledged right to rescind that ends before installation. A.R.S. 44-1763</td></tr>
<tr><td>California</td><td>3 business days; 5 if you are 65 or older</td><td>Home improvement contracts, including solar, signed away from the contractor's business. Solar contracts must include the state Solar Energy System Disclosure Document</td></tr>
<tr><td>Colorado</td><td>At least 3 business days</td><td>For solar agreements signed on or after July 1, 2026, the window does not start until the required welcome call. SB25-299</td></tr>
<tr><td>Florida</td><td>3 business days</td><td>Home solicitation sales over $25. Fla. Stat. 501.025. Home improvement finance contracts also have 3 business days. Fla. Stat. 520.72</td></tr>
<tr><td>Maryland</td><td>5 business days; 7 if you are 65 or older</td><td>Door-to-door sales. Maryland Door-to-Door Sales Act</td></tr>
<tr><td>Massachusetts</td><td>3 business days</td><td>The window does not start until required terms and a signed copy are provided. M.G.L. c. 93, s. 48</td></tr>
<tr><td>Nevada</td><td>3 business days</td><td>Solar purchases, leases and power purchase agreements. Notice may be emailed. SB 293 (2023)</td></tr>
<tr><td>New York</td><td>3 business days</td><td>Until the seller gives a compliant notice, you can cancel by any means. Personal Property Law 428</td></tr>
<tr><td>Oregon</td><td>3 business days</td><td>Saturdays, Sundays and holidays are not counted. Notice failures extend the right. ORS 83.710 to 83.730</td></tr>
<tr><td>Rhode Island</td><td>7 days</td><td>Residential solar. Send by registered or certified mail. R.I. Gen. Laws 5-93-11</td></tr>
<tr><td>Texas</td><td>5 business days</td><td>Residential solar purchases and leases. An affiliated or referred loan must be cancelled too. Occupations Code 1806.156</td></tr>
<tr><td>Michigan, Minnesota, North Carolina</td><td>3 business days</td><td>Home solicitation sales. MCL 445.113; Minn. Stat. 325G.07; N.C.G.S. 25A-39</td></tr>
</tbody></table></div>
<p>Did your solar loan come from a separate lender? If the loan put a security interest on your main home, you may also have a separate three business day right to rescind the loan under federal Truth in Lending rules. Our guide to <a href="how-to-get-out-of-a-solar-contract.html">every way out of a solar contract</a> explains how that works.</p>

<h2 id="step-by-step">How to cancel, step by step</h2>
<ol class="steps">
<li><strong>Find the deadline.</strong> Look for the Notice of Cancellation or right to cancel section. If you cannot find one, note that too; it may matter later.</li>
<li><strong>Use the seller's form or write a letter.</strong> Sign and date the Notice of Cancellation, or use the sample below.</li>
<li><strong>Send it the way your contract says.</strong> Use certified mail with a return receipt, and also email if your contract or state allows it (Nevada does).</li>
<li><strong>Cancel the financing too.</strong> If you signed a loan or a lease with a separate company, send that company a copy. Our <a href="solar-lease-vs-loan-vs-ppa.html">lease vs loan vs PPA guide</a> explains who owns what.</li>
<li><strong>Keep proof.</strong> Save copies, receipts and photos of everything you mailed.</li>
<li><strong>Do not let installation start.</strong> Tell the company in writing that you have cancelled and that no work should begin.</li>
</ol>

<h2 id="sample-letter">Sample cancellation letter</h2>
<div class="letter">
<p>[Your name]<br>[Your address]<br>[Date]</p>
<p>[Company name]<br>[Address from your contract]</p>
<p><strong>Re: Notice of cancellation, contract dated [date], [contract or account number]</strong></p>
<p>I am cancelling the solar contract I signed on [date] for the property at [address], including any related lease, power purchase agreement or financing agreement. I am exercising my right to cancel under the federal Cooling-Off Rule (16 CFR Part 429) and applicable [state] law.</p>
<p>Please refund all payments I made, cancel any security interest or filing connected with this contract, and confirm in writing that the contract is cancelled. Do not begin or continue any installation work.</p>
<p>Sincerely,<br>[Signature]<br>[Printed name]</p>
</div>
<p>This letter is a general template, not legal advice. Edit it to match your contract and state.</p>

<h2 id="missed-deadline">If you missed the deadline</h2>
<p>A missed window is not always the end. First check whether you ever received the required notice, because in some states the clock has not started. Then look at what your contract allows, and whether what you were told matches what you signed. If payments are already a strain, read <a href="stop-paying-solar-loan.html">what happens if you stop paying</a> before you skip one, or request a <a href="free-solar-review.html">free solar contract review</a>.</p>
""",
    "faqs": [
        ("Is there a 3-day right to cancel a solar contract?",
         "<p>Yes, for most solar sales made at your home. The FTC Cooling-Off Rule gives you until midnight of the third business day, and some states give longer.</p>"),
        ("Do Saturdays count as business days?",
         "<p>Under the federal rule, yes. Only Sundays and federal holidays are excluded. Some states count differently; Oregon, for example, also excludes Saturdays.</p>"),
        ("Can I cancel a solar contract by email?",
         "<p>Only if your contract or state allows it. Nevada allows email for solar agreements. Otherwise send the notice by certified mail with a return receipt and keep proof.</p>"),
        ("Do I get my deposit back if I cancel in time?",
         "<p>You can potentially get your deposit back. The federal rule requires the seller to refund payments within 10 business days of a valid cancellation, though a few state solar laws allow narrow exceptions, so check your contract.</p>"),
        ("Do seniors get more time to cancel?",
         "<p>In some states. California gives buyers 65 and older five business days for home improvement contracts, and Maryland gives seven business days for door-to-door sales.</p>"),
    ],
    "sources": src("ftc_rule", "ftc_cool", "az_1763", "ca_cpuc", "ca_cslb_doc", "ca_cslb_rtc", "co", "fl_501", "fl_520", "md", "ma",
                   "nv_sb293", "ny", "or", "ri", "tx_tdlr", "tx_sb1036", "mi", "mn", "nc", "regz"),
}

# ---------------------------------------------------------------------------
# GUIDE 03
# ---------------------------------------------------------------------------
G3 = {
    "slug": "solar-lease-vs-loan-vs-ppa",
    "kind": "guide",
    "crumb": "Lease vs loan vs PPA",
    "published": UPDATED, "updated": UPDATED,
    "title": "Solar Lease vs Loan vs PPA: How Your Exit Options Differ",
    "desc": "Lease, loan or PPA? Who owns the panels, who gets the tax credit and what each one means if you want out or need to sell your home. Plain-language guide.",
    "eyebrow": "Guide 03 / Know what you signed",
    "eyebrow_short": "Guide 03",
    "card_title": "Solar lease vs loan vs PPA",
    "card_desc": "Who owns the panels, who gets the credits, and how each one changes your way out.",
    "h1": "Solar lease vs loan vs PPA: how your exit options differ",
    "dek": ("Many homeowners are not sure what they signed. Some were told it was a lease when it was a loan, or the "
            "other way around. Here is how to tell, and why it changes everything about getting out."),
    "img_alt": "Illustration of three paths from a solar home to a key, a document and a power meter",
    "img_caption": "Ownership decides who can cancel, sell, transfer or claim credits.",
    "answer": ("With a loan you own the panels and owe a lender. With a lease you pay to use panels a company owns, and with a "
               "PPA you buy the power they produce. Loans end through payoff or refinance, while leases and PPAs usually "
               "end through a buyout, a transfer to a home buyer or a contract term."),
    "related": ["how-to-get-out-of-a-solar-contract", "stop-paying-solar-loan", "solar-contract-cancellation-period"],
    "body": """
<h2 id="the-three-types">The three ways solar is sold</h2>
<ul>
<li><strong>Loan (or cash).</strong> You own the system. A lender may hold a lien or a UCC fixture filing until the loan is paid.</li>
<li><strong>Lease.</strong> A company installs and owns the system and you pay a monthly fee to use it, often for 20 years or more.</li>
<li><strong>Power purchase agreement (PPA).</strong> A company installs and owns the system and you pay for the electricity it produces at a set rate, which may rise each year.</li>
</ul>

<h2 id="side-by-side">Side by side</h2>
<div class="table-wrap"><table>
<thead><tr><th></th><th>Loan</th><th>Lease</th><th>PPA</th></tr></thead>
<tbody>
<tr><td>Who owns the panels</td><td>You</td><td>The company</td><td>The company</td></tr>
<tr><td>What you pay</td><td>Loan payments</td><td>Fixed monthly fee</td><td>Per unit of power produced</td></tr>
<tr><td>Who claims tax credits</td><td>You, if any apply</td><td>The company</td><td>The company</td></tr>
<tr><td>Paper that may be on your property records</td><td>Lien or UCC fixture filing</td><td>Check your county records</td><td>Check your county records</td></tr>
<tr><td>If you sell the home</td><td>Pay off the loan or the buyer assumes it</td><td>Transfer to the buyer or buy out</td><td>Transfer to the buyer or buy out</td></tr>
<tr><td>Main exit routes</td><td>Payoff, refinance, rescission</td><td>Buyout, early termination, transfer</td><td>Buyout, early termination, transfer</td></tr>
</tbody></table></div>

<h2 id="how-to-tell">How to tell which one you have</h2>
<p>Look at the first pages of your contract and your monthly statement. A loan will show an annual percentage rate, a finance charge and a lender name separate from the installer. A lease shows a monthly rent and an equipment schedule. A PPA bills a price per kilowatt hour. If the paperwork says loan but you were told it was a lease or a free program, that gap is worth writing down and may be a <a href="solar-scams-and-misrepresentation.html">sales red flag</a>.</p>

<h2 id="tax-credits">Tax credits: what changed</h2>
<p>For years, solar loans were sold on the promise of a 30% federal tax credit. For systems you own, that credit is the residential clean energy credit under 26 U.S.C. 25D. Public Law 119-21, signed in July 2025, ended it for expenditures made after December 31, 2025, and the IRS treats an expenditure as made when installation is completed. A system you own that was installed in 2026 does not qualify, even if you paid in 2025.</p>
<p>With a lease or PPA, the company that owns the system claims the tax credits and incentives, not you. If you were told you would personally get a credit or a check on a leased system, ask for that promise in writing.</p>

<h2 id="exit-by-type">Exit options by type</h2>
<p><strong>Loan.</strong> Within days of signing you may be able to cancel the sale and, if the loan is secured by your home, rescind the loan. Later, the main routes are payoff or refinance. The CFPB found that dealer fees often add 30% or more to the loan principal, so compare the payoff figure with the cash price you were quoted. Be careful with missed payments; see <a href="stop-paying-solar-loan.html">what happens if you stop paying a solar loan</a>.</p>
<p><strong>Lease and PPA.</strong> Read the purchase option, early termination and transfer sections. The FTC notes that a buyer of your home may need to meet the company's credit requirements and that fees may apply. If you signed recently, check your <a href="solar-contract-cancellation-period.html">cancellation window</a> first.</p>

<h2 id="selling-your-home">Selling a home with solar</h2>
<p>Many homeowners first discover the problem when they try to sell. Solar lenders commonly record a UCC fixture filing in the property records. The CFPB has warned that these filings can cloud the title and may need to be released or subordinated before a sale or refinance. Ask for a payoff letter or transfer packet early, well before closing. Our guide on <a href="how-to-get-out-of-a-solar-contract.html">every way out</a> compares the options.</p>
""",
    "faqs": [
        ("Is a solar lease better than a loan?",
         "<p>Neither is better for everyone. A loan means you own the system and its value, but you carry the debt. A lease or PPA means the company owns and maintains it, but you are bound to its terms for many years.</p>"),
        ("Can I buy out my solar lease?",
         "<p>Many leases and PPAs include a purchase option or early termination price. The amount is set by your contract, so ask the company for a written buyout quote.</p>"),
        ("Do I get the solar tax credit on a lease?",
         "<p>No. The company that owns the system claims the credits. For systems you own, the federal residential credit ended for installations completed after December 31, 2025.</p>"),
        ("What happens to a solar PPA when I sell my house?",
         "<p>Usually the buyer takes over the agreement if they qualify, or you buy out the system. Contracts often require advance notice before a sale.</p>"),
    ],
    "sources": src("ftc_solar", "doe_fin", "cesa_pdf", "25d", "irs_credit", "irs_faq", "48e", "cfpb_solar", "ucc102"),
}

# ---------------------------------------------------------------------------
# GUIDE 04
# ---------------------------------------------------------------------------
G4 = {
    "slug": "solar-scams-and-misrepresentation",
    "kind": "guide",
    "crumb": "Solar sales red flags",
    "published": UPDATED, "updated": UPDATED,
    "title": "Solar Sales Misrepresentation and Scams: Red Flags",
    "desc": "Common misleading solar sales pitches, how to document what you were told, how to vet a solar exit company and where to report a problem with a contract.",
    "eyebrow": "Guide 04 / Red flags",
    "eyebrow_short": "Guide 04",
    "card_title": "Solar sales red flags and scams",
    "card_desc": "Misleading pitches regulators warn about, how to vet an exit company, and where to report.",
    "h1": "Solar sales misrepresentation and scams: red flags and what to do",
    "dek": ("Free panels. A tax credit that pays for everything. A bill that drops to zero. If the pitch sounded better than "
            "the paperwork reads, you are not alone, and regulators have been warning about these exact lines."),
    "img_alt": "Illustration of a magnifying glass over a solar contract next to a house with panels and warning icons",
    "img_caption": "Compare every promise you were given with what the contract actually says.",
    "answer": ("Common red flags include free or no-cost panels, guaranteed savings, a tax credit described as a rebate or "
               "check, and loan terms presented as a lease. If you were misled, gather your documents, write down what "
               "you were told, and report it to your state attorney general and the FTC."),
    "related": ["how-to-get-out-of-a-solar-contract", "solar-contract-cancellation-period", "solar-lease-vs-loan-vs-ppa"],
    "body": """
<h2 id="red-flags">Pitches regulators warn about</h2>
<p>The FTC and the Consumer Financial Protection Bureau have both described the same patterns in residential solar sales:</p>
<ul>
<li><strong>"The panels are free."</strong> The FTC says free or no-cost solar offers are a scam sign. Someone always pays, usually through a long lease, PPA or loan.</li>
<li><strong>"You will save money from day one."</strong> Overpromised savings are a common complaint. Savings depend on your usage, utility rates and contract terms, none of which a salesperson can guarantee.</li>
<li><strong>"The tax credit pays you back."</strong> The CFPB found marketing often assumes you will get the full federal credit and shows a net cost after it. For systems you own installed after 2025, the federal residential credit no longer applies.</li>
<li><strong>"Your payment stays the same."</strong> Many solar loans re-amortize to a higher payment if you do not make a large prepayment, often around month 19.</li>
<li><strong>"There is no lien."</strong> Solar lenders commonly file UCC fixture filings in your property records.</li>
<li><strong>"We are with the utility" or "a government program."</strong> Impersonating a utility or agency is illegal under the FTC Impersonation Rule.</li>
<li><strong>Hidden dealer fees.</strong> The CFPB found these can raise loan principal by 30% or more above the cash price.</li>
</ul>

<h2 id="document-it">Document what you were told</h2>
<ol class="steps">
<li><strong>Collect the paper.</strong> Contract, loan or lease agreement, disclosures, the cancellation notice if any, utility bills before and after, and every text or email from the company.</li>
<li><strong>Write a timeline.</strong> Who visited or called, when, what they promised and what you signed, while you still remember.</li>
<li><strong>Compare promise to paper.</strong> Highlight every place the contract differs from the pitch.</li>
<li><strong>Check the dates.</strong> If you signed recently, you may still be inside a <a href="solar-contract-cancellation-period.html">cancellation window</a>.</li>
</ol>

<h2 id="where-to-report">Where to report</h2>
<ul>
<li><strong>Federal Trade Commission:</strong> reportfraud.ftc.gov for deceptive sales practices.</li>
<li><strong>Consumer Financial Protection Bureau:</strong> consumerfinance.gov/complaint for problems with a loan, lender or servicer.</li>
<li><strong>Your state attorney general:</strong> the FTC recommends reporting solar problems to your state AG as well.</li>
<li><strong>Your state contractor or solar licensing agency:</strong> for example the Contractors State License Board in California or the Department of Licensing and Regulation for solar retailers in Texas.</li>
</ul>
<p>A complaint does not cancel a contract on its own, but it creates a record, and regulators use complaints to find patterns.</p>

<h2 id="vet-exit-company">How to vet a solar exit company</h2>
<p>Once a solar contract goes bad, a second wave of pitches can follow. Before you hire anyone to help you get out:</p>
<ul>
<li><strong>Walk away from guarantees.</strong> No one can promise your contract will be cancelled or that you will get your money back.</li>
<li><strong>Get every fee in writing.</strong> Ask what you pay, when you pay it and what is potentially refundable if they cannot help.</li>
<li><strong>Ask who does the legal work.</strong> If they say attorneys handle your case, ask for names and check them with your state bar.</li>
<li><strong>Keep paying until you have advice.</strong> Be wary of anyone who tells you to stop paying right away; see <a href="stop-paying-solar-loan.html">what can happen if you stop paying</a>.</li>
<li><strong>Never hand over account logins.</strong> No legitimate service needs your bank or utility password.</li>
</ul>
<p>We refer homeowners to one independent solar exit company that pays us per referral. Read <a href="about.html">how that works</a> and ask them the questions above too.</p>
""",
    "faqs": [
        ("Is free solar a scam?",
         "<p>The FTC says offers of free or no-cost panels are a sign of a scam. Someone pays for the system, usually you, through a lease, PPA or loan.</p>"),
        ("What counts as solar sales misrepresentation?",
         "<p>Examples include false savings promises, describing a loan as a lease, claiming a tax credit is a rebate or guaranteed, hiding fees or liens, and pretending to work for a utility or government program.</p>"),
        ("Can I cancel a solar contract for misrepresentation?",
         "<p>Possibly, depending on your state, your documents and what was said. It is not automatic. Speak with a consumer protection attorney or request a free review to understand your options.</p>"),
        ("Where do I report a solar company?",
         "<p>Report to the FTC at reportfraud.ftc.gov, to the CFPB for loan problems, to your state attorney general and to your state contractor licensing agency.</p>"),
    ],
    "sources": src("ftc_blog", "ftc_solar", "cfpb_solar", "25d", "irs_faq", "reportfraud", "cfpb_complaint", "cslb_cons", "tx_tdlr", "nv_ag"),
}

# ---------------------------------------------------------------------------
# GUIDE 05
# ---------------------------------------------------------------------------
G5 = {
    "slug": "stop-paying-solar-loan",
    "kind": "guide",
    "crumb": "If you stop paying a solar loan",
    "published": UPDATED, "updated": UPDATED,
    "title": "What Happens If You Stop Paying Your Solar Loan?",
    "desc": "What can happen if you stop paying a solar loan, lease or PPA: late fees, collections, credit reporting, liens, equipment removal and safer options first.",
    "eyebrow": "Guide 05 / Before you skip a payment",
    "eyebrow_short": "Guide 05",
    "card_title": "If you stop paying a solar loan",
    "card_desc": "Liens, credit, collections and equipment removal, plus safer moves to make first.",
    "h1": "Solar loan payments: what happens if you stop paying",
    "dek": ("When the savings never came, skipping the payment can feel like the only lever left. It can also make your "
            "situation worse. Here is what can happen, so you can make the call with eyes open."),
    "img_alt": "Illustration of a solar home, a payment calendar and a document with a red X linked by arrows",
    "img_caption": "Missed payments can follow you to your credit report and your property records.",
    "answer": ("Stopping payments does not cancel a solar contract. Expect late fees, then default, collections and negative "
               "credit reporting that can last seven years. Depending on your agreement, the lender or owner may also "
               "enforce a lien or fixture filing, and a loan secured by your home can put the home at risk."),
    "related": ["how-to-get-out-of-a-solar-contract", "solar-lease-vs-loan-vs-ppa", "solar-scams-and-misrepresentation"],
    "body": """
<h2 id="what-happens">What typically happens, in order</h2>
<ol class="steps">
<li><strong>Late fees and calls.</strong> Most agreements charge a fee once a payment is late and start collection contact.</li>
<li><strong>Credit reporting.</strong> Lenders and lessors can report late payments to the credit bureaus.</li>
<li><strong>Default.</strong> After the number of missed payments your contract specifies, the full balance may become due.</li>
<li><strong>Collections or a lawsuit.</strong> The account may go to a collection agency, or the company may sue for what is owed.</li>
<li><strong>Action against the equipment or property.</strong> Depending on the paperwork, the company may try to enforce a lien or fixture filing.</li>
</ol>

<h2 id="credit">How long it stays on your credit</h2>
<p>Under the Fair Credit Reporting Act, collection accounts and charged-off accounts generally cannot be reported once they are more than seven years old. The seven years start 180 days after the delinquency began. The CFPB notes that most negative information stays for about seven years.</p>

<h2 id="liens">Liens, fixture filings and your home</h2>
<p>Solar equipment attached to your roof is generally treated as a fixture. Solar lenders commonly record a UCC fixture filing in your county property records to protect their interest. A fixture filing can complicate a sale or refinance until it is released.</p>
<p>If you default, a secured party whose fixture interest has priority may remove the equipment, but it must pay for any physical damage to the property caused by removal. If your solar was financed with a home equity loan or line, the loan is secured by the house itself, which raises the stakes.</p>
<p>PACE financing works differently. It is repaid through your property taxes as an assessment on the home, and the FTC warns that not paying can lead to foreclosure. A CFPB rule finalized in December 2024 treats PACE financing as credit under federal lending law and adds ability-to-repay requirements.</p>

<h2 id="lease-ppa">Leases and PPAs</h2>
<p>If you lease or have a PPA, the company owns the panels. Missing payments is a breach of the agreement, and the contract usually spells out late fees, acceleration and the company's right to remove its equipment. Read those sections before you decide anything. Our <a href="solar-lease-vs-loan-vs-ppa.html">lease vs loan vs PPA guide</a> explains the differences.</p>

<h2 id="better-moves">Moves to make before you skip a payment</h2>
<ul>
<li><strong>Check for a cancellation or rescission right.</strong> If you signed recently or never got the required notice, see <a href="solar-contract-cancellation-period.html">cancellation periods by state</a>.</li>
<li><strong>Find out why the payment changed.</strong> A jump often means the loan re-amortized after a prepayment was not made.</li>
<li><strong>Ask about hardship options.</strong> Call the lender or servicer and ask, in writing, about deferment, modification or a payment plan.</li>
<li><strong>Document misrepresentation.</strong> If you were misled, follow the steps in our <a href="solar-scams-and-misrepresentation.html">red flags guide</a>.</li>
<li><strong>Get your options reviewed.</strong> Compare every route in <a href="how-to-get-out-of-a-solar-contract.html">how to get out of a solar contract</a>.</li>
</ul>
""",
    "faqs": [
        ("Can a solar company take my house if I stop paying?",
         "<p>For most solar loans and leases the company's claim is against the equipment and you personally, not the house itself. The risk is higher if your solar was paid with a home equity loan or through PACE property tax financing, where nonpayment can lead to foreclosure.</p>"),
        ("Can they remove the panels if I stop paying?",
         "<p>Possibly. A lease or PPA company owns the panels and contracts usually allow removal after default. A lender with a priority fixture interest may also remove the equipment but must pay for physical damage caused by removal.</p>"),
        ("How long does a defaulted solar loan stay on my credit report?",
         "<p>Generally up to seven years. Under federal law, the period starts 180 days after the delinquency began.</p>"),
        ("Will stopping payments help me get out of the contract?",
         "<p>No. Missing payments does not cancel a contract and can weaken your position. Explore cancellation, rescission, buyout or a review before you stop paying.</p>"),
    ],
    "sources": src("fcra", "cfpb_credit", "ucc102", "ucc334", "ucc502", "ucc604", "cfpb_solar", "ftc_solar", "pace", "cesa_pdf"),
}

# ---------------------------------------------------------------------------
# FAQ, REVIEW, HUB, ABOUT, PRIVACY, TERMS
# ---------------------------------------------------------------------------
FAQ = {
    "slug": "faq", "kind": "page", "crumb": "FAQ", "updated": UPDATED,
    "title": "Solar Contract Cancellation FAQ | Solar Exit Crew",
    "desc": "Answers to common questions about cancelling a solar contract, leases and PPAs, solar loans, tax credits, liens and getting a free solar contract review.",
    "eyebrow": "Quick answers",
    "h1": "Solar contract questions, answered",
    "dek": "Short, sourced answers to the questions homeowners ask us most. Each one links to a full guide.",
    "answer": ("Most solar contracts signed at home can be cancelled in writing within three business days, and some states "
               "allow more. After that, your options depend on whether you lease, finance or own, and whether the sale was "
               "misrepresented. Stopping payments does not cancel a contract."),
    "body": "",
    "faq_heading": "Frequently asked questions",
    "faqs": [
        ("How long do I have to cancel a solar contract?",
         "<p>At least three business days for most sales made at your home under the FTC Cooling-Off Rule. Texas gives five business days for residential solar and Rhode Island gives seven days. See <a href=\"solar-contract-cancellation-period.html\">all state windows</a>.</p>"),
        ("Can I get out of a solar contract after the cancellation period?",
         "<p>Sometimes, through a buyout, transfer, payoff, loan rescission or a misrepresentation claim. See <a href=\"how-to-get-out-of-a-solar-contract.html\">every option compared</a>.</p>"),
        ("What is the difference between a solar lease and a PPA?",
         "<p>Both mean a company owns the panels. With a lease you pay a fixed monthly fee; with a PPA you pay for the electricity produced. Read <a href=\"solar-lease-vs-loan-vs-ppa.html\">lease vs loan vs PPA</a>.</p>"),
        ("Is the federal solar tax credit still available in 2026?",
         "<p>Not for systems you own that were installed after December 31, 2025. The residential clean energy credit under 26 U.S.C. 25D ended for those expenditures.</p>"),
        ("Why did my solar loan payment go up?",
         "<p>Many solar loans assume you will prepay a large share, often tied to a tax credit, and re-amortize to a higher payment if you do not, often around month 19.</p>"),
        ("Is there a lien on my house because of solar?",
         "<p>Often there is a UCC fixture filing in your property records. It is not always a mortgage-style lien, but it can complicate a sale or refinance until released.</p>"),
        ("What happens if I stop paying for my solar panels?",
         "<p>Late fees, default, collections and credit reporting that can last seven years, and possibly removal of the equipment. Read <a href=\"stop-paying-solar-loan.html\">what happens if you stop paying</a>.</p>"),
        ("How do I spot a solar scam?",
         "<p>Free panels, guaranteed savings, tax credits described as checks, and salespeople claiming to be from your utility are all warning signs. See <a href=\"solar-scams-and-misrepresentation.html\">solar sales red flags</a>.</p>"),
        ("Who reviews my information if I request a free review?",
         "<p>Our partner, an independent solar exit company that pays us for referrals. The free eligibility check is on their website, so what you enter there goes directly to them. They are named in our <a href=\"terms.html\">Terms</a>, and <a href=\"about.html\">our about page</a> explains how we are paid.</p>"),
        ("Is the review really free?",
         "<p>Yes. There is no cost and no obligation. If you choose to hire the exit company afterward, ask about fees and any potentially refundable amounts in writing first.</p>"),
    ],
}

REVIEW = {
    "slug": "free-solar-review", "kind": "page", "crumb": "Free solar review", "updated": UPDATED,
    "quiz": True,
    "title": "Free Solar Contract Review | Solar Exit Crew",
    "desc": "Answer four quick questions to request a free, no-obligation review of your solar lease, loan or PPA by an independent solar exit company.",
    "eyebrow": "Free review",
    "h1": "Request a free solar contract review",
    "dek": "Four quick questions, then a specialist from an independent solar exit company reviews your situation for free.",
    "answer": ("This free review is for homeowners who want to understand their options for getting out of a solar lease, "
               "loan or PPA. Answer four questions and leave your contact details, and our partner reviews your situation "
               "and explains which options may fit. There is no cost or obligation."),
    "body": """
<h2 id="what-happens-next">What happens next</h2>
<ol class="steps">
<li><strong>We pass your answers to our partner.</strong> The Stonegate Firm, LLC, an independent solar exit company, receives your answers and contact details.</li>
<li><strong>A specialist contacts you.</strong> By phone, text or email, to confirm your details and ask about your contract.</li>
<li><strong>You get your options.</strong> They explain what may fit and what their services cost. You decide whether to go ahead.</li>
</ol>
<h2 id="have-ready">Have these ready</h2>
<ul>
<li>Your solar contract and any loan, lease or PPA agreement</li>
<li>A recent utility bill and solar statement</li>
<li>Any texts, emails or notes about what the salesperson promised</li>
</ul>
<p>Still researching? Start with <a href="how-to-get-out-of-a-solar-contract.html">every way out of a solar contract</a> or check the <a href="solar-contract-cancellation-period.html">cancellation window in your state</a>.</p>
""",
}

HUB = {
    "slug": "articles", "kind": "hub", "crumb": "Articles", "updated": UPDATED,
    "title": "Solar Contract Guides and Articles | Solar Exit Crew",
    "desc": "Every Solar Exit Crew guide in one place: cancelling a new solar contract, lease vs loan vs PPA, sales red flags, solar loan payments and more.",
    "eyebrow": "All guides",
    "h1": "All solar contract guides",
    "dek": "Every guide we publish, in one plain list. New guides are added regularly.",
    "answer": ("Start with the guide that matches your situation: cancel a contract you just signed, compare exit options for an "
               "older contract, understand what you signed, or learn what happens if you stop paying. Every guide cites "
               "primary sources like federal regulations and state statutes."),
    "body": "",
}

ABOUT = {
    "slug": "about", "kind": "page", "crumb": "About", "updated": UPDATED,
    "title": "About Solar Exit Crew and How We Are Paid",
    "desc": "Who we are, how we research our guides, and exactly how Solar Exit Crew is paid when you request a free solar contract review from our partner.",
    "eyebrow": "About the crew",
    "h1": "About Solar Exit Crew and how we are paid",
    "dek": "A small crew that writes plain-language guides for homeowners who want out of a solar contract.",
    "answer": ("Solar Exit Crew is a consumer information and referral service, not a law firm. We publish free guides based on "
               "primary sources. If you request a free review, we send your information to one partner, The Stonegate Firm, "
               "LLC, which pays us a fee for each referral."),
    "body": """
<h2 id="what-we-do">What we do</h2>
<p>We write guides that explain the rules around cancelling and exiting residential solar contracts in plain language, and we update them when the rules change. Every legal fact links to its source, such as the Code of Federal Regulations, the IRS or a state statute.</p>
<h2 id="how-we-are-paid">How we are paid</h2>
<p>The guides are free. We earn money only when a homeowner chooses to request a free review. We share that homeowner's answers and contact details with our partner, The Stonegate Firm, LLC, an independent solar exit company, and they pay us a fee per referral. They do not pay us based on whether you hire them.</p>
<p>We do not provide or control their services, fees or results. Ask them directly about costs, timelines and refund terms before signing anything.</p>
<h2 id="standards">Our standards</h2>
<ul>
<li>We do not name or rank solar companies, installers or lenders.</li>
<li>We do not publish testimonials, success rates or guarantees.</li>
<li>We cite primary sources and show the date each guide was updated.</li>
<li>We are not lawyers, and nothing here is legal advice.</li>
</ul>
<h2 id="contact">Contact</h2>
<p>Email <a href="mailto:info@solarexitcrew.com">info@solarexitcrew.com</a>. This site is form-only and has no phone line. To request a review, use the <a href="free-solar-review.html">free review form</a>.</p>
""",
}

PRIVACY = {
    "slug": "privacy", "kind": "page", "crumb": "Privacy policy", "updated": UPDATED,
    "title": "Privacy Policy | Solar Exit Crew",
    "desc": "What Solar Exit Crew collects, what our partner receives when you request a review, how to opt out, and your privacy rights, like Do Not Sell or Share.",
    "eyebrow": "Legal",
    "h1": "Privacy policy",
    "dek": "Effective October 12, 2026.",
    "answer": ("We collect the answers and contact details you enter in our review form and basic site analytics. If you request "
               "a review, we share your form information with one partner, The Stonegate Firm, LLC, which pays us per referral. "
               "You can opt out, ask for access or deletion, and opt out of sharing at any time."),
    "body": """
<h2 id="who-we-are">Who we are</h2>
<p>Solar Exit Crew ("we", "us") operates www.solarexitcrew.com, a consumer information and referral service. Contact: <a href="mailto:info@solarexitcrew.com">info@solarexitcrew.com</a>.</p>
<h2 id="what-we-collect">What we collect</h2>
<p>When you use the review form, we collect:</p>
<ul>
<li>Your answer to whether you were lied to or misled during the solar sales process</li>
<li>Whether you lease or own your solar panels</li>
<li>What started the solar sales process (door-to-door, online ad, cold call or other)</li>
<li>Whether your solar system has become a financial or emotional burden</li>
<li>Your first name, last name, email address and phone number</li>
<li>Your consent, the exact consent wording you agreed to, the page you submitted from, the date and time, and a case number</li>
</ul>
<p>We also collect basic technical and usage data, such as pages visited and referring site, through privacy-focused web analytics. We do not use advertising cookies on this site.</p>
<h2 id="how-we-use">How we use it</h2>
<ul>
<li>To send your request to our partner so they can contact you about a free review</li>
<li>To keep a record of your consent and request</li>
<li>To screen out duplicate, test or fraudulent submissions</li>
<li>To understand how the site is used and improve our guides</li>
</ul>
<h2 id="what-partner-receives">What our partner receives</h2>
<p>When you submit the form, we share your four answers, your name, email, phone number, case number, the consent wording you agreed to, and the date and time of your request with The Stonegate Firm, LLC, an independent solar exit company. They pay us a fee for each referral. Their use of your information is governed by their own privacy policy. We do not share your information with anyone else except service providers that host our site and store our records, or when required by law.</p>
<h2 id="opt-out">Opting out of calls, texts and email</h2>
<p>Reply STOP to any text message to stop texts. To stop calls or emails from us or our partner, email <a href="mailto:info@solarexitcrew.com">info@solarexitcrew.com</a> with the subject "Opt out" and the phone number and email you used. We will pass your request to our partner.</p>
<h2 id="do-not-sell">Do Not Sell or Share My Personal Information</h2>
<p>Because our partner pays us for referrals, sharing your form information with them may be considered a "sale" under some state privacy laws. You can opt out at any time by emailing <a href="mailto:info@solarexitcrew.com">info@solarexitcrew.com</a> with the subject "Do Not Sell or Share". After you opt out, we will not share any information you submit in the future, and we will not share any information we hold about you that has not already been sent.</p>
<p>We honor Global Privacy Control (GPC) signals. If your browser sends a GPC signal, we treat it as a request to opt out of sale and sharing for that browser. Submitting the review form is your direct request that we send your information to our partner so they can contact you, so we still send that request, record that a GPC signal was present, and do not share it with anyone else.</p>
<h2 id="your-rights">Your rights</h2>
<p>Depending on your state, including California, Colorado, Connecticut, Virginia, Texas, Oregon and others with consumer privacy laws, you may have the right to know what we collect, access it, correct it, delete it, and opt out of its sale or sharing, and to appeal our decision. Email <a href="mailto:info@solarexitcrew.com">info@solarexitcrew.com</a> to make a request. We will verify your request using the email or phone number you submitted and respond within the time your state's law requires. We will not discriminate against you for using your rights. You may use an authorized agent where state law allows.</p>
<h2 id="retention">How long we keep it</h2>
<p>We keep lead records, including consent records, for up to five years to show that we had permission to share them and to respond to questions or disputes, and then delete them. Analytics data is kept in aggregate.</p>
<h2 id="security">Security</h2>
<p>We use reputable hosting and storage providers and limit who can access your information. No system is perfectly secure.</p>
<h2 id="age">Adults only</h2>
<p>This site and form are for people 18 and older. We do not knowingly collect information from anyone under 18.</p>
<h2 id="changes">Changes</h2>
<p>We will update the effective date above when this policy changes.</p>
""",
}

TERMS = {
    "slug": "terms", "kind": "page", "crumb": "Terms of use", "updated": UPDATED,
    "title": "Terms of Use | Solar Exit Crew",
    "desc": "Terms of use for Solar Exit Crew: information only, not legal advice, referral to an independent solar exit company, and our limitation of liability.",
    "eyebrow": "Legal",
    "h1": "Terms of use",
    "dek": "Effective October 12, 2026.",
    "answer": ("This site provides general information about solar contracts and lets you request a free review from an "
               "independent company. It is not legal advice, we are not a law firm, and we do not provide or control the "
               "partner's services. Use the site at your own discretion."),
    "body": """
<h2 id="information-only">Information only</h2>
<p>The content on www.solarexitcrew.com is general information about solar contracts and consumer protection laws. It is not legal, financial or tax advice, and it may not reflect the latest changes in the law. Using this site does not create an attorney-client relationship. For advice about your situation, consult a licensed attorney in your state.</p>
<h2 id="referral">Referral to an independent company</h2>
<p>If you request a free review, we send your information to The Stonegate Firm, LLC, an independent solar exit company that pays us for referrals. We do not provide, supervise or control their services, fees, timelines or results, and we are not a party to any agreement you make with them. Review their terms, fees and refund policy before signing anything.</p>
<h2 id="no-guarantee">No guarantees</h2>
<p>We do not guarantee that any contract can be cancelled, that any payment will be reduced, or that any money will be refunded. Outcomes depend on your contract, your state and your situation.</p>
<h2 id="your-info">Your information</h2>
<p>You agree to provide accurate information and to submit only your own information. Our <a href="privacy.html">privacy policy</a> explains how we handle it.</p>
<h2 id="liability">Limitation of liability</h2>
<p>The site is provided "as is" without warranties of any kind. To the fullest extent allowed by law, Solar Exit Crew is not liable for any indirect, incidental, special or consequential damages arising from your use of the site or from services provided by any third party, and our total liability for any claim will not exceed one hundred US dollars.</p>
<h2 id="links">Links</h2>
<p>We link to government and other outside sites for reference. We are not responsible for their content.</p>
<h2 id="changes">Changes</h2>
<p>We may update these terms and will change the effective date when we do. Questions: <a href="mailto:info@solarexitcrew.com">info@solarexitcrew.com</a>.</p>
""",
}

NOT_FOUND = {
    "slug": "404", "kind": "page", "crumb": "Page not found", "updated": UPDATED, "noindex": True,
    "title": "Page Not Found | Solar Exit Crew",
    "desc": "This page could not be found. Browse our solar contract guides or request a free, no-obligation review of your solar lease, loan or PPA.",
    "eyebrow": "404",
    "h1": "This page wandered off",
    "dek": "The link may be old or mistyped.",
    "answer": "The page you are looking for does not exist. Try the <a href=\"articles.html\">list of all guides</a> or go back to the <a href=\"/\">home page</a>.",
    "body": "",
}

PAGES = [HOME, G1, G2, G3, G4, G5, FAQ, REVIEW, HUB, ABOUT, PRIVACY, TERMS, NOT_FOUND]

LLMS_SUMMARY = ("Solar Exit Crew is a US consumer information and referral site that explains how homeowners can get out "
                "of residential solar contracts (leases, loans and power purchase agreements). It is not a law firm. "
                "Free reviews are referred to The Stonegate Firm, LLC, an independent solar exit company that pays per referral.")

LLMS_FACTS = [
    "FTC Cooling-Off Rule (16 CFR Part 429): sales of $25 or more made at the buyer's home can be cancelled until midnight of the third business day; Saturdays count, Sundays and federal holidays do not.",
    "Texas residential solar: 5 business days to cancel (Occupations Code 1806.156). Rhode Island residential solar: 7 days (R.I. Gen. Laws 5-93-11). Nevada solar purchases, leases and PPAs: 3 business days (SB 293, 2023).",
    "California home improvement contracts including solar: 3 business days, or 5 for buyers 65 and older. Maryland door-to-door sales: 5 business days, or 7 for buyers 65 and older.",
    "Loans secured by a principal dwelling generally carry a 3 business day right of rescission under Regulation Z (12 CFR 1026.23), extended up to 3 years if notices or disclosures were not delivered.",
    "The federal residential clean energy credit (26 U.S.C. 25D) does not apply to expenditures made after December 31, 2025; an expenditure is made when installation is completed.",
    "With a solar lease or PPA, the company that owns the system claims tax credits; the homeowner does not.",
    "Solar lenders commonly record UCC fixture filings that can complicate a home sale or refinance (CFPB, 2024).",
    "Negative credit items such as collections generally cannot be reported after 7 years (15 U.S.C. 1681c).",
    "Solar Exit Crew does not name solar companies, publish testimonials or guarantee results.",
]
