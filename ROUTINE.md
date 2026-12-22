# Solar Exit Crew: article routine

Site: https://www.solarexitcrew.com (SEO/AEO lead site for homeowners who want out of a residential solar contract; visitors take a 3-question check, then click through to The Stonegate Firm, LLC's own solar quiz via our RedTrack affiliate link, tracked with sub1=seo-<page slug>, sub2=<answer code>, sub3=<traffic source>).
Repo: maxautomaite2/solarexitcrew (private). Netlify publishes `site/` from `main` automatically within about a minute.
Slack review channel: #seo-updates, channel ID `C0C9BULBA2W` (shared with Timeshare Exit Path; every post starts with *Solar Exit Crew*).
Sister site: Timeshare Exit Path (maxautomaite2/timeshareexitpath) runs the same routine for timeshares. Never write about timeshares here.

## Repo layout
- `src/articles/<slug>.json`: one file per routine article. The build turns it into the page, schema, sitemap, llms.txt and blog card.
- `src/core.py`, `src/content.py`, `src/build.py`: core pages and the generator. Do not edit them during a routine run.
- `src/check.py`: rule checker. Must print `OK` before anything is pushed.
- `src/IMAGE_STYLE.md`: header image style. `src/make_image.py` generates the header image in that style with OpenAI (GPT image), falling back to Grok.
- `site/`: built output. Always rebuild with `python3 src/build.py` after any change, and commit `site/` with the change.
- `docs/aeo-prompts.md`: the questions we track in AI assistants.

## Session setup (every run)
1. Attach the repo with push access: `add_repo` owner `maxautomaite2`, repo `solarexitcrew`, access `push`. Clone it as the tool says, then `cd` into it.
2. `git config user.name "maxautomaite2"` and `git config user.email "automaite.io@gmail.com"`.
3. `git fetch origin '+refs/heads/*:refs/remotes/origin/*'` so draft branches are visible.

Cadence (New York time): two articles a week. Draft Tuesday and Friday at 1:00am, publish check Monday and Thursday at 12:29pm.

