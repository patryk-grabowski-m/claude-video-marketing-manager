---
name: report
description: Collects results of the video creatives (Buffer post metrics, GA4 sessions and lead events by utm_content), updates the experiment log and writes conclusions plus recommendations on what to boost with a small budget. Use when someone says "how are the videos doing", "which creatives work", "/report".
---

# Report

`PLUGIN` = two levels above this skill's base directory.

## Data
- Buffer connector: metrics of every sent post listed in `buffer_ids` in `marketing/experiments.csv`
  (views/impressions, reactions, link clicks, video retention where available).
- GA4: `python "<PLUGIN>/tools/ga4_report.py" --days 30 --json` – sessions, engaged sessions and only the goal events
  from `config.json -> goals.events`, per `utm_content` (= creative id). Other conversions on the site do not count.
- Fill the metric columns in `experiments.csv`. `clicks_per_1000` = link clicks / views × 1000.

## Daily mode
Only update the numbers. Conclusions only after at least 500 views per creative.

## Weekly (Monday) and monthly mode
Write `marketing/reports/<YYYY-MM-DD>.md`:
- ranking of hooks (3-second retention, average % watched), angles and segments (clicks per 1,000, leads), CTAs;
- what is solid and what is still noise (always give the number of views a conclusion rests on);
- next week's plan: which variables to test;
- **boost recommendations:** 1–3 creatives with the best retention and clicks, with a suggested small budget and
  duration (e.g. a few dollars/euros a day for 3–5 days) and goal (video views or website traffic). The user boosts
  manually in Meta Business Suite / LinkedIn Campaign Manager. The agent never spends money.
