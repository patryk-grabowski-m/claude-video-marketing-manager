# Lead tracking with Google Tag Manager (no code changes)

Goal: count leads from the videos as their own GA4 events (for example `sign_up` and `generate_lead`), separate
from any other conversions on your site, and send them to the Meta Pixel too. Everything happens in Google Tag
Manager; your site's code stays as it is. Put the event names in `config.json -> goals.events`.

## 1. Find out what your forms do after success
Open GTM **Preview**, submit each form once with test data (write "TEST" in it) and note what happens:

| what you see after success | trigger type in GTM |
|---|---|
| a new page loads (e.g. `/thank-you`, `/welcome`) | **Page View**, condition: Page Path equals that path |
| the address changes without a reload (single-page apps: React, Vue, Inertia…) | **History Change**, condition: Page Path equals the new path |
| the page stays, a success message appears | **Element Visibility** on the message's CSS selector, with **Observe DOM changes** on |
| a classic form posts and reloads | **Form Submission** (often unreliable in modern apps; prefer the options above) |

For a success message, pick a selector that only matches success (e.g. the success icon's class), not error
messages, and add a Page Path condition so the same toast elsewhere in the app does not count.

## 2. Built-in variables
Variables -> Configure -> enable **Page Path**, **History Source**, **New History Fragment** (and the Form
variables if you use Form Submission).

## 3. GA4 event tags
Tags -> New -> **Google Analytics: GA4 Event** (your measurement ID or the existing Google tag):
- `sign_up` on the registration trigger,
- `generate_lead` on the demo / contact trigger, with a parameter `lead_type` = `{{Page Path}}` to tell forms apart.

## 4. Meta Pixel (optional, for later boosting)
1. Meta Events Manager -> Connect data sources -> Web -> create a Pixel, copy its ID.
2. GTM -> Templates -> Search gallery -> "Facebook Pixel" -> a **PageView** tag on All Pages, and tags
   **CompleteRegistration** / **Lead** on the triggers above.
3. In every Pixel tag: Advanced settings -> Consent settings -> require `ad_storage` (if you use Consent Mode).

## 5. Test and publish
1. GTM Preview: submit each form with test data. The tag must fire on success and must not fire on a validation error.
2. GA4 -> Reports -> Realtime: the events appear within seconds (with consent denied GA4 only gets modelled data).
3. Check that UTM parameters survive redirects and cookie consent: open `https://your-site/?utm_source=test&utm_content=test`,
   accept cookies, and the address must still contain `utm_…`. A short link such as `/demo` must keep them too.
4. Publish the container.
5. GA4 -> Admin -> Key events -> mark your goal events as key events. Admin -> Custom definitions -> an event-scoped
   dimension `lead_type`.

## When it breaks
These triggers depend on how the site looks (paths, CSS classes). If someone rebuilds the forms, check them again
in Preview. The most durable option is one line in the site's code after a successful submit:
`dataLayer.push({event: 'generate_lead'})` with a **Custom Event** trigger.
