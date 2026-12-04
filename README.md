# Claude Video Marketing Manager

A community plugin for [Claude Code](https://claude.com/claude-code). Not made or endorsed by Anthropic.

A Claude Code plugin that runs a daily organic video marketing loop for your product on Facebook, Instagram and
LinkedIn:

**results → next experiment → voice-over → video in 9:16 and 4:5 → Buffer drafts for your approval → report.**

It makes short product videos from **real screenshots of your product**, tests one variable at a time (hook, angle,
CTA, audience segment), reads the results from Buffer and Google Analytics 4 and tells you which videos are worth
boosting. Everything runs on free plans.

![Frames from the demo video](docs/demo-frames.jpg)

## What you need
- [Claude Code](https://claude.com/claude-code) (CLI or desktop app)
- Python 3.10+
- Free accounts: [Google AI Studio](https://aistudio.google.com/apikey) (voice-over), [Buffer](https://buffer.com)
  (posting), [Cloudinary](https://cloudinary.com) (video hosting for Buffer), optionally Google Analytics 4 + Google
  Tag Manager (lead tracking)
- Your website URL and a link to your product screens (web app, Figma prototype or a Claude artifact)

## Install
In Claude Code:
```
/plugin marketplace add patryk-grabowski-m/claude-video-marketing-manager
/plugin install video-marketing-manager@video-marketing-manager
```
Then, in your project folder:
```
pip install -r <plugin folder>/requirements.txt
python -m playwright install chromium
```
(the `setup` skill offers to do this for you).

## Set up
1. Copy [`.env.example`](.env.example) to `.env` in your project folder and fill in `SITE_URL`, `DESIGNS_URL` and
   the keys you have. Keys stay in `.env`; never commit it.
2. Ask Claude: **"set up video marketing"**. The `setup` skill:
   - creates the `marketing/` workspace (config, strategy, experiment log, captures, music, creatives, reports),
   - reads your website and designs and drafts the brand, CTAs, audience segments and angles for you to confirm,
   - captures your product screens,
   - connects Buffer channels and checks the keys,
   - walks you through lead tracking in Google Tag Manager ([docs/tracking.md](docs/tracking.md)),
   - offers to schedule the daily loop.
3. Add licensed music to `marketing/music/` (see the README there). Without music a quiet generated pad is used.

Want to see it work first? Ask **"try the demo"**: it uses a fictional booking app ([examples/demo-product](examples/demo-product)).

## Daily use
| say | skill | what happens |
|---|---|---|
| "run the daily loop" | `daily` | report → new creative → voice-over → render → Buffer drafts → summary |
| "plan the next video" | `creative` | picks the next experiment from results, writes brief, script, captions with UTM links |
| "render the creative" | `produce` | AI voice-over (or your recording), video spec, check frames, MP4s, subtitles |
| "put it on social" | `publish` | uploads to Cloudinary, creates Buffer drafts (schedules only when you say so) |
| "how are the videos doing" | `report` | Buffer + GA4 numbers, weekly conclusions, what to boost |
| "capture the screens" | `capture` | screenshots of your product for the videos |

Nothing is ever published without your explicit OK in the chat. Boosting with money is always manual.

## How the videos are made
- `engine/template.js` turns a creative's `spec.js` into an animation: a hook with product cards, product screens
  with camera moves, accent highlights and clicks, card stacks, a summary grid and an end card (logo, CTA, URL).
  Calm, continuous transitions, no sound effects, cuts on the music's beat.
- One spec renders 4:5 (feed, LinkedIn) and 9:16 (Reels); the content sits higher in 9:16 to stay clear of the app UI.
- `tools/render.py` renders frame by frame in headless Chromium, mixes voice-over and music (loudness matched,
  ducked, de-essed), bakes the best frame in as the thumbnail and writes SRT subtitles.
- `tools/tts.py` makes the voice-over with Gemini TTS and transcribes every take: takes where the AI voice changed
  the script are rejected.

## Workspace layout (in your project)
```
.env                      keys and URLs (git-ignored)
marketing/
  config.json             brand, language, CTAs, UTM, channels, voice, goal events
  strategy.md             goal, segments, angles, hook types, style and testing rules
  experiments.csv         one row per creative with results
  brand/  ui/  music/     logo, product captures (ui/boxes.js), licensed tracks
  creatives/<id>/         brief, voice-over, spec.js, videos, captions, links
  reports/                weekly and monthly reports
```

## Privacy and safety
- Keys are read from `.env` only. Browser sessions for captures behind a login stay in `marketing/.cache/` (git-ignored).
- Product screens in videos must show fictional data; use a demo account or your designs.
- The agent never invents statistics: numbers only appear after you approve them in `config.json -> approved_facts`.

## License
MIT. Music, fonts and your product screens keep their own licenses.
