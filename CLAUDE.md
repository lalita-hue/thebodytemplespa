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

- **Gift card page:** https://thebodytemplespas.com/giftcards (use in all gift card promos).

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
- Email/SMS campaigns live in `content/`. Christmas 2026 gift card campaign: `content/christmas-gift-card-campaign.md`
  (angle: still need a gift? gift cards are the easy answer; give experiences, not objects; no discount).
- **The Hair Temple Blueprint** (community course; formerly "Insight Program"): hair test (HTMA) +
  supplements + teaching members to read their results. Outline: `content/hair-temple-blueprint.md`.

## Funnels / widgets

- **The Feminine Gut** (by The Body Temple Spa) quiz funnel: `GHL-feminine-gut-audit.html`.
  "Feminine GLP-1 & Hormone Gut Audit", 12 questions in 3 pillars, lead gate posting to a GHL inbound
  webhook, results + $37 tripwire ("7-Day Feminine GLP-1 & Nervous System Reset"; bonus 14 days VIP in
  The Feminine Gut, Radiant Self Premium $79/mo, on Kollab). Upsell: Sovereign Self 1-on-1 VIP Coaching.
  Settings at top of the script: GHL_WEBHOOK_URL, CHECKOUT_URL, COACHING_URL.
  Look: night-bloom (deep indigo, violet, sunset orange) from Lalita's flower photo; dragonfly from the
  spa logo at the top. Lead form asks first name, email and phone (all required).
  Footer: slogan "The Future Is Yours" + "© <year> The Body Temple Spa. All rights reserved."

## Automations

- Esthetics pre-care automations (facials, waxing, lash & brow, chemical peels): `automations/esthetics.md`.
  Instructions written by Mabry (esthetics; has "Mabry's Personal Calendar" in GHL). Screenshots in `automations/screenshots/`.
- GHL calendars: Body Sculpting services, Personalized Acne Consultation, Mabry's Personal Calendar,
  Lalita Sundari's Personal Calendar, Malynda's Practicioner Calendar, Virtual Assistant's Personal Calendar.
- GHL workflows can't be created via API; they're built in the dashboard.

## Payroll tracker (Lead Booking Tracker 2026 Payroll .xlsm)

- **Live copy is a Google Sheet** (Dec 20 2026): "The Body Temple Spa Lead Booking Tracker 2026 Payroll",
  https://docs.google.com/spreadsheets/d/1zqFbJeM5V5r3h8FG7YJ5sMYg2ULZF6qeoc06Q0IK_ic/edit , in the Drive of
  thewomenstemplecoaching@gmail.com. Edit it directly (Google Sheets connector must be on that same account).
  The old .xlsm in Drive (id 1cqYjzw0MuFeitY3kfFPYq3aeZSmdnk0P) is retired. The workbook has no macros.

- Sheets: monthly tabs → hidden "Payroll Data" → "Payslip" (pick therapist + 2-week cycle). Commission % per
  therapist on "Staff" (Adam 33%, Ann 60%, Elvira 33%, Lalita 50%, Mabry 33%, Malynda 33%, Marty 35%, Kira 40% (added Dec 2026));
  commission = % × (services + add-ons), plus tips.
- December 2026 + all 2027 tabs: lead tracker columns (row 39 header, data from row 40) are Date A, Client Type B,
  Client Name C, **Appointment Date D, Status E** (Lalita wants these right after Client Name), Source F,
  Service Interested G, Category H, Responded I, Conversation J, Booked? K, If Not Booked L, Amount Collected M,
  Therapist N, Service Done O, Service Cost P, Add-on Q, Add-on $ R, Tip S, Payroll Notes T; no Booked By.
  The daily summary at the top (rows 3-36, cols A-H) did not move. Payroll Data points at these columns.
  **Deleting or inserting rows on a month tab breaks Payroll Data** (it points at fixed rows): deleted rows give
  #REF! on the Payslip, inserted rows are silently skipped. Fix = rebuild that month's Payroll Data block
  (December block = Payroll Data rows 6375-6947 → December rows 40-612). Tell the team to clear rows, not delete/insert.
  December appointment dates were first copied from the lead date (marked yellow); they were checked against GHL
  appointments (`GET /contacts/<id>/appointments`) in Dec 2026 and fixed. Yellow left = not found in GHL, team to confirm.
  Jan–Nov 2026 keep their old layout on purpose (Lalita, Dec 2026): Appointment Date is column O, Status is column W.
- **Pay follows the Appointment Date, lead cost follows the lead Date (col A)** (Lalita, Dec 2026). A lead logged in
  December for a January appointment is paid in the January cycle. Blank appointment date = not paid; the payslip
  shows "Missing appt date (not paid)". Status is filled only when the visit didn't happen (No-show / Cancelled /
  Rescheduled); those rows drop out of payroll. Blank Status = done, so the payslip stays automatic.
- 2027 tabs ("January 2027" … "December 2027") were added with the December layout; they feed Payroll Data and a
  2027 table on the Yearly Dashboard (rows 19-33). Category Report / Category by Source still cover 2026 only.
- "Price List" col D = **CP Price (ClassPass)**. Used automatically when Client Type starts with "CP",
  Source = ClassPass, or the client name has "(CP)".
- ClassPass (CP) prices from GHL, Dec 2026: Facials: Ultra Sonic Skin Scrubber $72, Luminous Facial Lift $87,
  Royalty Dermaplaning 60 min $99. Lymphatic: 100 min Drainage Sculpting $177, 60 min Drainage Sculpting $78,
  30 min Drainage Sculpting $42, 30 min Lymphatic Sculpting Facial $33, 60 min Lymphatic Complete Detox $84.
  Massages: 60/90 min Deep Recovery First-Time $75/$99, 30 min Swedish $18, 60/90 min Swedish $72/$90,
  60/90 min Couples $150/$186 (for the pair; $75/$93 per person), 90/120 min Hot Oil Body Scrub $129/$165,
  45/75 min Sciatica $75/$93, 60/90 min Deep Recovery Anti-inflammatory $102/$117, 30 min Scalp $39,
  30 min Neck $42, 60/90 min Prenatal $75/$93, 30/60 min Myofascial $45/$78,
  30/45/60/90 min Sport Therapeutic $45/$63/$78/$102. Body Sculpting: HourGlass Non Invasive Lipo $189,
  Bridal Package $900. (CP Womens Health and CP Waxing have 1 service each, prices not yet recorded.)
- GHL add-ons (31): 15 Min Extra Time $45, 24K Eye Bags Mask $10, 30 Min Extra Upgrade $65,
  Anti-inflammatory Muscle Cream $15, Aromatherapy $10, Brazilian Ombre Brows PMU $555, Deep Pore Extractions $15,
  Dermaplaning $45, Foot Hydration $15, Foot Scrub $25, Full Lip Color PMU $555, Hand Hydration $15,
  Heated Bamboo Stick $15, Hot Stones $15, Infrared Sauna Blanket 30 min $65, Korean Lash Lift $85, LED Mask $35,
  Lip Blush $555, Lymphatic Facial $65, Massage Gun $10, Nipples wax $16, Oil Scalp Massage $45,
  Post-Op Anti-inflammatory Oil $15, Professional Eyebrow Design $45, Reflexology 30 min $55,
  Scalp Massage Upgrade 15 min $45, Sound Healing $65, Stomach Strip $19, Vacuum Sculpt Pro $65, Vajacial $65,
  Vibration Plate Lymphatic Reset $15.
