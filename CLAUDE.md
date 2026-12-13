# Notes for Claude

## Tasks = GoHighLevel (GHL), never Asana

When Lalita asks for "my tasks", "pending tasks", "what's on my plate", etc.,
pull them from **GoHighLevel**, not Asana. Do not use the Asana tools for tasks.

- API host: `services.leadconnectorhq.com` (auth is injected by the session proxy; no key needed)
- Location ID: `oz27FgTyetnlFEnG2O11` (The Body Temple Spa)
- Open tasks:

  ```bash
  curl -sS -X POST -H "Version: 2021-07-28" -H "Content-Type: application/json" \
    "https://services.leadconnectorhq.com/locations/oz27FgTyetnlFEnG2O11/tasks/search" \
    -d '{"completed":false,"limit":100}'
  ```

- Mark a task complete (only when Lalita says it's done):
  `PUT https://services.leadconnectorhq.com/locations/oz27FgTyetnlFEnG2O11/tasks/<taskId>`
  with body `{"completed":true}` (same headers as above).
- Create a task: `POST https://services.leadconnectorhq.com/locations/oz27FgTyetnlFEnG2O11/tasks`
  with `{"title","body","assignedTo":"<userId>","dueDate":"<ISO>","completed":false}`.
- Team user IDs: Georgina Mc Bain `GsYbT3st89lCZ9br97vA`, Ann Loyer `okHTaQE5BnJLGV2nmymL`,
  Mabry Cooper `aWwBfmjczARmKisaDBIQ`, Russel Cabudbud `XZ6Y7sGrTw5BHJ5jtdLd`,
  Sebastián Sáenz `s0rDQ5D7HFkFbYkRyuMT`, Malynda Barakadyn `gszFoEKVK6cxXYTyuWAI`,
  Lalita `l9RzLvtlZA2vYqYLhGIM`, Frank Mike `dcYvkU2P7BDRGUDWXJjM` (Frank handles email/Kit: moving contacts from GHL to Kit).
  Full list with emails: `GET /users/?locationId=oz27FgTyetnlFEnG2O11`.
- Emailing the team: use Gmail drafts (see "Sending emails" below). GHL sending is only a last resort
  when Lalita explicitly asks for it:
  find the person's contact (`GET /contacts/?locationId=...&query=<email>`), then
  `POST /conversations/messages` (header `Version: 2021-04-15`) with
  `{"type":"Email","contactId","subject","html"}`. Georgina's contact ID: `ZiopFUcKiv1FXnBPLugV`.
- Lalita's tasks are the ones assigned to "Lalita Sundari - Owner". Show those first,
  sorted by due date, then team tasks (Georgina, Russell, Sebastian, Alex, Ann) and unassigned ones.

## Sending emails / messages: ALWAYS get approval first

- **Never send an email or text without Lalita's approval.** Always show her the full draft
  (to, subject, body) first and wait for her OK before sending.
- Connected Gmail account: **lalita@thebodytemplespas.com** (Lalita's spa email).
- **Send emails through Gmail, not GHL.** Gmail can now send directly (send_message, reply,
  forward) and create drafts. Either way, show Lalita the full email here first and only send
  after she approves. If Gmail isn't connected, tell her
  to reconnect it at https://claude.ai/customize/connectors and start a new session (don't fall back to GHL).
- **Georgina's work email is `hello@thebodytemplespas.com`** (note the "s" in temple**spas**). Send to that,
  not her Gmail. In GHL it's saved as an additional email on her contact, so pass `"emailTo":"hello@thebodytemplespas.com"`.

## Brand

- **Slogan: "The Future Is Yours."** Use it in footers and brand copy (exactly these words, nothing added).
- The logo's small tagline reads "Self care is self love". It is not the slogan.
- Logo: a dragonfly over "THE BODY TEMPLE SPA" on a peach/orange glow.
- Footers: "© <year> The Body Temple Spa. All rights reserved."

## Saving information

Lalita wants everything she tells Claude saved. Record standing preferences and
business facts in this file.

## Content

- YouTube/live outlines live in `content/youtube-outlines.md`. Add new outlines there.
- Topics so far: "Is It My Hormones or My Gut?", "Is This Really a Toxic Relationship?",
  "Why Successful Women Attract Relationships That Drain Their Bodies"
  (Nov 2026). Earlier outline: "Detox Him First".
- **The Hair Temple Blueprint** (community course; formerly "Insight Program"): hair test (HTMA) +
  supplements + teaching members to read their results. Outline: `content/hair-temple-blueprint.md`.

## Funnels / widgets

- **The Feminine Gut** (by The Body Temple Spa) quiz funnel: `GHL-feminine-gut-audit.html`.
  "Feminine GLP-1 & Hormone Gut Audit", 12 questions in 3 pillars, lead gate posting to a GHL inbound
  webhook, results + $27 tripwire, shown as a "Unique offer, normally $69" (was $37 until Dec 13, 2026) ("7-Day Feminine GLP-1 & Nervous System Reset"; bonus 14 days VIP in
  The Feminine Gut, Radiant Self Premium $79/mo, on Kollab). Upsell: Sovereign Self 1-on-1 VIP Coaching.
  Settings at top of the script: GHL_WEBHOOK_URL, CHECKOUT_URL, COACHING_URL.
  Look (since Dec 13, 2026): "peach glow", a light cream, peach and sunset-orange gradient with fine grain, from
  Lalita's color photo (replaced the earlier dark night-bloom look). The offer box on the results page has a clear,
  light background. Dragonfly from the spa logo at the top. Lead form asks first name, last name, email and phone
  (all required). Webhook and checkout URLs are set; coaching link is hidden (empty).
  Offer banner (Dec 13, 2026): Lalita's peach banner (reset mockup + "Lalita's personal progress": before/after,
  skin, metabolic age), no price in the picture; the price shows only in the page text ($27, normally $69).
  Footer: slogan "The Future Is Yours" + "© <year> The Body Temple Spa. All rights reserved."

- **Feminine Gut Webinar countdown**: `GHL-feminine-gut-webinar-countdown.html` (made Dec 13, 2026), peach glow look.
  Counts down to the weekly webinar, every Sunday 5:15 p.m. Eastern (spa time zone America/New_York, Athens GA),
  shows "We're live now" for 90 minutes, then rolls to the next Sunday. Settings at the top of the script:
  WEEKLY_DAY/HOUR/MINUTE, FIXED_DATE (one-time date), LIVE_MINUTES, JOIN_URL (button hidden while empty).
  Live page (artifact, private to Lalita until she shares it): https://claude.ai/artifact/DidAW2LLy5ibRC8GQUvfSS

## Automations

- Esthetics pre-care automations (facials, waxing, lash & brow, chemical peels): `automations/esthetics.md`.
  Instructions written by Mabry (esthetics; has "Mabry's Personal Calendar" in GHL). Screenshots in `automations/screenshots/`.
- GHL calendars: Body Sculpting services, Personalized Acne Consultation, Mabry's Personal Calendar,
  Lalita Sundari's Personal Calendar, Malynda's Practicioner Calendar, Virtual Assistant's Personal Calendar.
- GHL workflows can't be created via API; they're built in the dashboard.

## Podcast: The Ascension Room

- Lalita hosts **The Ascension Room** podcast. Guest outlines live in `podcast/`.
- Outline structure (don't skip any part): Cinematic Opening (primary + alternative question) →
  Segment 1 Roots (~5 min, opens with "describe your journey with one song") → Segment 2 The Work + The Topic (~25 min) →
  Segment 3 The Counterpoint (~8 min: steelman critics, a cross-episode link, the objections people really have) →
  Segment 4 Practical Applications (~12–15 min: honest framing, who it's for/not, "what do they do tomorrow morning", where to find the guest) →
  Closing: The Ascension Question, closing song, "the one truth", then the final closing question (asked LAST in EVERY interview, word for word):
  "Imagine it's 20 years from now and we got it right — technology and human wellness truly working together. What does that world look like, and what part did your work play in building it?" Then a ~60-second host opening, a ~20-second short version, and a "Still needed" list.
- Guest questionnaire Lalita sends: 1) what you do, 2) your story, 3) your turning point, 4) who you serve,
  5) what you hope people disagree with, 6) the biggest misconception about your work, 7) where to find you,
  8) your message to someone not sure they're ready to invest.