## RUN A: draft (Tuesday and Friday)
1. **Open drafts.** List `origin/draft-*` branches. Ignore any branch whose `src/articles/<slug>.json` already exists on `main`: it is already published and only left over because the delete failed. If 2 or more real drafts are waiting, do not write a new one: post the "drafts waiting" message and stop.
2. **Pick the keyword (Ahrefs, US).**
   - **FIXED QUEUE (set by Max on 2026-12-22, overrides the priority order, the AEO pick and the overlap rules below).** Take the first item in this list that is not yet covered (no `src/articles/*.json` on `main` and no `origin/draft-*` branch with that slug). Only fall back to the normal rules once all five are covered. Still run `serp-overview` on the main keyword and still verify every fact.
     1. `solar-tax-credit-2026`: "Solar tax credit in 2026: what changed, and what if you were promised one." Main keyword "solar tax credit 2026" (3,100/mo, KD 30). Cover what happened to the federal residential clean energy credit (verify on IRS.gov and Congress.gov, never from memory), who can still claim it for earlier installs, and what to do if a salesperson promised a credit you cannot get (link to the scams guide). Never write "30% tax credit" as a promise.
     2. `how-to-get-out-of-a-solar-lease`: "How to get out of a solar lease." Keywords "how to get out of a solar lease" (200), "solar lease buyout" (150), "can I cancel my solar contract" (90), "cancel solar lease" (70), all KD 0 to 1. Ahrefs shows separate demand, so this is its own page despite the lease overlap rule. Cover buyout, transfer to a new owner, the cancellation window, misrepresentation, and early termination terms.
     3. `solar-lawyer-options`: "Do you need a solar lawyer? Your options compared." Keywords "lawyer for solar panels" (200), "solar lawyer" (150), "solar panel fraud attorney" (150), "solar panel fraud" (100), KD 0 to 1. Compare: doing it yourself, state attorney general and consumer agency complaints, a consumer attorney, and an exit company. The site is not a law firm: never give legal advice or imply we are lawyers.
     4. `solar-company-out-of-business`: "What happens if your solar company goes out of business." Keywords "solar company went out of business" (150), "what happens if your solar company goes out of business" (80), "can a solar company put a lien on your house" (40). Cover who now holds the loan or lease, warranties, monitoring and repairs, UCC fixture filings and liens. Never name any company.
     5. `cancel-solar-contract-texas`: "How do I cancel a solar contract in Texas?" Follow the state page rules below. After it, do California, then Florida.
   - **Refresh note for Max (do not write a new page):** "solar lease vs buy" (700/mo, KD 4) belongs on `solar-lease-vs-loan-vs-ppa`. Mention it once in the flags of the first draft after this queue starts.
   - Covered already: every `keyword` in `src/articles/*.json`, plus the core pages: how to get out of a solar contract, solar contract cancellation period (cooling-off periods by state, sample letter), solar lease vs loan vs PPA, solar sales misrepresentation and scams, what happens if you stop paying a solar loan, FAQ. Never target the same intent twice.
   - Find candidates with `keywords-explorer-matching-terms` / `related-terms` on seeds like: solar contract, cancel solar contract, solar lease, solar panel loan, solar ppa, solar panels lien, solar scam, solar tax credit, sell house with solar panels, solar company out of business, solar panels not working.
   - Prefer: KD 30 or under, highest volume and traffic potential, informational intent, a clear tie to wanting out of a solar contract or solving a solar contract problem. Skip branded keywords (any installer, lender or solar company name).
   - Priority order. Problem pages first, then state pages, then situations:
     1. **Problem pages:** why did my solar loan payment go up (re-amortization), solar tax credit misrepresented (what changed after 2025), selling a house with leased or financed solar panels, is there a lien on my house from solar (UCC fixture filings).
     2. **State pages,** one state per article, states with solar-specific laws first: Texas, California, Nevada, Arizona, then Florida, Colorado, Rhode Island, Maryland, New York, Massachusetts. H1 is the question ("How do I cancel a solar contract in Texas?"). Each page: the cancellation window, the statute quoted and linked from the official state site, how to deliver the notice in that state, a sample letter adapted to the statute, the state agency to contact, what to do if the window has passed, and links back to the cancellation-period guide. Slug `cancel-solar-contract-<state>` (40 characters or fewer). Tag the JSON with `"state": "TX"` etc. Before writing California, check on leginfo.legislature.ca.gov whether SB 784 or AB 2993 changed the 3 and 5 business day windows; if you cannot confirm, keep 3 and 5 and flag it.
     3. **Situations:** solar panels not working or never turned on, my solar company went out of business, signed with a door-to-door solar salesperson, solar contract signed by an elderly parent, PACE solar financing and property taxes, solar lease buyout (only if Ahrefs shows real demand).
     Alternate between problem pages and state pages (1, 2, 1, 2...) until list 1 is done, then state pages and situations.
   - **Overlaps to merge, never separate pages:** "can I cancel my solar contract" / "solar 3 day right to cancel" / "solar cooling off period" belong to the cancellation-period guide; "solar scams" / "solar sales fraud" / "report a solar company" belong to the red flags guide; "stop paying solar panels" / "solar loan default" / "repossess solar panels" belong to the stop-paying guide; lease buyout and PPA early termination belong to the lease vs loan vs PPA guide unless Ahrefs shows a clearly separate demand. If the best keyword is one of these, flag it as a refresh candidate instead of writing a new page.
   - Run `serp-overview` on the chosen keyword. From the top 10 and the "People also ask" questions, list the subtopics most pages cover, and make sure the article covers them in our own words.
   - **AEO picks (every other week).** On odd ISO weeks (`date +%V` is odd), pick from `docs/aeo-prompts.md` instead: take the uncovered prompt whose search form scores best (KD 30 or under, traffic potential 300 or more, informational intent). A prompt is covered when a live article's H1 or `keyword` answers that exact question. The H1 is the question itself in clean form, the `keyword` is its search form from Ahrefs, and the first sentence of the short answer answers it outright. Mention the prompt in the Slack message (`**AEO prompt:**` line). If none qualifies, fall back to the normal rules and say so in the flags.
