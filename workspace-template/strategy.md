# Creative strategy

The agent reads this file before every new creative. Edit it freely. Test results and conclusions go to
`experiments.csv` and `reports/`, not here.

## Goal
<!-- What counts as a result. Example: sign-ups and demo requests from the videos, measured as the GA4 events
in config.json -> goals.events. Views and likes are only a signal on the way. -->

## Audience segments
<!-- 3–6 groups of people you sell to, each with its main pain. Codes are used in experiments.csv. -->
| code | who | main pain |
|---|---|---|
| SEG1 | | |
| SEG2 | | |

## Angles (product benefits)
<!-- One angle per creative. Never five features in one video. Only features visible in your product,
your website or your designs. -->
| code | angle | screens / captures (ui/boxes.js names) |
|---|---|---|
| ANG1 | | |
| ANG2 | | |

The agent never invents numbers ("40% fewer no-shows"). Numbers go into creatives only after you approve them in
`config.json` -> `approved_facts`.

## Hook types (first 2–3 s)
| code | type | example |
|---|---|---|
| SCENE | a scene from the viewer's day | "Your day hasn't started and the phone is already ringing." |
| QUESTION | a question to the segment | "Running your agency alone?" |
| CONTRAST | before / after | only with real numbers |
| POV | the customer's point of view | "Your client emails for the third time: any news?" |
| MYTH | busting a belief | "Clients never forget appointments. Really?" |
| SPECIFIC | one concrete feature | "A client booked at 11:40 pm. You were asleep." |

## CTAs
Texts and links are in `config.json` -> `cta`. The end card shows the CTA text and the short URL; post
descriptions use the same URL with UTM parameters.

## Style rules
- Story first, animation second. Calm, continuous transitions, no sound effects.
- The voice-over starts within the first second. The CTA card stays on screen for at least 4 s.
- When nothing happens, cards stay still: no slow zooms or drift.
- Product data in the UI must be fictional (placeholder names). Never real customers.
- Subtitles on every version, because most people watch without sound.

## Formats
| platform | format | length |
|---|---|---|
| Instagram Reels, Facebook Reels | 9:16 (1080×1920) | 15–35 s |
| Facebook and Instagram feed | 4:5 (1080×1350) | 15–40 s |
| LinkedIn (company page) | 4:5 | 20–45 s |

## How we test
- **One variable per test.** Variant B differs from A only in the hook, or only in the CTA. The hook is the first
  3 s, so the same middle can be rendered with several hooks.
- **Hooks** are judged by retention: share of viewers past 3 s and average % watched, after at least 500 views.
- **CTAs and angles** are judged by link clicks per 1,000 views and by goal events in GA4
  (`utm_content` = creative id). Leads are rare, so judge monthly, not daily.
- **Split:** about 70% of creatives are variants of winners, 30% new ideas.
- **Instagram:** links in captions are not clickable. Count Instagram through the bio link with `utm_source=instagram`.
