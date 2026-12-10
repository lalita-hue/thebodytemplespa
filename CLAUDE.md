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
  webhook, results + $37 tripwire ("7-Day Feminine GLP-1 & Nervous System Reset"; bonus 14 days VIP in
  The Feminine Gut, Radiant Self Premium $79/mo, on Kollab). Upsell: Sovereign Self 1-on-1 VIP Coaching.
  Settings at top of the script: GHL_WEBHOOK_URL, CHECKOUT_URL, COACHING_URL.
  Look: night-bloom (deep indigo, violet, sunset orange) from Lalita's flower photo; dragonfly from the
  spa logo at the top. Lead form asks first name, email and phone (all required).
  Footer: slogan "The Future Is Yours" + "© <year> The Body Temple Spa. All rights reserved."
  Dec 5, 2026: `GHL-feminine-gut-audit.html` updated to the live version (real webhook + checkout URL, first/last name)
  and the offer image swapped for Lalita's "7-Day Feminine Gut Reset / Lalita's personal progress" banner (before/after,
  skin, metabolic age). Preview: https://claude.ai/artifact/K68MARebttS29CycNC1c2D
  Banner updated to a taller version (1800x850, saved as `content/feminine-gut/offer-banner-personal-progress.jpg`) and shown
  slightly wider than the offer text so it reads bigger.
  Offer layout (Dec 5, 2026), top to bottom: banner, 3 paragraphs (rewritten Dec 6: "Your body won't let go of belly fat..."), product name "The 7-Day Feminine GLP-1 & Nervous System
  Hormonal Reset", $37, "Start your journey to:" with check marks (Lose Stubborn Hormonal Belly Fat, Get Metabolically
  Younger, Fix Skin & Inflammation Problems, Boost Mood & Energy), then the "What's inside:" box (Meal Map; Nervous System
  Regulation Ritual; BONUS 14 days VIP), then the $37 button.
- Audio product name is now **"Nervous System Regulation Ritual"** (Dec 6, 2026). It is NOT 60 seconds, so never say
  "60-Second". Earlier names: "Pre-Meal 60-Second Vagal & Somatic Audio Rituals", "Pre-Meal 60-Second Nervous System
  Regulation Ritual". The banner image still says "Pre-Meal Audio Rituals".

## Automations

- Esthetics pre-care automations (facials, waxing, lash & brow, chemical peels): `automations/esthetics.md`.
  Instructions written by Mabry (esthetics; has "Mabry's Personal Calendar" in GHL). Screenshots in `automations/screenshots/`.
- GHL calendars: Body Sculpting services, Personalized Acne Consultation, Mabry's Personal Calendar,
  Lalita Sundari's Personal Calendar, Malynda's Practicioner Calendar, Virtual Assistant's Personal Calendar.
- GHL workflows can't be created via API; they're built in the dashboard.

## Facial booking links (correct as of Nov 2026)

Used on the facials thank-you page `GHL-facials-thankyou.html`. Base: `https://link.thebodytemplespas.com/booking/oz27FgTyetnlFEnG2O11/sv/<id>`
(use the `link.thebodytemplespas.com` domain, not the old `api.leadconnectorhq.com` links).

| Service | Price | ID |
|---|---|---|
| The Reveal Custom Facial | $100 / 60 min | `696aa31fb05c4c3fcadea2ba` |
| 90 Min Reveal Custom Facial | $145 / 90 min | `6ac2d988cdf1578919223575` |
| Luminous Facial Lift (Lymphatic & TMJ) | $145 / 60 min | `698a9263ed5dc0f5c3b274e8` |
| 45 Min Lymphatic Facial (was "30 Min", $85) | $105 / 45 min | `68e2636150b0a6bfa01f2626` |
| Royalty Dermaplaning Facial | $145 / 60 min | `69f3b1f13ebf6d6921ee501d` |
| Ultra Sonic Skin Scrubber Facial | $120 / 60 min | `69f3b1b7fac7294f8e196b2b` |
| Microchanneling | $225 / 45 min | `69f51db1feb24d3d8444944e` |
| Define Jaw Line Sculpt (badge: Most Popular) | $199 | `6a30584d7b028c161b530b7f` |
| Chemical Peel Consultation | $0 (complimentary) | `6b0483aa129d1d14404f5b2c` |
| Acne Treatment | $155 | `6a78cc9f1bbd34854e1bc06f` |

