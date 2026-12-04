---
name: daily
description: The daily video marketing loop – results report, the next creative, voice-over, render in all formats, Buffer drafts for approval, short summary. Use when someone says "daily creative", "run the daily loop", "/daily", or when the scheduled task runs.
---

# Daily loop

Work in the user's project folder; everything is in `marketing/` (if there is no `marketing/config.json`, run the
`setup` skill instead and stop).

1. **Report:** the `report` skill in daily mode (numbers for creatives published 1–7 days ago).
2. **Plan:** the `creative` skill: the next experiment, brief, voice-over script, captions.
3. **Produce:** the `produce` skill: voice-over, spec, check frames, render 9:16 and 4:5.
4. **Publish:** the `publish` skill: Buffer drafts. Nothing is published without the user's explicit OK in the chat.
5. **Summary** in the user's language: what was made today, which variable is tested and why, what waits for approval.

If Buffer already holds creatives for the next 3 days, skip steps 2–4 and only report.
On Mondays also run the weekly report (`report`, weekly mode).
If `voiceover.mode` is `manual`, stop after step 2 and ask the user for the recording.
