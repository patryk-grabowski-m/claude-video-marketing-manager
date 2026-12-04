---
name: setup
description: First-time setup of the video marketing manager for a product – creates the marketing workspace, reads the website and designs, sets brand, CTAs, strategy, captures product screens, connects Buffer, checks keys (Gemini, Cloudinary, GA4) and offers a daily schedule. Use when someone says "set up video marketing", "/setup", "configure the marketing manager", "try the demo".
---

# Setup

`PLUGIN` = the folder two levels above this skill's base directory (it contains `tools/`, `engine/`,
`workspace-template/`). Run scripts as `python "<PLUGIN>/tools/<script>.py"` from the user's project folder.
Work in the user's language when talking to them; files stay in English unless the user prefers otherwise.

Rules for the whole setup:
- Keys and passwords only go into `.env`. Never ask the user to paste a key into the chat and never print one.
- Ask before installing packages, downloading files or creating accounts. The user creates accounts themselves.
- Never publish anything. Setup ends with drafts at most.

## 1. Tools
Check `python --version` (3.10+). Ask once, then install:
`python -m pip install -r "<PLUGIN>/requirements.txt"` and `python -m playwright install chromium`.

## 2. Workspace and .env
- If `marketing/config.json` exists, this is an update: read it and only fill what is missing.
- Otherwise copy `<PLUGIN>/workspace-template/` to `./marketing/` (all files, including `.gitignore` and `creatives/_template/`).
- If `.env` does not exist, copy `<PLUGIN>/.env.example` to `./.env`. Make sure the project's `.gitignore` contains `.env`.
- Ask the user to fill `SITE_URL` and `DESIGNS_URL` in `.env` (and the keys they already have) and say "done".

## 3. Learn the product
Read `SITE_URL` (home page, product / pricing / sign-up pages) and `DESIGNS_URL` (web app, Figma prototype,
Claude artifact or any page with product screens). From them draft:
- `config.json` -> `brand`: name, tagline (only if the site has one), colors (background, ink/text, accent, card
  background), font (the site's Google Font if it uses one, else Inter), `url` (short address for the end card).
- `config.json` -> `cta`: 2–4 calls to action that exist on the site (demo, sign-up, pricing…), each with text and URL.
  Prefer short URLs on the end card; if the user wants one (e.g. `example.com/demo`), they must create the redirect
  and it must keep `?utm_…` parameters.
- `config.json` -> `language` (language of ads, voice-over, subtitles; default English), `goals.events`
  (GA4 event names that count as leads), `utm.utm_campaign`.
- `strategy.md`: goal, 3–6 audience segments with their pain, 5–10 angles mapped to product screens. Only features
  that are visible on the site or in the designs.
Show the draft as a short summary and ask the user to correct it (AskUserQuestion for the few real choices:
language, main CTA, goal events). Write the files after their answer.

**Logo:** ask the user to put the logo (SVG or PNG, transparent background) into `marketing/brand/` and set
`brand.logo`. Without a logo the end card shows the brand name as text.

## 4. Product screens
Run the `capture` skill: 6–15 captures (main screens + their parts + small cards such as notifications) with
names the strategy's angles can refer to.

## 5. Publishing (Buffer)
- Buffer free plan: the user creates the account and connects a Facebook Page, an Instagram business/creator account
  linked to that page and a LinkedIn company page. In Claude: Settings -> Connectors -> Buffer.
- When the Buffer tools are available: get the organization and channels and fill `publishing.buffer` in config.json.
- Video for Buffer needs a public direct URL: Cloudinary free plan, key `CLOUDINARY_URL` in `.env`.
  Check with `python "<PLUGIN>/tools/upload.py" --check`.

## 6. Voice-over
- AI voice: `GEMINI_API_KEY` in `.env` (free at https://aistudio.google.com/apikey). Test: write one sentence to
  `marketing/.cache/test.txt`, run `python "<PLUGIN>/tools/tts.py" marketing/.cache/test.txt --takes 2 --voice <name>`
  for 2–3 voices (e.g. Charon, Kore, Puck, Fenrir) and let the user pick; save it in `voiceover.voice`.
- Own recordings: set `voiceover.mode` to `manual`; the agent then asks for a WAV per creative.

## 7. Tracking and reports
- Lead events: walk the user through `<PLUGIN>/docs/tracking.md` (GTM, no code changes) so `goals.events` reach GA4.
- Reports: GA4 service account + `GA4_PROPERTY_ID` and `GA4_CREDENTIALS` in `.env` (`<PLUGIN>/docs/accounts.md`).
  Check with `python "<PLUGIN>/tools/ga4_report.py" --days 7`.

## 8. Music
Ask the user to add licensed tracks to `marketing/music/` and list them in `licenses.csv` (see `music/README.md`).
For each track run `python "<PLUGIN>/tools/beats.py" marketing/music/<file>` and note BPM in the CSV.

## 9. Daily loop
Offer to schedule the `daily` skill once a day (a scheduled task in the Claude app, or `/schedule`). Default:
creatives become Buffer **drafts** that the user approves. Scheduling posts directly only if the user says so.

## Demo mode ("try the demo")
Use the fictional product in `<PLUGIN>/examples/demo-product/index.html` (open it as a file:// URL): brand
"Acme Booking", captures `Dashboard` (selector `#dashboard`, width 1960, parts Stats=`#stats`, Today=`#today`,
Booking=`#booking`) and `Note1..3` (`#note1..3`). Then follow `<PLUGIN>/examples/demo-product/README.md` to make
the first video. Nothing is published in demo mode.

Finish with a checklist of what is configured and what is still missing.
