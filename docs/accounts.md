# Accounts and keys (all free plans)

Keys go only into `.env` in your project folder (copy `.env.example`). Never commit `.env`, never paste keys into a chat.

## Gemini API – AI voice-over (5 min)
1. https://aistudio.google.com/apikey -> **Create API key** (it may create a Google Cloud project).
2. `.env`: `GEMINI_API_KEY=...`
3. Pick a voice: the setup skill renders a test sentence in a few voices. On the free tier Google may use the texts
   to improve its services; ad scripts are public anyway.

## Buffer – posting to Facebook, Instagram, LinkedIn (15 min)
1. https://buffer.com, Free plan.
2. Connect channels: a **Facebook Page** (not a profile), an **Instagram business or creator account** linked to that
   page, a **LinkedIn company page** (you must be its admin).
3. In Claude: Settings -> Connectors -> **Buffer** -> Connect.
Free plan limit: 10 scheduled posts at once across the organization.

## Cloudinary – video hosting for Buffer (3 min)
Buffer downloads videos from a public link.
1. https://cloudinary.com, Free plan.
2. Console -> **API Keys** -> copy the **API environment variable** (`cloudinary://KEY:SECRET@CLOUD_NAME`, reveal the secret).
3. `.env`: `CLOUDINARY_URL=cloudinary://...`
Check: `python <plugin>/tools/upload.py --check`.

## GA4 – results per creative (15 min)
1. https://console.cloud.google.com -> select or create a project.
2. APIs & Services -> Library -> **Google Analytics Data API** -> Enable.
3. IAM & Admin -> Service Accounts -> **Create service account** (no roles) -> Keys -> Add key -> **JSON**. Save the
   file outside your repository, e.g. `~/keys/ga4-reader.json`.
4. GA4 -> Admin -> Property access management -> **+** -> the service account e-mail (`…@…iam.gserviceaccount.com`) -> **Viewer**.
5. GA4 -> Admin -> Property details -> **Property ID** (a number).
6. `.env`: `GA4_PROPERTY_ID=<number>` and `GA4_CREDENTIALS=<path to the JSON>`.
7. Lead events: see `tracking.md`.
Check: `python <plugin>/tools/ga4_report.py --days 7`.

## Music
Free tracks for commercial use, for example Pixabay Music (no credit needed; skip tracks marked Content ID).
See `marketing/music/README.md`.