Text-to-book number on that page: +1 959-400-9242.

## Payroll / visits spreadsheets (Sebastián builds them)

- Sebastián Sáenz keeps the therapist visits + pay slip spreadsheets. His email in GHL: Sebastiansaenz628@gmail.com.
- Process: Georgina enters all the visit info; then the review goes **therapist by therapist**, matching each one against GHL.
- The visits sheet already has a therapist filter at the top.
- Sheet name: **"Payroll + Lead Tracker"**. Updates Lalita asked for (Nov 2026):
  - **Payslip tab** has two parts per therapist: (1) a **detailed breakdown** for internal review
    (every appointment with the client's name and the appointment date), and (2) the **summary payslip**
    that gets sent to the therapist, as done so far.
  - **Lead Tracker tab:** add the total amount paid per appointment, and make it easy to compare, per
    appointment: amount paid, service cost, tip and revenue.
  - Emailed these updates to Sebastián on 2026-11-24 (subject "Updates for the Payroll + Lead Tracker sheet").
  - Also mentioned earlier: missing visits / wrong amounts to fix; mark couples visits to cross-check with the partner.
- Marty's pay was reviewed and is good to go (Nov 2026).
- **Full payroll + Georgina bonus process (Spanish, Dec 9, 2026): `payroll/proceso-payroll.md`.** Google Sheet "Payroll"
  id `15ueU6Vd5ef6S9x3NW6awN-dRo3dxZ9kmnZIb-vzHe1w`. 2-week cycles; Georgina's bonus is monthly (tab "Georgina Bonus").
  Current staff: Julia Miller, Adam Kozachyn, Ann Loyer, Lalita Sundari (owner), Mabry Cooper, Malynda Barakadyn,
  Marty Bertoni, Georgina Mc Bain (programmer, 0%).
- Files (Dec 9, 2026): Payroll sheet tabs go up to "Cycle NOV 22 - DEC 5 2026"; "Georgina Bonus Nov 2026" already exists
  (79 visits + 30 add-ons → Tier 1 $42.50 / Tier 2 $82.00 / Tier 3 $121.50). Newest lead tracker in Drive:
  `The_Body_Temple_Spa_Lead_Booking_Tracker_2026_Reconciled_Final.xlsm` (id 15CmB6674HVDsWayI6RBHP43DaU5JuUga, Excel with
  macros, last edited by hello@ on Dec 9). The "Payroll + Lead Tracker" updates were emailed to Sebastián on Nov 24.
- Lead tracker goal (Lalita, Dec 9, 2026): ONE workbook for two jobs so nothing is tracked twice:
  (1) daily leads (calls, messages, inquiries): source, service asked for, category, responded/booked, value → conversions
  and marketing spend; (2) payroll: each appointment done that day by a specific therapist, plus tips and add-ons. Payroll
  runs every 2 weeks, so it needs a Payslip window: pick a therapist (and cycle) and see all their tracked appointments
  with tips and add-ons, plus a summary.
- Tracker structure: monthly tabs (January–December); daily summary rows 4–34, MONTH TOTAL row 36, entry rows from row 40,
  columns A–L: Date | Client Type | Source | Service Interested In | Category | Responded? | Conversation Started? |
  Booked? | Service Booked (actually holds the client's name) | $ Value | If Not Booked — Why? | Amount Collected.
  Dropdown source list in column X; other tabs: Yearly Dashboard, Dropdown Lists, Category Report, Category by Source,
  Package Payments. File has macros (VBA).
- Dec 9, 2026 update (new file "The_Body_Temple_Spa_Lead_Booking_Tracker_2026_Payroll.xlsm", sent to Lalita; not stored in
  the repo because it holds client data): added payroll columns M–V to every month (Client Name | Booked By |
  Appointment Date | Therapist | Service Done | Service Cost (paid) | Add-on | Add-on $ | Tip | Payroll Notes), a Staff tab
  (name + commission %), a Payslip tab (pick therapist + cycle dates → summary, detailed breakdown, all-therapists table)
  and a hidden "Payroll Data" tab. Decisions: appointment date separate from lead date; EVERY visit gets logged in the
  tracker; add-ons on the same row; payslip calculates commission = % × (service + add-on), tips 100% to the therapist.
  Commission %: Adam 33, Ann 60, Julia 33, Lalita 50, Mabry 33, Malynda 33, Marty 35.
  Usage instructions / prompt: `payroll/lead-tracker-prompt.md`.
- Dec 10, 2026: therapist dropdown list = **Adam, Ann, Elvira, Lalita, Malynda, Marty** (Elvira is new, 33%; Julia and Mabry
  removed from the list). Lalita said "Elvera"/"Melinda"/"Anne" by voice; spelled Elvira, Malynda, Ann. Fixed the dropdowns
  (first version didn't show them). Payslip now has: Therapist dropdown, Pay cycle dropdown (2-week cycles, Sun–Sat, e.g.
  "Dec 6 - Dec 19 2026", listed on the Staff tab), and optional custom start/end dates for any period.
- Dec 10, 2026: added a **Price List** tab (all services from `GHL-services-menu.html` with category + price, couples as
  per-person $125/$155, first-time specials, Chemical Peel Consultation $0, membership visits $120/$165; add-ons in column E
  incl. Vibration Plate Lymphatic Reset $15). Service Done (Q) and Add-on (S) are dropdowns from it; Service Cost (R) and
  Add-on $ (T) fill automatically, and can be typed over when the client paid a different price (discounts, packages).
  Lalita now opens the tracker in Google Sheets from Drive (uploaded as .xlsm).
- Google Drive/Sheets connector is connected to the Google account that owns the spa documents (Lalita's coaching Gmail).
  Live tracker in Drive: "The_Body_Temple_Spa_Lead_Booking_Tracker_2026_Payroll.xlsm", id `1GPVQU_EMAXIkGQ9QFG0jUt47rGHFMUMD`
  (capital I in "AXIk"). Claude can read/download it but can't edit it in place: it's an .xlsm (Sheets connector only edits
  native Google Sheets; Drive connector only changes files it created). To let Claude edit directly: File → Save as Google Sheets.
- Dec 10, 2026: Lalita sent the link to the same .xlsm (opened in Sheets, not converted), so still not editable by Claude.
  Asked for the **Date column (A) of every month to be a calendar picker** so the Payslip pay period shows exactly which
  services were done, with commission on services + add-ons and tips 100% to the therapist. Done: date validation on
  A40 down to the entry area (and O) in every month; new file sent. Also found a broken formula in the Drive copy
  (December R40/R41, a dragged cell), fixed in the new file. No new data had been entered since the previous version.
- Dec 10, 2026 (later): Lalita asked to delete columns I (Service Booked) and J ($ Value) and put Client Name right after
  Client Type, **only on the December tab** (other months unchanged). Done; December is now A–T (see
  `payroll/lead-tracker-prompt.md`). Before deleting, December data was moved: names typed in Client Type → Client Name;
  therapist (and "/tip 25") from I → Therapist/Tip; $ Value → Service Cost ("145 - 10% off+ 130.5" → 130.5, original in
  Payroll Notes); "Tip 24"/"20 tip" from the Why? column → Tip; "Georgina" in Amount Collected → Booked By. December Revenue
  now = Service Cost + Add-on $. Reports (Category Report, Category by Source, Yearly Dashboard, Payslip) repointed.
  Mabry still appears as therapist on Dec 8 (Sharon Troisi, Korean Lash Lift $125) but isn't on the Staff list.
  Row 40 had a test entry from Lalita (Adam / Head & Face Massage / Foot Scrub, no date), kept.
  Then Lalita also had the **Booked By column deleted** in December (its data too; "we don't really need it").
  December is now A–S. Payslip's Booked By shows blank for December.
  Mabry added back to the Staff/therapist list at 33% ("she's still working with us"). Therapist list is now
  Adam, Ann, Elvira, Lalita, Mabry, Malynda, Marty.
  Scripts (scratchpad, not repo): tbuild/build.py then tbuild/post_dec.py.

## Services menu (Services & Gift Guide)

- Lalita's full services menu for GHL is saved in `GHL-services-menu.html` (cover page with search, specials,
  category index, all service pages, closing page). Its main stylesheet lives separately in GHL and isn't in the repo.
- Live preview of the menu: https://claude.ai/artifact/DmkGjkePSjy864MUgUjVxH (private to Lalita). Its styles recreate the real
  page's look (cream/peach cover, espresso + terracotta, serif headings) and are saved in `services-menu-preview-styles.html`.
  Lalita wants previews to keep the same look as the live page (thebodytemplespas.com/services-menu).
- Price changes (Nov 24, 2026): First Time Functional Longevity Coaching special $85 → $92.50;
  Functional Longevity Consultation $155 → $185. (Special card still says "Save $70" / "reg $155" until Lalita confirms.)
- Added (Nov 24, 2026) a first-time special at the top of the specials: "First Time — Chemical Peel Consultation",
  $0 complimentary, booking link `.../sv/6b0483aa129d1d14404f5b2c`.

## Offers / pricing ideas

- (Nov 24, 2026) First tier of an offer (product not named yet): checkout shows the regular price **$961**; on the call,
  the client gets a coupon valid only that day for that product, bringing it to **$697**. Coupon code changes every week.
  Upgrade credit: they pay $697 but get the full **$961** as credit. If they upgrade within 30 days
  (wording to confirm: "after 30 days" vs "within 30 days"), the full $961 counts toward the higher tier.
  GHL coupon setup (explained Dec 6, 2026): Payments > Coupons > create (fixed $264 off $961 = $697, limited to that product,
  start/end date for the week, 1 use per customer), then turn on the coupon field in the funnel's order form element.

## 7-Day Reset Meal Map

- 7-Day Feminine GLP-1 Meal Map (for the $37 7-Day Reset): `content/7-day-reset/meal-map.html` → re-render to
  `content/7-day-reset/7-Day-Feminine-GLP-1-Meal-Map.pdf` (Playwright page.pdf, Letter, print backgrounds). Video script:
  `content/7-day-reset/meal-map-video.md`. The rest of the Reset files (course upload, upgrade video, mockup) are on branch
  `claude/serene-johnson-sanh0e`.
- Week 1 "Nourish First" targets: protein **20–30 g per meal**, fiber **8–12 g per meal** (soluble fiber foods; added Nov 28, 2026),
  water = half body weight in oz, breakfast within 1 hour of waking.
- Nov 28, 2026: every breakfast, lunch and dinner on the Meal Map was checked against those targets and portions added
  (e.g. omelet + ¼ cup black beans, salmon/chicken salads + ½ avocado, quinoa bowl + 3 Tbsp hemp hearts, broccoli in the
  turkey stir-fry, 1½ cups asparagus with the salmon). Snacks are extra and don't need to hit the targets.

## Webinars

- Feminine Gut webinar countdown (display page): https://claude.ai/artifact/YGJRG4geJEhEEbQDNUoiNc. Change the date in
  `WEBINAR_START` at the top of its script (Eastern time, -05:00). Webinars at 5:15 PM Eastern: Nov 22, Nov 29 and Dec 6, 2026 (Sundays).

## Lalita's weekly goals & program status (Dec 1, 2026)

- Content goals: **1 YouTube video + 1 live every week** (not happening yet), plus carousels.
- Programs are where YouTube/lives/purchases lead people next. Status: **7-Day Reset: finished**.
  **The Hair Temple Blueprint (hair analysis): in progress.** Still to build in the Feminine Gut Academy:
  **Detox Him** program and **Feminine Energy Masterclass**.
- Dec 1, 2026: Lalita asked for help setting priorities and a weekly plan.
- Feedback form workflow (Dec 3, 2026): Lalita wants every feedback form submission to notify her by text + email with
  the client's answers. Setup: trigger "Form Submitted" (filter: the feedback form), action "Internal Notification"
  (Email) + "Internal Notification" (SMS) to Lalita, answers inserted as {{contact.<field>}} merge fields;
  workflow setting "Allow re-entry" ON so repeat clients trigger it every time.

## Front door code lock: VIP entry idea (Dec 4, 2026)

- The spa door has a keypad code lock; clients sometimes can't open it even with the code.
- Plan in progress: send clients their code the morning of their visit (assistant or GHL automation) with a short
  how-to video, framed as a private, VIP-member entry.
- Decided: the lock supports a **unique one-time code per client**. The **assistant creates each code every morning and
  texts it** to that day's clients (manual, not automated), so codes change every visit and nobody keeps one forever.
- Why: sometimes nobody is at the front (Lalita may be in a session or on a live), and a locked door felt like friction.
  Setting expectations ahead of time (booking confirmation + reminder) is meant to turn it into a private, premium welcome.
