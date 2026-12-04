---
name: capture
description: Captures real product screens and UI elements (from the web app, website, Figma prototype or Claude artifact) as images for the video template, and keeps the ui/boxes.js index. Use when someone says "capture the screens", "add a screen to the videos", "/capture", or when a creative needs a screen that is not captured yet.
---

# Capture product UI

`PLUGIN` = two levels above this skill's base directory. Captures go to `marketing/ui/` (PNG at 2x) and
`marketing/ui/boxes.js` (name -> file, size in CSS px, and for parts: position inside the main capture).

## What to capture
- **Main screens** (one per angle in `strategy.md`): dashboard, calendar, booking widget, client portal…
  1440 px wide is a good default.
- **Parts** of each screen with `--part Name=<CSS selector>`: KPI tiles, lists, widgets. The template can build the
  screen from parts, put an accent frame on a part (`marks: [{rect: 'Screen_Part'}]`) or show a part as a card.
- **Small cards** for hooks: notifications, toasts, chat bubbles, booking confirmations.
- Data on screen must be fictional. If the app shows real customers, use a demo account or the designs.

## Commands
```
python "<PLUGIN>/tools/capture.py" <url> --name Dashboard --width 1440 --height 1000 --part Stats=".kpis" --part Tasks="#tasks"
python "<PLUGIN>/tools/capture.py" <url> --name Toast --selector ".toast" --css ".cookie-banner{display:none}"
python "<PLUGIN>/tools/capture.py" --list
```
- Names: letters, digits, `_`, `-`; parts become `<Screen>_<Part>`.
- Find selectors by reading the page (built-in browser `read_page` / `find`, or the page source). Prefer stable ids
  and data attributes over long class chains.
- **Pages behind a login** (Figma, Claude artifacts, your app): `python "<PLUGIN>/tools/capture.py" --login <url>`
  opens a visible browser; the user signs in and closes it. The session is stored in `marketing/.cache/browser`
  (git-ignored) and reused by later captures. Never type the user's password yourself.
- **Figma alternative:** the user exports frames as PNG at 2x into `marketing/ui/` and you run
  `python "<PLUGIN>/tools/capture.py" --register --scale 2`.

## Check
Look at every new PNG (Read the image). Re-capture if it is cut off, shows a cookie banner, a loading state,
real personal data or scrollbars. Update the angle table in `strategy.md` with the capture names.
