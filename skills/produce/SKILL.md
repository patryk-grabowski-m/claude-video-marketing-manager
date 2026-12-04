---
name: produce
description: Produces a planned creative – voice-over (Gemini TTS or the user's recording), spec.js for the video template, check frames, render of 9:16 and 4:5 with subtitles and poster, sound check. Use when someone says "render the creative", "make the voice-over", "/produce".
---

# Produce

`PLUGIN` = two levels above this skill's base directory. Creative folder: `marketing/creatives/<id>/`
(brief.md, voiceover.txt). Template reference: `<PLUGIN>/engine/template.js` (header comment) and
`marketing/creatives/_template/spec.example.js`.

## 1. Voice-over
- AI: `python "<PLUGIN>/tools/tts.py" marketing/creatives/<id>/voiceover.txt --takes 2`. Every take is transcribed;
  takes that changed the text are marked REJECT. Pick the cleaner, more natural take and rename it to `voiceover.wav`
  / `voiceover.json`.
- The user's recording: copy it to `voiceover.wav`, then
  `python "<PLUGIN>/tools/tts.py" --split marketing/creatives/<id>/voiceover.wav marketing/creatives/<id>/voiceover.txt`.
- When the user gives a recording or a script, use it whole and unchanged. If what they want is unclear, ask.
- `voiceover.json` has `start` and `dur` of every line. Use the take as one piece with its natural pauses.

## 2. spec.js
Copy `spec.example.js` and change only what follows from the brief:
- `music`: `file` (relative to the workspace), `bpm`, `drop` (from `beats.py`), or `null`.
- `vo`: `file` + `lines` from `voiceover.json` (`id`, `at` = place on the video timeline, `start`, `dur`, `text`).
  The voice starts within 0.3 s. About 1 s pause before the brand line.
- `scenes` (`hook`, `screen`, `cards`, `summary`, `final`) with `at` times. Cut scenes on beats (`g:`) when there is
  music, sync headlines and clicks to the voice (`vo:`). Headlines: 1–2 short lines, one key word in `<u>`.
  Every scene shows a real capture from `ui/boxes.json`.
- Beat sync (when the user wants animation on the beat): `beats.py` prints the real kick hits as `g` values and
  writes all kick/snare hits to `<track>.beats.json`. Put cuts, camera `steps`, `clicks`, `marks` and card entrances
  (`hits` for hook/cards/summary, `partHits` for screen parts) on those hits; `g:` may be fractional ("g:5.5")
  because hits are often syncopated. To move the music's drop under a key voice-over line, start the track on a
  bar (`music.offset`) and repeat or cut whole bars with `music.edit: [[from, to], [from, null]]` (seconds after
  the offset). Between hits keep everything still.
- `final`: `cta` and `url` from `config.json -> cta` (the short URL), `logo: 'vo:<brand line>'`.
- `end`: the CTA card stays at least 4 s.

## 3. Check frames, render, check
- Check frames: `python "<PLUGIN>/tools/render.py" marketing/creatives/<id>/spec.js --fmt 4x5 9x16 --stills 0.5 3 6 ...`
  (one or two per scene + the end card), then
  `python "<PLUGIN>/tools/contact.py" marketing/creatives/<id>/stills_4x5 marketing/.cache/sheet.png 6 300` and look at
  the sheet. Fix and repeat until: nothing leaves the frame, text is readable, headlines do not cover screens, cards
  stand still when nothing happens, the end card is complete.
- Render: the same command without `--stills`, with `--poster <time of the best frame>`. Output: `<id>_9x16.mp4`,
  `<id>_4x5.mp4` (poster as frame 0), `<id>_*.jpg`, `<id>.srt`.
- Sound: `python -c "import imageio_ffmpeg,subprocess,sys;subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-i',sys.argv[1],'-af','ebur128=peak=true','-f','null','-'])" <mp4>`.
  Target about −16 LUFS integrated, peak below −1 dB.
- Delete `stills_*` folders, set the status in `experiments.csv` to `ready`.
