---
name: publish
description: Puts rendered creatives into Buffer as drafts (or scheduled posts when the user asks) for Facebook, Instagram and LinkedIn, with videos hosted on Cloudinary. Use when someone says "post it", "put it on social", "schedule the posts", "/publish".
---

# Publish

Needs the Buffer connector (channels in `config.json -> publishing.buffer`) and `CLOUDINARY_URL` in `.env`.
`PLUGIN` = two levels above this skill's base directory.

0. **Name by publish date:** when a post gets a day, the creative id becomes `<YYYY-MM-DD>-<angle>-<word>` with the
   day of its first post (never the day it was made). Rename the folder and every file starting with the old id,
   replace the id in `posts.md`, `brief.md`, `spec.js` and `experiments.csv` (`id`; `date` = the publish date);
   no re-render is needed (only names change). Drafts without a day keep the id without a date.
   If the day changes later, rename again and update `utm_content` in the scheduled posts.
1. **Host the videos:** `python "<PLUGIN>/tools/upload.py" marketing/creatives/<id>/<id>_9x16.mp4 marketing/creatives/<id>/<id>_4x5.mp4`.
   Links go to `marketing/creatives/<id>/links.json`. Without the key, stop and tell the user.
2. **One post per channel** from `posts.md`: 9:16 video as a Reel on Facebook and Instagram, 4:5 video on LinkedIn.
   - Facebook: `metadata.facebook.type = 'reel'`.
   - Instagram: `metadata.instagram = { type: 'reel', shouldShareToFeed: true }`; the caption says "link in bio".
   - LinkedIn: video asset with a title.
   - `schedulingType: 'automatic'`, video `thumbnailOffset: 0` (the poster is frame 0).
3. **Drafts by default** (`saveToDraft: true`) when `publishing.mode` is `drafts`. Schedule (`mode: customScheduled`
   with `dueAt` in the channel's time zone, or the channel's queue) only when the user asked for it in this chat,
   with the day they named. Use the channel's posting-schedule time for that weekday if they gave no time.
4. **Never publish now** and never approve drafts without the user's explicit OK in the chat, every time.
5. Verify with `list_posts` (status, no errors), write the Buffer post ids to `experiments.csv` (`buffer_ids`,
   e.g. `fb:<id>;ig:<id>;li:<id>`) and set the status to `queued`.
6. Remind the user: the Instagram bio link must point to the CTA URL with `utm_source=instagram`.

Buffer free plan: at most 10 scheduled posts at once across the organization, so with 3 channels about 3 days ahead.
To change a scheduled post's video or text (with the user's OK): `edit_post` with the new `text` and/or `assets`
(keep `thumbnailOffset: 0`, the LinkedIn video title); omit `mode`/`dueAt` so the time stays.