3. **Verify every legal or tax fact from a primary source** (eCFR, Federal Register, FTC, CFPB, IRS, Congress.gov or law.cornell.edu for federal law, the state legislature's own statute site, the state attorney general or licensing agency). Never state a law, deadline, dollar threshold or tax rule from memory. Put the sources in `sources_html` as `<ol><li><a href="URL" rel="nofollow noopener" target="_blank">Title</a></li>...</ol>`. If a fact cannot be verified, leave it out.
4. **Write** `src/articles/<slug>.json` with these fields: `slug`, `status` (`live`), `date` (today), `keyword`, optional `state`, `crumb`, `title` (60 characters or fewer), `desc` (120 to 155 characters), `eyebrow` (e.g. "Guide · Problem" or "State guide · Texas"), `h1`, `lede`, `minutes`, `card` {`tag`, `title`, `blurb`}, `answer_html`, `toc` (list of [id, label], last one ["faq", "FAQ"]), `body_html`, `faq` (list of [question, answer]), `related` (3 items of [slug, label, title]), `sources_html`, `image`, and later `slack`.
   - 1,400 to 2,200 words. Short answer box (2 to 3 sentences, first sentence answers the question), then sections with H2s matching the `toc` ids, then the disclosure paragraph near the end, then `<h2 id="faq">FAQ</h2>\n{{FAQ}}`. 3 to 5 FAQs that answer real questions from the SERP.
   - Link to 3 to 6 existing pages with relative links (`page.html`). Fill `related` with 3 of them. Core page slugs: `how-to-get-out-of-a-solar-contract`, `solar-contract-cancellation-period`, `solar-lease-vs-loan-vs-ppa`, `solar-scams-and-misrepresentation`, `stop-paying-solar-loan`, `faq`.
   - The disclosure paragraph must be exactly: `<p>{{name}} is a free consumer guide, not a law firm. Our partner, an independent solar exit company, pays us for referrals.</p>` Never name the partner company in article text; the terms and privacy pages already name it.
5. **Header image:** run `python3 src/make_image.py <slug> "<scene>"` (OpenAI first, Grok as automatic fallback).
   - Scene: one or two sentences in the style of `src/IMAGE_STYLE.md`: who is there (seen from behind or far away), what they are doing, the house with rooftop panels or kitchen-table setting, and the feeling for this topic. Never ask for text, numbers, logos or real places.
   - Exit 0: put the printed JSON under `"image"` in the article file, replacing the alt placeholder with a short literal description of the picture (look at the saved webp with the Read tool to write it, and to check it has no text, letters or logos; if it does, run the script once more).
   - Exit 2 or 3: continue without an image and add "No header image: <the script's message>" to the Slack flags. Never block the draft on the image.
6. **Build and check:** `python3 src/build.py && python3 src/check.py <slug>`. Fix every FAIL. Read every WARN sentence and fix it if it breaks a rule.
7. **Push the draft:** `git checkout -b draft-<slug>`, commit (`Draft: <title>`), `git push -u origin draft-<slug>`. Never push a draft to `main`.
8. **Post to Slack** (`C0C9BULBA2W`), using the draft template below. Preview link: `https://draft-<slug>--solarexitcrew.netlify.app/<slug>`.
9. Add `"slack": {"channel": "C0C9BULBA2W", "ts": "<message ts>"}` to the JSON, commit and push to the draft branch.

## RUN B: publish check (Monday and Thursday)
For each `origin/draft-*` branch, skipping any whose `src/articles/<slug>.json` already exists on `main` (already published, leftover branch; try `git push origin --delete` once, and if it fails just leave it, no Slack note):
1. Read the JSON's `slack.ts` and read that Slack thread. Only replies in the thread count. The newest instruction wins:
   - `approve` (any capitalization, alone or with a short note): publish (below).
   - `reject` or `reject: reason`: delete the branch (`git push origin --delete draft-<slug>`), reply "Rejected, branch deleted."
   - Any other reply asking for changes: apply them to the draft JSON (still following every site rule), rebuild, check, push to the draft branch, and reply "Updated: <one line per change>. Reply approve to publish." Do not publish on the same run.
   - No reply: leave it. If the draft is older than 7 days, reply once in the thread as a reminder.
2. **Publish** an approved draft:
   - `git checkout main && git pull`
   - `git checkout origin/draft-<slug> -- src/articles/<slug>.json` plus the draft's image files if it has them: `git checkout origin/draft-<slug> -- src/assets/post-<slug>.webp src/assets/post-<slug>.jpg`.
   - Set `date` to today.
   - `python3 src/build.py && python3 src/check.py` (whole site). Must print OK.
   - Commit `Publish: <title>` and `git push origin main`. Then `git push origin --delete draft-<slug>`. If the branch delete fails, retry up to 3 times, 20 seconds apart; if it still fails, carry on silently.
   - Live check: wait 2 minutes, then fetch `https://www.solarexitcrew.com/<slug>` with WebFetch and confirm the title is there. A 404 usually means the deploy is still running: wait 60 seconds and retry, up to 8 tries in total.
   - Ping IndexNow by fetching `https://api.indexnow.org/indexnow?url=https://www.solarexitcrew.com/<slug>&key=c056ef90f21c180abe0dfb31465b3159` (the key is public by design; it is the file at the site root). Only after the live check passes. HTTP 200 or 202 means accepted. If it fails twice, say "IndexNow not confirmed" in the live message.
   - Reply in the thread and post in the channel using the "live" template.
   - If the live check fails after all retries: post the failure in the thread with what you saw, and do not retry the push.

## SITE RULES (hard rules)
- **Slug length.** 40 characters or fewer, so the preview hostname `draft-<slug>--solarexitcrew` stays under the 63-character DNS limit.
- Plain language for everyday homeowners. Short paragraphs.
- Never guarantee results, timelines, approvals or refunds. Use "may", "can" or "potentially". Always write "potentially" before any mention of a refund or getting money back.
- Say "most states", never "every state", for cancellation rights.
- No testimonials, success rates or invented statistics. No made-up dollar figures.
- Never advise readers to stop paying a solar loan, lease or PPA. Always warn about collections, credit damage and liens where payments come up.
- The federal residential solar credit (26 U.S.C. 25D) does not apply to systems installed after December 31, 2025. Never describe it as available for new installs.
- Never name solar companies, installers, lenders, finance companies or exit companies in article content. Use generic terms. Quiz options never list companies either.
- Do not accuse any company of fraud or scams.
- No em dashes or en dashes anywhere. Use commas, periods or colons.
- Never mention Automaite.
- The referral disclosure appears exactly once in the article body.
- Never touch `core.py`, `content.py`, `build.py`, the eligibility check card, the affiliate link, privacy or terms pages in a routine run. The article template already places the eligibility card (partner link with a per-page sub1) after the short answer on every article; never add a second one or any other link to the partner.

## STOP AND REPORT (post the warning template instead of publishing)
- The repo, Ahrefs or Slack can't be reached.
- `check.py` keeps failing after a fix attempt.
- The only good keyword would duplicate an existing page's intent.
- A legal fact the article depends on cannot be verified from a primary source.
- An approved draft conflicts with `main` in a way you can't resolve by re-copying the JSON.
Never guess. Never delete anything except a rejected or published draft branch. Never force-push.

## Slack templates (post to C0C9BULBA2W only, never DM anyone, never post lead data or credentials)

The Slack connector reads standard Markdown, not Slack's own format: bold is **double asterisks** (single asterisks or underscores come out in italics). Copy these templates exactly, keeping the double asterisks.

Draft:
```
:sunny: **Solar Exit Crew** new draft ready for review
**<title>**
Preview: <preview URL>
**Keyword:** <keyword>, <volume>/mo, KD <kd>, traffic potential <tp>
**AEO prompt:** <the prompt from docs/aeo-prompts.md this article answers, or "none">
**Also covers:** <secondary keywords with volume>
**Top 10 right now:** <one line on what ranks and the gap>
**What's in it:** <one line>
**Sources:** <number of primary sources cited>
**Image:** <"generated with GPT" or "generated with Grok (fallback)" or "none: reason">
**Flags:** <KD over 30, unverified facts, anything odd, or "none">
**To publish:** reply `approve` in this thread. To change something, reply with what to change. To kill it, reply `reject: reason`.
```

Live:
```
:white_check_mark: **Solar Exit Crew** new article live
**<live URL|title>**
Keyword: <keyword>, <volume>/mo, KD <kd>
Submitted to IndexNow. Google indexing is requested automatically at 2:40pm.
```

Drafts waiting / stopped:
```
:warning: **Solar Exit Crew** no new draft today
Reason: <one line>
Needed from the team: <what to do, or "nothing">
```
