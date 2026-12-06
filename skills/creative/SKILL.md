---
name: creative
description: Plans the next video creative from test results – segment, angle, hook, CTA, music, voice-over script, storyboard and post captions with UTM links. Use when someone says "new creative", "plan the next video", "/creative".
---

# New creative

Read first: `marketing/strategy.md`, `marketing/config.json`, `marketing/experiments.csv`, the newest file in
`marketing/reports/` (if any), `marketing/music/licenses.csv`, `marketing/ui/boxes.json` (available screens).
The product website is `SITE_URL` in `.env`.

## Choose the experiment
- About 70%: a variant of the best creative so far that changes **one** thing (hook, or CTA, or angle, or music).
  Put that in `test_variable` and the base creative id in `variant_of`.
- About 30%: a segment or angle that has not been tried yet.
- Do not repeat the same segment + angle more than once in 5 creatives, unless it is a hook or CTA test.
- With little data (under 500 views per creative) draw no conclusions: rotate segments and hook types in turn.

## Content
- Only features that are visible in the captures, the designs or on the website. Numbers only from `approved_facts`.
- Layout from `strategy.md -> Video layout`: Problem ~20% → Promise ~15% → Product ~10% → Features ~30% →
  Payoff ~15% → Outro ~10%. Every part must be in the video; name the part in each storyboard row (column "part")
  and sum up the parts' times in the brief.
- Voice-over in `config.json -> language`: 5–9 short sentences, 15–35 s, spread over the parts (Problem 1–2,
  Promise 1, Product 1, Features 2–3, Payoff 1, Outro 1). The first sentence is the hook and starts
  right away. The last sentence is the brand name (or brand + tagline), with about 1 s of pause before it.
  The CTA is not read out; it is on screen.
- Music only from tracks with `ads_ok = yes` (or none: a generated pad).
- Captions per channel: Facebook (story + link), Instagram (short, "link in bio", hashtags), LinkedIn (professional,
  benefits as a short list, link). No invented claims.

## Save
Create `marketing/creatives/<angle>-<word>/` (no date: the creative id gets the **publish** date, never the creation
date, when it is scheduled; see `publish`) from `marketing/creatives/_template/brief.md`:
- `brief.md`: the filled template (hypothesis: why this may work, with a reference to results),
- `voiceover.txt`: only the voice-over, one sentence per line,
- `posts.md`: captions per channel with links: the CTA URL + `utm_source=<facebook|instagram|linkedin>`,
  `utm_medium` and `utm_campaign` from config, `utm_content=<creative id>`. For Instagram also the bio link with
  `utm_source=instagram&utm_content=bio`.
Add a row to `experiments.csv` with status `plan`.

If `voiceover.mode` is `manual`, show the user the text of `voiceover.txt` and ask for a WAV recording.