- Episodes so far: Rodrigo Serrudo (Virtus Artifex, strength coach; outline on branch `claude/membership-landing-page-zzgwcu`),
  Chris Verdi (Muscle Activation Techniques), Juicy Kitty Kare Queen (vaginal/"kitty" health, Skool community;
  `podcast/ascension-room-juicy-kitty-kare-queen.md`).

## Priorities (updated Dec 11, 2026)

- Focus now: **offer, content and sales**: finish developing the programs, make content (carousels), and marketing.
- The hire Lalita wanted is done. The Christmas tree is up at the spa.
- Christmas content: post around Christmas, including a **gift-ideas carousel**.
- Done, don't add back to the plan: **training with Alex** (the role-play sessions) and the **Sunday 5:15 p.m. webinar setup**.
- Programs: **Feminine Resurrection** (done), **7-Day GLP-1 Reset** (done, hosted on Kollab), **Hair Temple Blueprint**
  (hair test, almost done), **Feminine Energy Masterclass** (build next) then **Detox Him** (Lalita chose this order on Dec 11).
- **Membership trifold** (spa) needs more work; it's on the plan.
- Content she wants: long-form YouTube videos and lives, reels, and carousels.
- Two brands: **The Body Temple Spa** and **Lalita's personal brand**; content is sometimes interchangeable.
  Lalita-brand content points to the **Gut Audit**, which ends with the 7-day reset offer.
- Current plan: `content/planning/plan-dec-2026.md`.
