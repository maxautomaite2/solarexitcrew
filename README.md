# Solar Exit Crew (www.solarexitcrew.com)

Static SEO/AEO site for homeowners who want out of a residential solar contract. Same setup as Timeshare Exit Path:
GitHub (this repo) -> Netlify auto-deploys `site/` from `main`. Visitors take a 3-question check, then continue to
the partner's own solar quiz through our RedTrack link (per-page `sub1`, answers in `sub2`, source in `sub3`).

- `src/build.py`: BRAND settings (offer link, Ahrefs key, IndexNow key, socials) and the generator. `python3 src/build.py`
- `src/core.py`: copy of the home page and the five core guides. `src/content.py`: page templates, eligibility card, legal pages.
- `src/articles/*.json`: routine articles. `src/check.py`: rule checker (must print OK).
- `src/make_image.py` + `src/IMAGE_STYLE.md`: header images (OpenAI first, Grok fallback).
- `netlify/functions/quiz-log.mjs`: logs quiz answers (no contact details) to Airtable. Needs the Netlify env var `AIRTABLE_TOKEN`.
- `ROUTINE.md`: the twice-weekly article routine (drafts to Slack #seo-updates, publish on "approve").
- `docs/brand/logo-source.png`: master logo.
