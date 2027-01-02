# Notes for Claude

## Key links (read these first)

- Website attribution sheet (READ ONLY, where website leads really came from):
  https://docs.google.com/spreadsheets/d/1BZUTMOx6sZkZ7WAwNHHYmp0HW3qXGi86aNwZIRJSrls/edit
- Lead & payroll tracker 2026: https://docs.google.com/spreadsheets/d/1zqFbJeM5V5r3h8FG7YJ5sMYg2ULZF6qeoc06Q0IK_ic/edit
- 2026 numbers by month dashboard: https://claude.ai/artifact/B1adKPKqdrbxkb3gsTeXaf
- December numbers dashboard: https://claude.ai/artifact/TjtceFLYW8dfTzfM1mwc61
- BTS team guide (Call Guide, Scripts, Objections): https://claude.ai/artifact/WPzZpLBxxbzVVM5qFEYuqw
- Weekly Therapist Schedule (who works which days/hours; read it live): https://docs.google.com/spreadsheets/d/1y3X0FGG3trNWauK3eAUFVDNrSQfhnYwFiKPI3Qjk1MU/edit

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

## Agenda for Dec 23, 2026 (Lalita, Dec 22 night)

1. **Numbers**: monthly numbers review (leads, bookings, revenue, ad spend / ROI per offer; Dec 8 160% booking-rate
   oddity still to explain).
2. **Finish the follow-up process**: text templates per stage from her BTS scripts (`operations/follow-up-scripts-source.md`),
   then move cards once Georgina renames the stages.
3. **Automate the daily payroll & lead tracker update**: e.g. a scheduled task each morning that pulls yesterday's
   leads/bookings/payments from GHL and prepares the rows (writes only after Lalita approves, per the tracker rule).
4. **Automate monthly numbers**: a monthly report (Marketing ROI tab + Windsor spend).
5. **How Georgina works with Claude** so every lead gets contacted: daily lead list per stage, who's due today,
   what to send (uses the 8 stages + templates).
6. **Emails & email sequences (Kit)**: the acne webinar sequences (drafts in `marketing/kit-webinar-sequences.md`,
   parked), one nurture sequence per service/problem, and the "No Response – Nurture" handoff from GHL to Kit.

- Google Drive backups (Dec 31, 2026; Lalita: "just in case"): folder "Numbers & dashboards" (1IExfcg6ElhuFMgwvODRvpk9mMslHUMXU) in
  The Body Temple > Operations > Finances holds PDF + interactive HTML copies of the 2026 and December dashboards (data as of Dec 30).
  BTS team guide single file in The Body Temple > Sales & Communication Scripts (1VaExJPeD_eOzciGRIJ0q1NOXHW95f58F). Re-upload after big
  changes. Build script for the offline copies: scratchpad only (embeds d3 + the data into the page).
  Website attribution sheet's Drive home (Lalita, Dec 31): The Body Temple > Marketing & Advertinsing (1cD-2YJJkUVwaLoWDSoT54kqTK8udosW3);
  Lalita moves it or adds a shortcut herself (the connector can't move it).
  She calls it the "Universal Tracking Sheet" (The Body Temple Spa). Email with its link SENT to lalita@thebodytemplespas.com Dec 31.

## Plan from Dec 31, 2026 (Lalita, end of year)

1. Daily tracker / payroll for 12/31 (last day of the year).
2. Check the year's numbers and finish the 2026 dashboard.
3. Georgina's daily prompts + process so she can do the daily tracker / payroll herself (she'd do the DAY BEFORE).
4. Vision plan + goals for the coming years from all our data. Lalita thinks the constraint is RETENTION and LTV: ideas to raise both.
5. Most growth so far looks ORGANIC (Google listing / website) plus Google Ads: check more, then focus on growing that channel.
6. LATER (just to discuss): grow the spa as a brand; her bigger dream is wellness real estate (one of the biggest wellness industries).

## Reminders from Lalita (Dec 31, 2026, evening)

- PAYSLIP EXTRA: Marty helped with the spa laundry. Add a laundry payment to his payslip for the next pay cycle
  (amount in Lalita's Dec 31 message; scratchpad note). The Payslip has no field for extras yet: add an "Other pay
  (reimbursements / extras)" line per therapist + cycle, shown on the payslip summary and the All Therapists table.
  DONE Dec 31: new tab "Other Pay" (date in the cycle | therapist | amount | reason | note). Payslip row 15 "Other pay (extras)"
  (+ reason), row 16 TOTAL PAY includes it; All Therapists col Z "Other pay (in Total pay)", Total pay (U) and Truist hours include it.
  "Missing appt date" check moved to Payslip E9:F9. Any future extra (reimbursement, bonus) = one row on Other Pay.
- 12/31 tracker WRITTEN (Lalita OK, Dec 31): 15 rows inserted (lead rows now end at 734, summary starts 735) + done visits; Payroll Data
  December block re-synced. Answers: Lalita's own treatment with a therapist that is PRACTICE = not paid, no row (Luminous Facial Lift
  12/31). An overpayment at a couples visit that the booking note says is "rest + tip" = tip split evenly. A 2nd checkout charge for a
  visit already paid in full = double charge → refund (front desk refunds + tells the client). INVOICE RULE (Lalita, Dec 31): ALWAYS read
  the invoice's title/notes/line items in GHL: a separate small invoice titled as a tip IS the tip.
  Universal Tracking Sheet gaps: some form leads never reach it (browser blocks the script) or show no visit path; leave the source
  "Website" then. A "bing / organic" touch = found us on Bing search.
- Email "Refund for Zachary Hanson ($62.50)" SENT to Georgina (hello@) Dec 31: refund the double checkout charge + tell the client.
  Row 260 col T says "refund requested 12/31"; update it once she confirms the refund.
- NEXT TASK after the 12/31 tracker: the monthly Google review RAFFLE (pick the winners from December's Google reviews),
  then a Kit blast email sharing the winners. Lalita will share which campaign it is. Show the draft, send only on "send email".

## Pick up here (Jan 1, 2027; Lalita left for New Year's, Dec 31 night)

- DONE Dec 31: Kit raffle/New Year email SCHEDULED by Lalita for Jan 1, 6 AM ET (broadcast 27970946, letter version, all subscribers).
  GHL to Kit re-sync done (113 added, 1,288 tags, 0 errors).
- NEXT, in order:
  1. DONE Jan 1: prize texts SENT + delivered (Lalita OK) and a GHL note on each contact (prize, deadlines: winner posts by Jan 15 +
     books by Mar 2; runner-up upgrade by Jan 31). Watch for their replies / the screenshot. Was: Text Beth (winner) and Renna (runner-up) about their prize (drafts from Dec 31: Beth's includes the apology for the reschedule +
     door screen, the claim rules, and the Jan 17 visit; Renna's offers the free upgrade). Show Lalita first; she sends or approves.
  JAN 1 TRACKER WRITTEN (Lalita OK, Jan 1): December row 734 (12/31 8:50 PM missed call; lead rows now end at 735, summary 736;
     Payroll Data December block re-copied), Alberta's row L "Opted out (DND)" + card to Lost & Can't Contact; January 2027 rows 40-42
     (2 FB lymphatic leads + a booked website lead) and header U39 "Offer / Campaign" added to the January 2027 tab.
     A tip PREPAID on a booking invoice (invoice tipsReceived) goes in S right away; it reaches payroll only when N is filled.
     PACKAGES SOLD THROUGH THRIVECART (Stripe) never show in GHL payments (Lalita, Jan 1): e.g. the Lymphatic Massage Package $1,458
     (revelarte.thrivecart.com/lymphatic-massage-package; host is blocked in this environment). A GHL card in Packages /
     "New Package Purchase" is the sign. Ask Lalita for the sessions count to value each visit.
     Lymphatic ESSENTIAL package = 10 sessions of 60 min, $1,350 + 8% sales tax = $1,458 charged (Lalita, Jan 1) = $135 per session.
     SALES TAX on ThriveCart packages is NOT revenue: M = package price before tax, tax noted in T. (A 15-session package also exists.)
     Written Jan 1: January 2027 row 43 (package sale, A blank) + December row 603 (her 1/4 visit P = $135, session 1 of 10).
     GHL API MOVE DROPS ADD-ON TIME (Jan 1): moving a service booking via PUT /calendars/services/bookings/{id} resets the length to
     the main service (add-on minutes dropped; a longer slot is refused as "not available"). After an API move, tell Lalita to open the
     booking and click Save (GHL's own screen counts add-on time). Invoice payments don't link to the booking: it shows "$0 paid".
  2. Check the email's results in Kit (opens, clicks, unsubscribes).
  3. Jan 1 daily tracker (spa closed? check GHL) + 12/31 late sales after 8 PM.
  4. Dec 31 plan items: finish the 2026 dashboard / year numbers; Georgina's daily prompts for the tracker/payroll (day before);
     vision plan with retention/LTV; organic + Google Ads channel focus.
  TO DO (Lalita, Jan 1): package sales page for the Luminous Facial Lift client coming Mon Jan 4 (GHL task created, due Jan 4 8 AM).
  5. Open: Zachary's refund (row 260 T) once Georgina confirms; Front Desk Google Doc 2027 rules; Dec 20-Jan 2 payslips due Fri Jan 8.

## 2027 GOAL (Lalita, Jan 1, 2027)

- THE GENERAL GOAL FOR 2027 = INCREASE THE LIFETIME VALUE (LTV) PER CLIENT. Besides maintaining what we have, all our
  efforts go toward raising each client's lifetime value (fits the Dec 31 plan: retention + LTV is the constraint; plan in
  operations/ltv-cac-plan.md).
- TO DO: an email to the team sharing this general goal (Lalita asked to add it to our tasks, Jan 1). Draft it, show her,
  send only on "send email".

## PICK UP NEXT: Front Desk Daily Procedure (Lalita, Jan 1, 2027 evening: "we did really good", she's tired, continue later)

- The procedure = operations/front-desk-daily-process.md, a GENERAL business SOP we keep developing (no dates/names/tech in it).
  Working notes/history: operations/front-desk-process-notes.md.
- DONE and approved: Daily order, Who decides, Part 1 Morning check (therapists, rooms, confirmations).
- IN PROGRESS: Part 2 Follow-ups. Continue the same way: Lalita sends a GHL conversation screenshot + says the case and
  what to do; Claude writes the rule/script. Done so far: card moves need the front desk's yes; Responded only when THEY
  reply; prices only after they answer; case "they asked, we asked back, they went quiet" (same-day call, day 1 check-in,
  day 2 one-option text, then 1 Week / 2 Weeks / Nurture).
- STILL TO WRITE: Part 3 end of day (what was missed + column L), special cases (refunds, STOP, gift bookings, couples
  guests), old backlog pace, then the email to Georgina about the procedure (show first, send only on approval).
- WAITING ON LALITA: move the 19 cards Georgina put in Responded after the Dec 31 New Year texts (none replied) to the
  no-reply stage?; a short correction email to Georgina (today's rooms email listed coaching in Room 2, which is wrong);
  update the Drive copy of Follow-up Lessons with lessons 6-7; what Georgina decided for the two 3:00 Jan 2 clients
  (update that room note).

## Team roles (Dec 21, 2026)

- **Georgina uses Lalita's Claude account** (Lalita, Dec 24, 2026): she works in sessions like this one, with the same GHL,
  Sheets and Gmail access. Her daily workflow: `operations/georgina-daily-workflow.md`.
  Follow-up lessons (mistakes found + what to do instead, Lalita asked Dec 25): `operations/follow-up-lessons.md` (Drive copy, current: Google Doc 1w3P-DN8JqDwwrbeljVnzl-xUW4KutntSf33TsRG_U8U "Follow-up Lessons for Georgina (updated Dec 25, 2026)", same folder as the workflow doc; the older copy 1n7mkuwD-_mpl-0I2ikbCN53Uc10RxV771kaKtd-r3fg is out of date). Add to it
  whenever we find a new one. Rule: read the whole conversation before every follow-up and answer what the client last asked.
  Google Drive copy (Dec 24): Google Doc "Georgina's Daily Workflow with Claude" (ID 1CP35UaGltwmsTP5_2lm4iizpcyrP64OjIfc1SNDU5lA)
  in Drive folder Sales & Communication Scripts > BTS Costumer Care - Scripts. Update it when the workflow changes.
  GEORGINA RUNS THE DAILY TRACKER (Lalita, Jan 1, 2027): every morning, for the DAY BEFORE (/daily-tracker yesterday), and she may
  approve the WHOLE tracker plan herself ("Everything"), money rows included. Questions only Lalita can answer: cells left blank with
  T "WAITING ON LALITA: ...", plus ONE email from the spa Gmail to lalita@thebodytemplespas.com "Tracker questions for <date>"
  (Lalita approved this email; Georgina says "send"). The 8 PM evening tracker run gets turned OFF once Georgina starts (Lalita, Jan 1).
  Georgina comes in ~7 AM: tracker FIRST (7-9 AM, before texting opens at 9), then /leads-today at 9 (Jan 1).
  CHECKING GEORGINA (Lalita, Jan 1): NO daily report; a WEEKLY report for Lalita instead (the week's tracker re-checked against GHL,
  what Georgina changed or answered). Lalita won't edit the tracker herself anymore. Georgina works MON-SAT; on Mondays she does
  Saturday + Sunday, then the WEEKLY REPORT right after (email to Lalita, Sun-Sat week; Lalita OK, Jan 1: no fixed time).
  SET UP Jan 1: scheduled task "Georgina's morning tracker" (trig_01NFeQKoBfqKAb9KnoixeA81), Mon-Sat 6:45 AM ET, fresh session each
  run, starts Mon Jan 4 (Jan 2 run = no-op). It needs Google Sheets + Gmail connectors and the thebodytemplespa repo added on its
  page (claude.ai/code/routines/trig_01NFeQKoBfqKAb9KnoixeA81); the prompt checks out branch claude/tender-brahmagupta-znvc4c.
  The 8 PM "Daily lead tracker" task (trig_01MywgYqQzgN46jHqTKTCRXm): TURNED OFF Jan 1, 2027 night (last run Jan 1 8 PM;
  its plan for 1/1 = 5 new rows + 3 questions). JAN 1 ROWS WRITTEN Jan 2 (Lalita OK): January 2027 rows 44-49 (Richard Schmook
  = lead, Lalita). December row 643 (Jennifer Martin, 1/2): N Adam, S $25, paid from Gary Maner's prepaid couples credit ($165 left;
  GHL notes on Jennifer + both Gary contacts). Email about Jessica Harbison's failed membership card SENT to Georgina Jan 2. Georgina's morning tracker takes over Mon Jan 4.
  EMAILS FROM THE MORNING TASK (Lalita, Jan 1): the questions email + Monday weekly report come FROM hello@thebodytemplespas.com TO
  lalita@ (GHL or Gmail both OK). The scheduled task has no Gmail connector (not offered; it has Google Sheets + Drive + the repo),
  so Claude writes the email out and Georgina sends it from hello@ herself, or Claude sends it via GHL if she asks.
  EMAIL to Georgina "Starting Monday: your morning tracker with Claude" APPROVED by Lalita Jan 1, SENT Jan 1, 2027 (Gmail, to hello@,
  with signature). Exact body:
  operations/emails/georgina-morning-tracker.html (send to hello@, includeSignature). Follow-up process = a separate email (Lalita).
  PLAN (Lalita, Jan 1): she's on Claude Pro; Georgina keeps using Lalita's account for now (Team plan = own logins, maybe later;
  switching means setting up the morning task + connectors again under the new login).
  Payslip emails still go through Lalita. Steps for her: section 0 of operations/georgina-daily-workflow.md.
  GEORGINA MAY APPROVE (Lalita, Dec 24, 2026): in her sessions, Georgina can approve GHL card moves, tags, and column L
  (why not booked) writes herself. Everything else (other tracker columns, payroll, emails, Kit, prices) still needs Lalita.

- **Lead tracking** is now done by Lalita with Claude, not Georgina. Georgina only fills the "why didn't they book"
  column (col L) at the end of each day, WITH Claude (Lalita, Dec 24: she doesn't fill it by herself; Claude reads the
  conversations, proposes the reason, Georgina confirms), and focuses on working leads (Lalita will train her to use Claude for this).
- **Hind** (new, works 1 day a week) takes over Google Business Profile posts, SEO pages and articles.
  Georgina may review Hind's work but doesn't do it herself.
- **Door code**: the daily door-code task is being replaced. Lalita plans to automate it and switch from codes to
  key cards (Georgina may still do it for a few more days).
- Lalita asked Georgina for her full list of daily tasks (Dec 21, 2026).

## Working the pipeline (discussed Dec 21, 2026)

- Georgina's current practice: messages every New Lead but leaves them in New Lead ~4 days before moving them.
  Claude recommended moving cards right after each contact so the stage always says whose move it is.
- Proposed stages: New Lead → Contacted – Waiting for reply → Responded – Needs follow-up → Followed up – Waiting on
  them (Lalita's new stage idea) → New Booking / No response – Nurture / Lost (with reason).
- Proposed follow-up timing (no reply): Day 0 call within 5 min + text/email, 2nd call same day; Day 1 call + text;
  Day 2 text → move to week-2 follow-up; Day 4–5 call + text with an offer; Day 7 "should I close your file?" text;
  Day 10 last text; Day 14 → Nurture (Kit). Replied then went quiet: Day 1 nudge, Day 3, Day 7, Day 10–14 → Nurture.
  "Lost" only when they say no, STOP, wrong number, bad fit or booked elsewhere. Texts 9 AM–8 PM, max 1 a day.
- Full process (stages, timing, daily routine, text templates, GHL setup): `operations/pipeline-follow-up-process.md`
  (drafted Dec 22, 2026). Final stage names, EXACT (Lalita, Dec 22: use these exact names, the timing is part of the name):
  1 New Lead; 2 Didn't Respond (Day 0–2); 3 Responded but Needs Follow Up; 4 No Reply – 1 Week Follow Up;
  5 No Reply – 2 Weeks Follow Up; 6 New Booking; 7 No Response – Nurture; 8 Lost & Can't Contact. Only 2 follow-ups after day 2
  (one within week 1, one in week 2), then Nurture. GHL setup section removed from the doc at her request.
  8 stages total: "Followed Up – Waiting on Them" was dropped (Dec 22); answered leads stay in Responded until they go quiet.
- Stage-rename email sent to Georgina Dec 22, 2026 (exact names, per-pipeline rename list). Once she confirms, move
  every card to the right stage.
- NEXT (Dec 23): text templates per stage, built from Lalita's BTS scripts in Drive folder "Sales & Communication
  Scripts" (BTS: Follow up Massage Client Scritps, BTS: Massage Spa Client Communication, Time objection) adapted with
  the Sales Resources PDFs (Ghostbuster follow-up, 8-Figure Follow-Up Process, Generic DM Setting). Summary + file IDs:
  `operations/follow-up-scripts-source.md`.
- Service "problem" wording for follow-up texts (Lalita, Dec 23, 2026): massage = relax / relieve pain; lymphatic = fluid
  retention, bloating, inflammation; post-op = healing & recovery after surgery + fibrosis prevention; facials/esthetics =
  clear, glowing, rejuvenated skin; waxing = smooth skin; lash & brow = frames/accentuates the face, beauty & confidence;
  permanent makeup = "enhance your natural beauty with defined brows and/or lips" (Lalita, Dec 22: the main desire is
  beauty, shape and definition; "save more time every morning" was dropped as too long. Don't say "confident" to new leads: people we don't
  know may not want to admit they don't feel confident); body contouring = localized fat reduction (Lalita keeps "reduce localized fat" in every body text, Dec 22: each text goes out on a different day, so repeating is fine; body A2 ends "…or are you still wanting to reduce some localized fat?", Lalita, Dec 22).
- New-lead timing (Lalita, Dec 23, 2026): the automatic text goes out when they put their info → wait 1–2 min for a reply
  → no reply = call (no extra text right after) → same-day follow-up 6–8 hours after they put their info = call only, no text. Day 1: text, then call. Day 2 text (her words): "Hi [Name], just making sure that we are able to help best. Are you still looking for [service] to help with [relaxation or pain relief]?" (Dec 22)
- Price question answer (Lalita, Dec 23, 2026): "Yes, absolutely, I can share prices! We have a lot of different options,
  so just so I can help best… is there something specific you're dealing with?" + 3 options that match the service
  (lymphatic: fluid retention, bloating, inflammation; massage: relaxation or pain relief). Table in the process doc (all 8 services approved Dec 23).
  After they share the problem: share the options, then ALWAYS end with "May I know which one will work better for you?"
  Lash "both": no combo price, the team decides what to say on the call (Lalita, Dec 22). Price answers for all 9 services reviewed Dec 22.
  Body contouring price answer (Lalita, Dec 22): "Yes, absolutely, I can share prices! It depends on the area and how many sessions.
  You get 15% off a series of sessions, and each area has its own price. May I know which area of your body you're wanting to treat?"
  "Gets defensive" objection (Lalita, Dec 22): apology line + per-service question, e.g. "May I know if you're wanting more like a
  60 or 90 minutes?" style: asks the LENGTH (massage/post-op 60 or 90, lymphatic 60 or 100) or the specific service (services.py field dq).
  PRICE RULE (Lalita, Dec 22, corrected): the "How much is it?" answer stays for everything (ask about their PROBLEM first), also when
  they name a service with different lengths/options (e.g. "how much is lymphatic?"). ONLY a service with one price (e.g.
  dermaplaning) → give the price right away, then the follow-up line. Don't ask for the length instead of the problem.
  Follow-up line after a one-price answer (approved Dec 22): "It's [price]. And just so I can make sure it's the right one for you… may I know
  what's going on that made you want [service]?" (Call Guide objection "They ask the price of a one-price service").
  Prices are only shared AFTER they answer the question. Price List prices stay as they are (Lalita, Dec 22).
  Waxing price question ends "…so just so I can help best… what area of your body are you wanting to get waxed?" (Lalita, Dec 22).
- Booking line (Lalita, Dec 23, 2026): "Yes, of course! Let me check… We are a little booked, but I can definitely find a
  time for you. What would be the best day and time for you, just to see if we can match it with our availability?"
- Week 1 follow-up = call only (Opener 3); no F1 text (removed by Lalita, Dec 23, 2026); F1-R text only for people who
  replied before. The "reason to come back" (tip/video about their problem, any service) moved to week 2 (day 8–10),
  then the final F2 call + text (day 12–14).
- Call Guide (Dec 22, 2026; Lalita chose a tap-through page + PDF): https://claude.ai/artifact/UHcCfQ56zqB3uhrDgQELWj,
  source `operations/call-guide/index.html` (PDFs per service in the same folder). Built from her BTS call scripts.
  Top of the page has only the Service picker; scripts show [Name] / [your name] for the team to say (Lalita, Dec 22).
  Past-client text (Lalita, Dec 22): "How has your [body/face/skin] been feeling since then?" matched to the service
  (massage/lymphatic/post-op = body; body contouring = "How has your body been feeling and looking since then?" (Lalita, Dec 22; B1/voicemail/F2 keep "your body contouring", no "session"; body contouring cycle fully reviewed Dec 22); facials = "How is your skin doing since then?" (not "face"); waxing = "…since your last wax with [therapist]. I wanted to check in… how is your skin doing? Any ingrown hairs, irritation, or hair that has grown back that we can help with?"; lash & brow = lashes and brows; PMU = brows and lips).
  NO GHL snippets (Lalita, Dec 22): Georgina will talk to Claude per scenario to get the right text, and the follow-up texts
  will be automated later. Don't create snippets.
  ONE LINK FOR GEORGINA (Lalita, Dec 22): "BTS team guide" https://claude.ai/artifact/WPzZpLBxxbzVVM5qFEYuqw (slug
  ee0edc3a-0b86-4e39-a484-4465344993ce), source `operations/team-guide/` = a tab bar (Call Guide | Scripts by service) over the two
  pages. After changing either page: run `operations/team-guide/build.sh`, then republish index.html, call-guide.html, scripts.html.
  Single-file version for GHL (Lalita hosts it in GHL and sends it to Georgina): `operations/team-guide/BTS-Team-Guide.html`
  (both pages embedded, ~135 KB; build.sh rebuilds it via single.py). Re-send it to her after any script change.
  It covers the whole screen (fixed overlay), which is how Lalita wants it in GHL (page thebodytemplespas.com/sales-scripts-bts-costumer-service-page,
  confirmed working Dec 22). Call Guide: the objection answer box sits ABOVE the objection buttons (Lalita, Dec 22).
  Review page "Scripts by service" (full cycle + coming-back text per service): https://claude.ai/artifact/7CvN4SQcPigMv82ZhjTexg,
  built by `operations/scripts-by-service/build.py` (edit SVC + steps there, run it, republish).
  Stages show HORIZONTALLY as columns, like the GHL pipeline (Lalita, Dec 22); all 7 fit on a wide screen, with stage buttons + arrows to jump; the PDF/print stays vertical.
  Lash and Brow are SEPARATE services (Lalita, Dec 22). All per-service wording lives in `operations/services.py`
  (used by the review page build and copied into the Call Guide). Coming-back texts must END ON A QUESTION about helping
  them (Lalita, Dec 22). Lash (Lalita picked, Dec 22): "It's been about 6 weeks since your last lash lift, so they're probably starting to come
  down. Would it be helpful if I save you a spot this week or next, to keep them lifted and beautiful?" Brow: same, "…since your
  last brow appointment, so they're probably starting to lose their shape… to keep them defined and beautiful?" (lash lifts last ~6–8 weeks).
  PMU coming back is its own cycle (Lalita, Dec 22): first session → ~6 weeks later a healing-check text asking for a PICTURE
  of their [brows/lips] → therapist looks → reply (Lalita's wording, Dec 22: good progression, a few sections where the color needs to be evened out, but
  looking great) leading to the PERFECTING SESSION (2nd session that sets the color evenly so it
  lasts the 2–3 years it should) → ~1.5 years after the perfecting session, a check-in text that again asks for a picture → reply leading to a color refresh (reply approved Dec 22). Always say brows or lips specifically.
  Wording in `operations/services.py` (pmu back / photo / refresh). PMU B1 says "your [brows/lips] appointment"; the final
  voicemail and F2 say "your permanent makeup appointment" (Lalita OK, Dec 22). PMU cycle fully reviewed Dec 22.
  Per-service "What to recommend" menu (problem → service + price) from the Price List tab (Lalita asked, Dec 22).
  "I need to think about it" draft approved as is (Dec 22). "I need to check with my partner" approved as is (Dec 22).
  Objections show the TONE next to them (Lalita, Dec 22). "That's expensive" (approved Dec 22): "Expensive? May I know what you mean
  by expensive?" (tone: confused) → "May I ask… what made you want to do this in the first place? Just because we do things a little bit differently here, just so I can understand."
  "I don't have time" (Lalita, Dec 22): only 2 lines kept: "Can I ask you… when you say time, is it more that your schedule is just
  packed, or that you feel like you shouldn't take time for yourself right now?" → "In your experience, when you have made time to take
  care of yourself, do you feel like it helps you show up better in everything else?" (tone: slow, concerned, not salesy).
  SOFTER 1st line (Lalita, Dec 30): "...is it more that your schedule is just packed, or that it feels like there's no time to take
  care of yourself right now?" (replaces "you feel like you shouldn't take time for yourself"; Call Guide, Objections tab, team guide and GHL single file updated Dec 30; single file NOT re-sent to Georgina: Lalita updates the HTML on the GHL page herself, Dec 30; don't email it to Georgina).
  "Why a card on file?" (Lalita, Dec 22): "We're a professional spa, and we just want to make sure your time and your therapist's time are reserved, as we can get booked pretty easily. And if a client doesn't show up, the therapist is waiting for them, and someone else could be missing out on caring for themselves."
  "I'll do it later" is NOT its own objection: it sits INSIDE "Why a card on file?" as the follow-up when they say they'll add the card later
  (Lalita, Dec 22; wording kept).
  "Can you call me later?" (Lalita, Dec 22): "Oh yes, I only have a minute to myself between clients, just to make sure I take care of you…"
  then the per-service Opener 1 problem question (oq), e.g. "Are you wanting something for relaxation or pain relief?"
  "I don't remember signing up" (Lalita, Dec 22): "No worries at all! It looks like you put your information through [our Facebook ad /
  website / Google], since that's the only way we could have your information. May I know if you're still wanting something for [problem]?"
  (problem per service = services.py field wf).
  Reviewed so far: price, gets defensive, specific-service price, expensive, time, card (+ later inside it), call me later, forgot, insurance (kept), therapist not available (kept), time doesn't work (kept), celebration (kept + follow-ups: birthday "Oh, happy birthday! How old are you turning?", anniversary
  "Oh, congratulations! How many years are you celebrating?"), think about it (approved), check with partner (approved). ALL objections reviewed Dec 22.
  Plan: the process doc stays short with links; no snippets (Georgina asks Claude per scenario; automation later); phone wording lives in the Call Guide.
- Stages are already renamed in GHL to the 8 exact names (seen Dec 22, 2026, in Lymphatic Clients, Lymphatic lead form meta ads,
  Massage). Dec 22 moves (approved): Laura Crews → Massage Therapy Pipeline / Responded (she wants massage for daily lower back pain,
  came in on the lymphatic ad); Crystal Scott → Lymphatic Clients / Responded (asked for phone Dec 10, never called back);
  Mitsy Smith → Lymphatic Clients / New Booking (facial client); Roshani Pettway → Lymphatic lead form meta ads / Responded (said she'd
  check her schedule; check back Saturday Dec 26, Lalita OK; GHL task for Georgina created, due Dec 26 10 AM ET).
  The 6 lymphatic "replies" (Melissa Barnett, Dan Matthews, Alisha Walters, Jami Smith, Jamia Johnson, Charlotte Appling) were only the
  Facebook form auto-message: call with Opener 2, Day 2 text if no answer (not sent yet; plan not approved yet).
  daily_lead_list.py fix (Dec 22): Facebook form messages ("Hello! I filled out your form…") don't count as replies; personal
  Messenger/IG replies count as our contact; the FB auto-reply "Our team will contact you" doesn't.
- Team guide email sent to Georgina Dec 22, 2026 (GHL page link). Meeting Lalita + Georgina to go over it: Thu Dec 24, 2026,
  10–11 AM ET on Zoom (meeting 897 6177 5312), Google Calendar invite sent to both (hello@ and lalita@thebodytemplespas.com).
- Refund rule (Lalita, Dec 22, 2026): if we couldn't see a client at their booked time and had to refund them, their card
  goes to "No Response – Nurture" (emails take over), not a manual rebooking text. Example: Rebeca Garcia Testa (wax).
- GHL contact "Adriana Sanchez Loyer" (W8A9dHjwVHorYDOFnnKB) is Lalita's own test contact: skip it on lead lists and the
  tracker. Greg Kline asked to be removed (9/28/2026): DND + Lost (done 12/22).
- Opt-outs: people sometimes write "remove me" instead of STOP; GHL doesn't flag that. Treat it like STOP (DND + Lost).
- Call openers by timing (Lalita, Dec 23, 2026): 1 calling right away (her words: "Hi, this is just [name] from The Body
  Temple Spa. I saw you put your information to possibly receive [service]. May I know how I can help make your day
  better today? Are you wanting something for [relaxation or pain relief]?" (changed Dec 22; per-service wording in the Call Guide)); 2 calling back later (BTS "few minutes between
  clients" opener); 3 checking back after 1–2 weeks (short, her words: "[Name]? This is just [name] from The Body Temple here in Athens. I saw you wanted [service] a little while ago. I don't want to assume anything… have you found what you were looking for, or are you still looking for help to [problem]?"); past clients.
- GHL API can't edit pipeline stages: PUT /opportunities/pipelines/{id} returns "token is not authorized for this scope"
  (Dec 22, 2026). Stage renames/adds are done by hand in GHL (Opportunities → Pipelines → edit). Rename stages rather than
  delete them, so cards and workflow triggers that point at the stage keep working.
- Suggested GHL automations (built in dashboard): reply → move to "Responded – Needs follow-up"; 14 days no reply →
  Nurture + Kit; new call/text contacts → New Lead card.

## Objections tab (next, Lalita Dec 25, 2026)

- Add an **Objections** tab to the BTS team guide from Alex Hormozi's objection "loops" (training "Building High-Performing
  Sales Teams"). Transcript + plan: `operations/sales-training/` (`objections-tab-plan.md` has his method and our decisions).
  BUILT Dec 26 (draft, needs Lalita's review): `operations/objections/` (template.html + build.sh, pulls SVC from the Call Guide) =
  3rd tab "Objections" in the team guide (artifact updated; build.sh + single.py include it; GHL single file rebuilt but NOT re-sent).
  Layout: 4 rules, "the loop" step by step (confirm value → main concern → 5 universal loops with AAA → next step), "They say…" buttons
  (time, price, partner, not sure it's for me, think about it, bad past experience): green = her approved Call Guide answer, then
  new loops marked "New · needs Lalita's OK". Role-play practice mode (random client line, show answer). Spa-only; separate version
  for high-ticket programs (Feminine Gut, acne) LATER (Lalita, Dec 26). REAL CASES (Lalita, Dec 30): each objection can hold "Real case" scenarios
  (7th field in the OB entry in operations/objections/template.html), shown green "Lalita OK". First one, under "I don't have time":
  text lead says "My schedule is packed" (busy season / New Year) → "That's totally understandable, [Name], it's the New Year and
  everything's busy! Would it help if we circle back with you in a week or two, or would it be easier to pick a time now, even if
  it's a little later, so you can have some time just to care for yourself?" (Lalita: the "for yourself" part goes at the END.) Left out: "I could do it for more". Network: app.notta.ai and 4 notta.io hosts were allowed (Dec 25).

## Sending emails / messages: ALWAYS get approval first

- **Don't send (or offer to send) any email unless Lalita says "send email" (Lalita, Dec 22, 2026).** Don't suggest extra
  follow-up emails on my own. When she asks to see an email, just show it.
- **Never send an email or text without Lalita's approval.** Always show her the full draft
  (to, subject, body) first and wait for her OK before sending.
- LALITA'S EMAIL EVERYWHERE (Lalita, Dec 31, 2026): lalita@thebodytemplespas.com is the address to show in every signature, email and page
  (not her lalitasundari.com address).
- EDITING KIT DRAFTS (Lalita, Dec 31): she edits drafts herself in Kit; ALWAYS re-read the draft first, keep her changes, and PROPOSE
  layout/wording changes before making them.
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
- Business description (Lalita, Dec 30, 2026): "We are Athens' first longevity spa. We help our communities heal, recover, and gain
  confidence in themselves to create their dream lives through elite recovery, healing, and beauty services." Claude suggested adding
  the "how" (root cause, not symptoms; massage + lymphatic + energy work + nervous system regulation + functional health guidance in
  personalized plans).
- SPA LINKS (from the Google Business Profile, Dec 30, 2026): phone/text (959) 400-9242; website thebodytemplespas.com;
  Instagram instagram.com/thebodytemplespa; Facebook facebook.com/61578002040580; TikTok + YouTube @thebodytemplecenter;
  Pinterest pinterest.com/thebodytemplespa; X x.com/bodytemplespas; LinkedIn linkedin.com/in/the-body-temple-spa-641160234;
  Google Maps maps.google.com/maps?cid=3015286570379989224. GBP also lists the spa as women-owned and Latinx-owned.
- CLIENTELE (real data, Dec 30, 2026; Lalita: always use real GHL/ads data, not guesses): Facebook spa ads Dec 2–30 = 54 leads,
  87% women; by age 18–24 2%, 25–34 6%, 35–44 19%, 45–54 22%, 55–64 33%, 65+ 17% (about 3 in 4 are 45+). Main clientele = women
  ~40–65, most 45–64. GHL has almost no ages (intake forms don't ask date of birth; only 26 contacts have one, younger, mostly
  facial/wax leads). Suggested: add date of birth to intake forms. Windsor trial = last 30 days only; Instagram connected via Windsor
  is Lalita's personal account and returned no follower demographics. Sponsor form (Athens Scoop?) answers drafted Dec 30.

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

## Google Sheets

- **Payroll tracker** = "The Body Temple Spa Lead Booking Tracker 2026 Payroll"
  (ID `1zqFbJeM5V5r3h8FG7YJ5sMYg2ULZF6qeoc06Q0IK_ic`), owned by thewomenstemplecoaching@gmail.com.
  Older payroll sheets in Drive ("Payroll", "Payroll System - ...") aren't this one.
  Tabs: Yearly Dashboard, Payslip, January–December (2026), January–December 2027, Dropdown Lists,
  Category Report, Category by Source, Package Payments, Price List, Staff, Payroll Data, plus an empty Sheet1.
- How payroll works: each month tab is BOTH the lead tracker and the payroll source (one sheet, not two).
  Lead stats (daily counts, revenue) key off the lead date in col A. Payroll pulls any row with a Therapist (col N),
  using Appointment Date (D), Status (E: Cancelled/No-show/Rescheduled = not paid), service (O, else G),
  cost (P, else M), add-on (Q/R), tip (S). 'Payroll Data' tab mirrors every row; Payslip filters by therapist + cycle.
- Appointments seen in GHL but never logged as leads (packages, memberships, repeat bookings) go in as
  payroll-only rows: col A (lead date) left blank so lead stats aren't inflated, note in col T.
- DAILY TRACKER (Dec 22, 2026): run the `/daily-tracker` skill (`.claude/skills/daily-tracker/SKILL.md`; data pull
  `operations/scripts/daily_tracker.py <date>`). A scheduled task prepares the plan every evening at 8 PM ET (Lalita, Dec 22); writes
  only after Lalita approves.
- Missed calls (Lalita, Dec 22): log them on the tracker as leads with L = "Missed call" (named callers and unknown numbers);
  people who said what they wanted get the service in G. Overpayments with no clear reason are NOT tips until Lalita checks.
  A deposit that may be refunded is left off col M until it's settled (Lalita, Dec 22). ClassPass rows use the Price List
  "CP Price" column (e.g. 60 Min Myofascial Release CP = $78).
- Treatment plan forms had NO pipeline (Dec 22, 2026), so those leads were never seen. Email sent to Georgina Dec 22 asking for
  3 pipelines (8 standard stages) + one workflow per form (form submitted → opportunity at New Lead + welcome text + call task):
  Women's Reproductive Health, Anxiety & Depression, Chronic Pain Treatment Plan. Insomnia & Poor Sleep (1 contact) and Nerve
  Entrapment (4) left out for now (Lalita). When Georgina confirms: add cards for the ~90 existing contacts (with Lalita's OK).
  Pipelines created by Georgina (seen Dec 24): ANXIETY & DEPRESSION TREATMENT PLAN xXW8ETcRLpP3CmyAHl2S, CHRONIC PAIN TREATMENT PLAN
  5arJMLYKzU9GPMbVxygH, WOMEN'S REPRODUCTIVE HEALTH TREATMENT PLAN 4M8EJ4CSzg48ONj9ADzr (8 standard stages each).
  FINDING (Dec 24): the "Lead Inquiry - Treatment Plan - Anxiety & Depresion" form also sits on the couples, Swedish, lymphatic
  complete detox and services pages, so those leads get the anxiety tag. Route by the page they filled it on (form submission
  page_url). Fix to suggest: each page gets its own form (by hand in GHL). 265 tagged contacts found: 87 booked (left out),
  16 recent never/barely contacted (cards added Dec 24 with Lalita's OK: 6 couples/Swedish + Barbara Brenner → Massage pipeline,
  Lori Parsons → Women's, 8 Nov leads → Anxiety; never contacted = New Lead, contacted once no reply = 1 Week Follow Up),
  159 older than 2 months not booked (revive plan pending).
- REVIVES = 2 MAX (Lalita, Dec 24, 2026), timed from the LAST TEXT SENT: Revive 1 = 1 month after the last text (the F2 text);
  Revive 2 = 3 months after the last text (Revive 1), with a different reason (seasonal offer, new service or a tip about their
  problem, not the same question). After that: emails only, no more texts unless they reply or book.
  Revive 2 text (Lalita's words, Dec 24): "Hi [Name], this is [your name] from The Body Temple Spa here in Athens. I know we haven't
  been able to connect. You reached out to us for [service], and we haven't heard back from you. Are you still wanting help, or should
  I close your file now?" (ends differently from F2, which already uses "How would you like to go from here?"). "Close it" → Lost.
  No reply to Revive 2 within 24 hours → move to Lost & Can't Contact (Lalita, Dec 24).
  Revive 1 text approved as proposed (Dec 24).
  "WE COULDN'T FIT YOU" REVIVE (Lalita, Dec 25): for leads we couldn't book on the day they wanted (e.g. fully booked, no weekend
  spots): "Hi [Name], this is [your name] from The Body Temple Spa here in Athens. I know you wanted [service], and we couldn't fit you
  in on the day you wanted. I'm sorry about that! This week we're offering 10% off plus a free add-on with your [service] if you'd like
  to try us out. You can use it if you schedule this week, even if your appointment is for another day. Would you like to give us a try?"
  (10% off, NOT 3%.) FREE ADD-ON PER SERVICE (Lalita, Dec 25; fixed per service, the text lists the options in brackets; services.py field fa):
  massage = hot stones, hand or foot hydration, or LED mask; lymphatic = infrared sauna blanket, anti-inflammatory oil, or hand/foot
  hydration; post-op = anti-inflammatory oil or hand/foot hydration (NO infrared sauna); facials = LED mask; waxing = brow wax or brow tint;
  lash = brow tint; brow = brow tint (lash tint if already getting the brow tint); body contouring = infrared sauna blanket or LED mask;
  "NOT THE RIGHT TIME" REVIVE (Lalita, Dec 25): for leads who said they decided to wait / not now (e.g. Shanice L., Brazilian + underarm
  wax, got prices 9/15 and said "I've decided to wait"): the same 10% off + free add-on this week offer, "if you want to give us a try".
  APPROVED Dec 25: "Hi [Name], this is [your name] from The Body Temple Spa here in Athens. A while ago you reached out to us about [service],
  and you decided to wait. I totally understand! This week we're offering 10% off plus a free add-on ([add-ons]) with your [service], if you'd
  like to give us a try. You can use it if you schedule this week, even if your appointment is for another day. Would you like to give us a
  try?" In the team guide's Revives stage. Not a Lost lead.
  permanent makeup = a lash lift (Lalita changed it, Dec 25); treatment plans = NO offer. Post-op no-sauna rule confirmed by Lalita (Dec 25).
  TEAM GUIDE UPDATED Dec 25 (Lalita asked to save these responses in the HTML): Scripts by service has a new stage "Stage 7 · No Response –
  Nurture · Revives" (Revive 1, "couldn't fit you" revive, Revive 2, then the moves); Stage 3 starts with "read the whole conversation first"
  + "They ask a direct question about the service" (one-line answer, then the desire question, services.py field dz; lash dz = Lalita's
  words). Call Guide objection "They ask a direct question about the service". GHL single file rebuilt.
- PIPELINE CLEANUP PENDING (Dec 24, 2026; Lalita: continue tomorrow, nothing moved yet): daily_lead_list found 179 backlog cards
  (still in New Lead / Didn't Respond / Responded / 1 Week but quiet 2+ weeks; Georgina did follow up, cards were never moved) →
  proposed: move to No Response – Nurture (no texts), revives pick them up later. 30 contacts replied STOP (GHL sets SMS DND per
  channel, contact dnd stays false) → proposed: Lost & Can't Contact. Michelle Gordon (facial, microchanneling) said she'll revisit
  in January → check in early January. Script fixed: per-channel SMS DND, bare "stop", tapback reactions ("Liked …") aren't replies.
  DONE Dec 25 (Lalita OK): the 30 STOP contacts moved to Lost & Can't Contact. The 179 (182 on Dec 25) DO enter the revive cycle
  (Lalita asked): Nurture + "revive" tag, then Revive 1 / Revive 2 in Georgina's daily batches (pending her OK to move them).
  DONE Dec 25 (Lalita OK): 83 never-replied backlog leads with 2+ personal follow-ups → No Response – Nurture + "revive" tag (Revive 1 in
  Georgina's batches). The 2 refunded leads (Travis D., Aaliyah R.) → Nurture. STILL TO REVIEW (Lalita, tomorrow): 12 never-replied leads with
  only 1 personal text (2 from Nov 28 could get F2 first), ~45 replied + followed up 2+ times (check each last question was answered),
  9 one-follow-up, 4 dropped, 3 couldn't fit, 11 past clients, 2 not-interested → Lost (not yet approved), Shanice L. → "not the right time" revive.
  Dec 25: email "Your follow-up list for today (Sat, Dec 26)" SENT to Georgina (hello@): list attached as an HTML page (names link to GHL),
  team guide explained (Call Guide + Scripts by service tabs), "ask Claude to draft each message, read it over, check it against the Call
  Guide", Follow-up Lessons Doc link, and no meeting yet (Lalita still sorting out details first). Lalita likes emails with more spacing.
  LEAD LISTS FOR GEORGINA (Lalita, Dec 25): always show each person's FULL name with a link to their GHL contact
  (https://app.gohighlevel.com/v2/location/oz27FgTyetnlFEnG2O11/contacts/detail/<contactId>); no initials. daily_lead_list.py now adds the link.
  daily_lead_list.py now also writes a .json next to the .md with each entry's opportunity/pipeline/contact ids.
- REVIVE STEP (Lalita, Dec 24, 2026): comes AFTER the 2-week follow-up, about ONE MONTH after the card was moved to
  "No Response – Nurture" (month cycle). One revive text, sent in small daily batches (~15/day) so Georgina can answer replies the
  same day; tag "revive" on cards waiting for it. Reply → Responded but Needs Follow Up; no reply in 7 days → stays in Nurture
  (emails). Works for every pipeline. Old leads already past a month (e.g. the 159) are due now. Skip DND/opt-outs; texts 9 AM–8 PM.
  Revive text (proposed): "Hi [Name], this is just [your name] from The Body Temple here in Athens. A while ago you reached out to us
  about [service]. I don't want to assume anything… have you found what you were looking for, or are you still looking for help to
  [problem]?" Unknown service: "…reached out to us through our website… are you still looking for some help to feel better in your body?"
  NEXT (Lalita, Dec 22): add these 3 treatment plans (anxiety & depression first) to the BTS team guide (services.py + Call Guide +
  Scripts by service + GHL single file). DONE Dec 24: all 3 plans added (services.py keys anx/pain/womb, Call Guide, Scripts by service, team
  guide, GHL single file) and to the Price List tab (rows 148–156, category "Treatment Plans").
- Treatment plans on the website (thebodytemplespas.com/wellness-center-athens-ga, read Dec 23, 2026; NO prices shown there):
  all are 7-week plans that start with a consultation/health assessment (~20 min talk).
  Anxiety & Depression: massage + somatic work + energy healing + mindfulness, 60–90 min sessions; Swedish + deep tissue +
  aromatherapy; biweekly for moderate, weekly for severe; most feel a change after 3–4 sessions. Weeks 1–2 emotional safety +
  map the body's stress language; 3–4 nervous system downregulation + restore rhythm; 5–6 deepen resilience, let emotion/grief
  flow safely; 7 integrate tools, review progress, build a new normal. Page: /anxientyanddepressionmassagetreatmentplan.
  Chronic Pain: myofascial release, trigger points, joint work, movement teaching, 75 min sessions (/chronicpaingtreatmentplan).
  Sciatica & Nerve Entrapment: deep tissue, nerve gliding, posture, home exercises, 60 min (/nerveentrapmentmassagetreatmenplan).
  Women's Reproductive Health: abdominal massage, supplement recommendation, custom herbal steams, nutrition guidance, 60–90 min
  (/womensreproductivehealthvaginalsteamingtreatmentplan). Insomnia: relaxation massage, craniosacral, nervous system work,
  sleep education, 60 min. Payment plans available. The anxiety plan's lead form also sits on the home and couples pages.
- ANXIETY & DEPRESSION PLAN (designed with Lalita, Dec 23, 2026): 7 weeks; EVERY session = Reiki massage + nervous system
  regulation with sound healing + functional health recommendations (food/sleep/supplement tips), 60 or 90 min.
  Internal plan prices (shared only AFTER the consultation): every 2 weeks (4 sessions) $595 for 60 min / $695 for 90 min;
  weekly (7 sessions) $995 / $1,195; payment plans. Single session: 60 min $200, 90 min $230 (Reiki massage + sound healing).
  Phone rule: don't quote plan prices; if they ask, "it depends on what you need; you can do one session at a time, but
  normally people do a treatment plan, so we start with a consultation." Consultation is NOT free: it costs $10, and the $10
  goes toward their service if they do it ("just so we can actually see what you need"; Lalita, Dec 23). Never call it free.
- Anxiety plan wording (Lalita, Dec 23, 2026): always say "a massage treatment plan for depression and anxiety", NOT "for stress"
  (stress is part of it, but it's not the same). Check-back (her words): "I saw you wanted a massage treatment plan for depression
  and anxiety a while ago. I don't want to assume anything… have you found what you were looking for, or are you still looking to
  feel more calm and more at ease?" Clients coming back need 2 versions: those who bought a plan/package vs those who only did a
  single session (no package).
  Price answer for the plan (Lalita's words, Dec 23): "It really depends on what you need. You can always do one session at a time,
  but normally people do a treatment plan. But I suggest to start with a consultation. It's only $10 and it goes toward the service
  if you end up doing it, so the therapist can see you and know exactly what you need. Will that be helpful for you?"
  Finished-plan coming-back text (approved Dec 23): "It's been a little while since you finished your treatment plan with [therapist].
  How have you been feeling since then? Have you been able to keep that calm and ease?" (ends there: a check-in to start a
  conversation, no booking offer).
  Single-session coming-back text (approved Dec 23, check-in only, same for all treatment plans): "It's been a little while since
  your session with [therapist]. How have you been feeling since then?" (Chronic Pain: "How has your body been feeling since then?")
- Treatment plan FRAMEWORK (Lalita, Dec 23, 2026): Chronic Pain and Women's Reproductive Health use the same script framework as
  Anxiety & Depression (name the plan by its condition, no plan prices on the phone, $10 consultation that goes toward the service,
  2 coming-back versions: finished plan = check-in only / single session). Women's Reproductive is a different plan: Lalita is
  sending its link.
- Treatment plan "What we offer" (Lalita, Dec 23, 2026): ALWAYS ends with the $10 consultation + "Would that be helpful for you?"
  Anxiety & Depression (her words): "Every session brings together nervous system regulation with massage, and we also add sound
  healing, and functional health recommendations like simple food, sleep, and supplements, because it's normally not just one thing.
  But we could start just with a consultation. It's $10, it goes toward your service, so the therapist can see you and know exactly what
  you need. Would that be helpful for you?" Chronic Pain = the SAME plan (massage with nervous system regulation + sound healing + functional
  health recommendations), same ending. Chronic Pain "What we offer" uses the EXACT anxiety text, with no intro line
  (Lalita removed "Chronic pain is usually a pattern your body has learned over time…", Dec 23).
  Consultation phrase everywhere (Lalita, Dec 23): "so the therapist can see you and know exactly what you need."
  Chronic Pain uses the SAME internal prices and 60 or 90 min sessions as the Anxiety plan (Lalita, Dec 23).
- WOMEN'S REPRODUCTIVE HEALTH PLAN (Lalita, Dec 23, 2026): DIFFERENT from the anxiety/chronic pain plans, less massage. Each
  session = 30 min abdominal massage + somatic session (nervous system regulation healing) + custom vaginal steam (20 min, herbs
  picked for their needs) + food/supplement recommendations. Same script framework ($10 consultation, no plan prices on the phone,
  check-in coming-back texts). GHL: "Womb healing - Vaginal steaming" $65 (CP products exist).
  90-min session (Lalita, Dec 23): steam 20 min + abdominal massage ~25 min + somatic/nervous system regulation ~45 min.
  (Earlier draft $215 / $645 / $1,095 replaced: see the $1,750 note below.)
- Lalita (Dec 23, 2026): the $1,750 7-week price on the wellness center page (in an image, not readable as text) is the
  WOMEN'S REPRODUCTIVE plan price (weekly, 7 sessions), replacing the $1,095 set earlier. Anxiety & Chronic Pain keep today's
  prices (weekly $1,195 for 90 min). Women's plan is ONLY 7 weeks (no every-2-weeks option, nothing shorter). Lalita's idea:
  FINAL (Lalita, Dec 23): single session $295 (90 min); 7-week plan = 7 sessions $1,750 (no extra steams). The $295 covers the
  functional health recommendations too (they aren't priced separately anywhere).
  Value line (approved Dec 23): after the consultation the team may say every session includes functional health recommendations,
  and a Functional Health Coaching session alone is $185 in GHL (first time $92.50). Women's plan session = vaginal steam + warm
  abdominal ("womb") massage + nervous system regulation + functional health recommendations, all included (Lalita likes it).
- Membership pause (Dec 22, 2026): a member asked to pause all of January; Georgina paused it until Jan 15.
  UPDATE Dec 24: the member asked to pause all of January; Georgina extended the pause through Jan 31 and will check in near the end of January. Email sent to Georgina
  Dec 22 to tell the client, ask if Jan 15 works, and offer to extend the pause (e.g. the whole month).
- Couples booking 12/22 (tracker row 438): the $75 deposit was charged on top of the full price. Email sent to Georgina Dec 22 to
  double-check, refund the $75 and call/email the client (DND on texts). Once refunded, note it in col T (M stays $290).
  DONE Dec 23 (Lalita): refunded; noted in col T.
- Mother & daughter couples 12/22 (tracker rows 417–418): $50 of the visit payment is the tip ($25 each, Lalita), so the service
  looks $50 short of $250 (therapist charged one service at checkout). Combined email "Refund and tip: two separate cases" sent to
  Georgina Dec 22: check, call the client, then charge the $50 to the card on file.
  RESOLVED Dec 23 (Lalita): the $50 couldn't be charged, so the 2 services count as $200 ($100 each) + $50 tip ($25 each).
- PAYROLL TIMING RULE (Lalita, Dec 22, 2026): a therapist is paid for an appointment on the day it was DONE, not the day it was
  booked. Col A = lead/booking date, col D = appointment date; payroll keys off D, so always put the real appointment date in D
  (future bookings show in the cycle that holds D). Deposits collected at booking go in M but don't move the therapist's pay date.
- Future bookings with NO deposit (not charged yet) are NOT added ahead of time (Lalita, Dec 24): add them on the day of the
  appointment, e.g. repeat/payroll-only bookings (Rick Obray + guest 12/26 rows removed). A NEW lead who books with no deposit
  still gets their lead row on the lead date (therapist blank until done). ABSOLUTE RULE, NEVER CHANGE IT (Lalita, Dec 25). PAYROLL = DONE ONLY (Lalita, Dec 25, replaces "deposit
  bookings keep the therapist in N"): a booked service shows on the lead side only (D, K, M deposit, O, P) with N (therapist) BLANK;
  fill N on the day the service is actually done, so it only reaches payroll then. Note the booked therapist in T.
  This holds even with a deposit or full prepayment: the therapist hasn't done the work yet. Done Dec 25: N cleared on the 31 future rows,
  T says "Booked with <therapist>; therapist goes in N once the service is done." The daily tracker fills N for that day's completed visits.
  STOP replies: GHL sets SMS/RCS DND "permanent / STOP_KEYWORD" per channel (contact dnd field stays empty); email still allowed.
- Dec 25 tracker written (Lalita OK, Dec 25): rows 526–540 + Lori's 12/24 row updated. OPEN QUESTIONS (2 answered Dec 25, see below): who the massage intake 12/25 7:15 PM with no appointment belongs to;
  whether the 12/26 9 AM row should carry the intake-form name. STOP replies to the Christmas text: open spa cards go to Lost & Can't Contact
  (Lalita, Dec 25); payment-workflow cards (won) are left as they are.
- Dec 20–Jan 2 cycle checked against the GHL calendar through Dec 25 (Lalita asked, Dec 25): all done visits match the Payslip.
  GHL CALENDAR RULE (Lalita, Dec 25): every "confirmed" appointment whose time has passed = the client SHOWED. No-shows and cancellations
  are DELETED from the GHL calendar, so a past confirmed appointment counts as done (fill N), and a booking missing from the calendar
  was not done. Check the 12/26 calendar against the sheet on the 12/26 run
  (one therapist differs, and a few bookings aren't on the sheet yet).
  Answered Dec 25: ClassPass 90 min Deep Recovery Anti-inflammatory = $117 (row 530). The 12/26 9 AM booking came in under one name, but the
  client is the person on the intake form (row renamed). The 12/25 7:15 PM massage intake (no appointment): Lalita thinks it's someone coming Monday 12/28 for the body sculpting
  consultation; the form says she's coming with her mom for her mom's birthday, so most likely the guest on the 12/28–12/29 two-person
  booking (rows 508/510/512). Lalita said leave the rows as is (Dec 25): no rename.
- December gift cards (pulled Dec 26): 41 buyers, 45 cards, $8,500 (Dec 1–26). 4 payment-link sales were missing from the tracker (late-night
  sales after the 8 PM run, plus one from Dec 4) and were added Dec 26 (rows 541–544, Lalita OK). Lalita's own $0 gift card links = tests, skip.
  Gift card SOURCE gap: gift card payment links carry no UTM/attribution into GHL and the Meta pixel records 0 purchases, so online buyers
  can't be tied to Facebook. FB gift card ad ("Static | a | Gift Cards | Website | 12-14-2026 - Copy") actually spent Dec 19–26: $158.56,
  176 link clicks. Russel (ads; GHL user email russelmedia28@gmail.com) is the person for ad tracking: email "Gift card list for December"
  with the PDF drafted Dec 26, asking him to pass UTM + pixel purchase into GHL. SENT Dec 26 (no dollar amounts except ad spend). Waiting on his answer.
  TRACKING SPECIALIST = Kayium (spell it "Kayium" in emails, Lalita Dec 26; GHL user "Kayium Consults", email = his GHL user email), Lalita Dec 26. Lead-source tracking
  (UTMs, forms dropping attribution, Meta to GHL lead sync, call tracking) goes to him; Russel = ads. Dec 26: email draft asking him to fix
  the tracking gaps (home page massage form shows "Direct", UTMs on all links, Meta vs GHL lead form gap, gift card source/pixel,
  "How did you hear about us?" field, website call-tracking number). Shown to Lalita, NOT sent.
  Lalita (Dec 26): drop the "How did you hear about us?" question; keep the call-tracking idea = separate numbers for the website and
  the Google Business Profile, to tell those calls apart.
  WEBINAR ADS = Joe from Wojo Media (Lalita, Dec 26): the webinar Meta-vs-GHL lead gap (156 vs 124) goes to Joe, not Kayium.
  Kayium keeps only the lymphatic lead form gap. Email to Joe comes after the Kayium one. Joe's email = joe@thewojomedia.com (Lalita, Dec 26). Email "Webinar leads missing in GHL" SENT to Joe Dec 26; waiting on his answer.
  UTMs: Lalita will add the tracking tags herself (Dec 26, to save the specialist's cost). How-to + ready links: `operations/utm-links.md`.
  Drop the UTM point from Kayium's email.
  Russel manages the spa's Instagram, Facebook, YouTube and TikTok (Lalita, Dec 26): he swaps those links. Google listing is already
  tagged. Lalita tags Kit email links herself. Emails go one at a time (Lalita, Dec 26).
  Email "New links for our social media profiles" (IG, FB, YouTube, TikTok tagged links + tag every future link) SENT to Russel Dec 26.
  Waiting on his confirmation. Kayium email: Lalita sent it herself via WhatsApp (Dec 26), with the 4 points (home page form, lymphatic
  lead form gap, gift cards, call tracking). Next: email to Joe (Wojo Media) about the webinar lead gap. Joe's email address not found
  in Gmail; GHL has a user "Admin Wojo" (admin@thewojomedia.com).
  SHARING NUMBERS (Lalita, Dec 26): don't show revenue / dollar amounts to team or contractors unless their work needs it (people see
  raw revenue, not her expenses). Reports for Russel/team: counts + sources only; ad spend is OK (it's his). Owner-only: revenue totals.
- 12/26 tracker WRITTEN (Lalita OK, Dec 26): 7 row updates + new rows 547–569 (last used row 569).
  The 3 overpayments ARE tips (Lalita, Dec 26): moved to col S, M = service price. The same-day 6:45 PM visit was paid in full at checkout (found Dec 26).
  The 2nd 90 min visit was a family member; Lalita charged the card on 12/27 (row 569 M filled). 12/26 had 2 CASH payments (noted in T).
  HOW TO SPOT PAYMENT TYPE in GHL transactions (Dec 26): paymentProviderType "manual" = CASH (recorded by hand), "authorize-net" = card,
  "gift_card" = paid with a gift card (money already counted when the gift card was sold). Note cash / gift card in col T. The $40 at a membership visit is a tip (Lalita confirmed).
- DECEMBER TAB IS FULL (seen Dec 28): lead rows end at row 618; row 619 starts the "THE BODY TEMPLE SPA — DECEMBER 2026" summary,
  whose formulas count $A$40:$A$618. To add rows, INSERT rows above row 618 (inside the range) so the formulas grow with them;
  never write into the summary rows. 12/28 tracker WRITTEN (Lalita OK, Dec 28): 13 rows inserted, lead rows now end at 631 (summary
  starts 632, formulas now $A$40:$A$631); 20 row updates. A brow wax done 12/28 has NO payment yet (to be charged; noted in T).
  A phone lead who booked 12/3 for 2 family members was missing: lead row (A = 12/03) + 2 payroll-only rows; balance charged 12/29. Lead source check: a form on /firsttimespecial or the couples page chat widget with gclid / utm_campaign
  22788976700 = Google Ads (Massage campaign), not "Website".
- 12/27–12/29 tracker WRITTEN (Lalita OK, Dec 30): 22 rows inserted (lead rows now end at 653, summary starts 654) + updates
  (therapists in N for done visits, tips, webinar col L from GHL "attended 12/27" tags). Answers (Lalita, Dec 30): a tip on a
  multi-person booking is split evenly across the visit rows; a ClassPass client's extra GHL payment can be an upgrade + tip;
  a 3-person party's extra = tip split 3 ways. Nick Mann (called 12/29) is an esthetician, not a lead. Travis's extra $25 on 12/27
  = tip for Marty (written Dec 30). Leah's $165 (12/27) = her 12/27 visit $155 + $10 tip (moved to her
  12/27 row; 1/4 rebooking row has no payment yet). A payment right after a visit is for that visit, even if the rebooking was made then.
  A booking can come in under another person's contact/phone (e.g. a husband calls, the wife fills the intake form): name the row
  after the client, "(booked by …)".
- TRACKER STARTS AT THE DEC 6–19 CYCLE (Lalita, Dec 30): the Nov 22–Dec 5 cycle wasn't done on this sheet and doesn't matter;
  don't add Dec 1–5 visits. Checks of GHL vs the sheet cover Dec 6 onward (last cycle + current cycle).
  GHL vs sheet check (Dec 30): `/tmp` scripts not kept; method = /calendars/events by userId in 5-day chunks, match date + name,
  check N filled and same therapist. Dec 6–29 clean except one 12/19 lash lift with no row/payment (asked Lalita).
- UPGRADES (Lalita, Dec 30): read the booking's order items in GHL (/payments/orders/{entityId}); add-ons and upgrades are
  listed there (e.g. a 15 min scalp massage upgrade $45). daily_tracker.py now prints them as "items:". Checked all Dec 6–30
  booking orders on Dec 30: only one upgrade was missing (fixed). A Brazilian wax is $50 in GHL ($55 on the sheet's list).
- 12/30 tracker WRITTEN (Lalita OK, Dec 30): 13 rows inserted (lead rows now end at 666, summary starts 667) + done visits.
  A free lash lift (12/19, done by Lalita) was added as a payroll-only row at $0 (Lalita: it was free).
  DEC 1–5 (Lalita, Dec 30, changed her mind): DO add the Dec 1–5 business to the December tab so the month's numbers are right,
  but NOT for payroll (that cycle was already paid): leave N blank and put the therapist in T.
- DECEMBER NUMBERS REFRESHED (Lalita asked, Dec 30): Marketing ROI spend now through 12/30 from Windsor (B3, D6–D13, raw table
  rows 25–36; impressions/clicks there are still through 12/27). Repeat Clients tab rewritten for Dec 1–30 (119 clients, 43 repeat;
  interviews dropped, Sharon + Julina kept by hand, 12/31 bookings left out). Dashboard reads everything live.
- UNPAID BUT DONE (Lalita, Dec 30): if the service was done and the client never paid, leave M blank but keep the therapist in N
  with the price in P: the therapist still gets paid (e.g. a 12/28 brow wax with Kira).
- GHL vs SHEET CHECK Dec 30 (after the Dec 1–5 backfill): Dec 1–30 all match (only interviews/meetings, guests booked under another
  name, Mabry's non-GHL visits and a free consultation show up as differences).
- DEC 1–5 BACKFILL WRITTEN (Lalita OK, Dec 31): 49 rows inserted (lead rows now end at 715, summary starts 716): 29 done-visit rows
  (N blank, "Done by <therapist> (Nov 22–Dec 5 cycle, already paid; numbers only, not payroll)" in T; A filled only for people who
  first came in Dec 1–5) + 20 lead rows (12 forms not booked, 8 missed calls). Answers (Lalita, Dec 31): $0 "100 min" bookings for
  job candidates are interviews, not visits; a Swedish membership visit counts $140; a ClassPass booking counts at the price of the
  service it was booked as (calendar service name), e.g. 90 min Deep Recovery CP = $117 even if the order product says First-Time
  Special $99; overpayments on these visits were tips. When a client's payments cover 2 visits, total paid − both service prices = tip.
- PAYROLL DATA MIRROR BUG, FIXED Dec 30, 2026 (Lalita: a therapist's payslip was short): 'Payroll Data' mirrors each month tab ROW BY
  ROW with fixed formulas (December block = PD rows 6375+, PD row r = December row r-6335). The block only reached December row 612,
  so every row inserted after Dec 28 (rows 613+) was missing from the payslips. Fix: inserted PD rows and re-copied the block's first
  row down, so the December block now covers December rows 40-1101 (PD 6375-7436); fixed the 'January 2027' block's first running #
  (col L) to continue from L7436. RULE: after INSERTING rows in a month tab, re-copy that month's first Payroll Data row down its whole
  block (copyPaste PASTE_FORMULA), then check the Payslip count against GHL.
- 12/30 closing written (Lalita OK, Dec 30): 2 evening visits done + tips, 4 new rows (couples booking for 12/31, a FB lead, a missed
  call). Lead rows now end at 719, summary starts 720.
- 2026 FULL-YEAR REBUILD (Lalita, Dec 30; continue Dec 31): redo every 2026 month tab against GHL + ad/listing data. Plan and
  first counts: `operations/year-2026-rebuild-plan.md` (Jan–Aug tabs empty; Sep–Nov far below GHL). Past months = numbers only, no payroll.
- QuickBooks (checked Dec 28): books are categorized through November 2026; December has no posted activity yet.
- Dec 6–19 payslips: all 5 sent Dec 25 (Mabry 6 AM ET via schedule; Malynda, Marty, Elvira, Adam later that day).
- Kira (Kira Thomas in GHL) is a new esthetician (lashes, waxing); her rate is on the Staff tab (Lalita, Dec 23, 2026).
- A future appointment that hasn't been charged yet (e.g. a PMU perfecting session) goes on the tracker with the therapist (N)
  left blank, so it isn't on payroll until it's done/charged (Lalita, Dec 23, 2026).
- If a client is charged twice by mistake and the extra is kept as credit on their account, M shows the full amount
  collected and T says how much is account credit (Lalita, Dec 23, 2026).
- GHL internal prices (Dec 23, 2026): 60 min Lymphatic Complete Detox = $155 (not on the website; CP $84); 90 min = $190.
  Consultation for Body Sculpting = $20 unless Georgina says otherwise (Lalita). Both added to the Price List tab.
- No-show that was still paid (e.g. ClassPass pays for a no-show): E = "No-show", M = amount collected, therapist (N) left
  blank, so it counts as revenue but nobody is paid for it (Lalita, Dec 23, 2026).
- ClassPass prices: when the Price List CP column is blank, use the GHL product named "<service> - CP" (Lalita, Dec 23, 2026).
  CP is usually 60% of the regular price. Reiki CP added Dec 23: 30 min $39, 60 min $81, 90 min $99, Ancestral Healing $333.
- Beth Sanders' Luminous Facial Lift on 12/22 was done by Lalita (GHL therapist is right; sheet said Marty).
- Membership setup fee is $50, charged with the first membership visit. It is NOT a tip (Lalita, Dec 21, 2026).
- Membership visits (90 min Deep Recovery) count as $165 service on payroll; the membership itself is billed
  separately as a subscription. Extra money paid at the visit is a tip.
- Prepaid packages: value each session at the package's discounted per-session price (e.g. 15% off $199 = $169.15).
- ClassPass tips show up as separate GHL transactions close to the appointment, not on the booking.
- GHL orders show tips in amountSummary.tip; invoices often have a "Tip <therapist>" line.
- Payslip detailed breakdown is sorted by appointment date (changed Dec 20, 2026).
- Add-ons pay commission only (therapist's % of the add-on price), never the full add-on price (Lalita, Dec 21, 2026).
  Payslip summary and All Therapists table show Service commission / Add-on commission / Total commission (not price totals).
- Payslip emails (each cycle): one PDF per therapist (summary + appointments), sent from Lalita's spa Gmail,
  subject "Payslip", body like "Hey <name>, here is your detailed breakdown of this cycle's paycheck. Let me know if
  you see any discrepancies or errors." with her Gmail signature. Therapist emails = their GHL user emails
  (Mabry isn't a GHL user; use the address Lalita has sent her payslips to before). Show drafts first.
  Elvira's GHL user email is the right one for her payslips (confirmed Dec 21, 2026).
  Timing: send payslips Friday early morning (6 AM ET) on payday; Thursday is OK too (Lalita, Dec 21, 2026).
- Pay cycles are 2 weeks, Sun–Sat (e.g. Dec 6–19, 2026; next Dec 20–Jan 2, 2027). Cycle list lives on the Staff tab (E2:G53, Jan 2026–Jan 2028).
  Payslip pay-cycle dropdown reads Staff col J (auto list: last cycle + upcoming ones), so it starts at the current cycle (Dec 21, 2026).
  Payday is the Friday after the cycle ends (Dec 6–19 paid Dec 25). Payday is not shown on the sheet or slips.
- Couples bookings in GHL sit under one contact, so the second guest's name differs from the sheet.
- Mabry's lash/esthetics appointments aren't in GHL (her calendar is inactive); keep them on the sheet as is.
- Daily lead tracker update (Dec 20, 2026): log EVERY lead that came in that day, booked or not, with its source,
  not just booked appointments. Sources to check in GHL: new contacts, opportunities created (Facebook lead form,
  service_booking, Webinar Form), inbound calls/texts/Facebook messages, website intake forms.
  Fill I/J/K from the conversation; leave L ("why not booked") for the team. Show Lalita the plan before writing.
- Lead source & service (Lalita, Dec 20, 2026): work out where each lead came from and what service they want from
  (1) the contact's service tags, (2) the lead form name, (3) the pipeline/stage the opportunity was added to.
  If none of those say, use the channel as the source (e.g. "Call", "Chat Widget") and read the conversation
  to find the service they wanted.
- Lead tracker goal (Lalita, Dec 20, 2026): know, for EVERY offer (spa services AND programs like the acne/skin
  "Gut-Skin" webinar, Feminine Gut / 7-Day Reset, lymphatic training, events), where each lead came from,
  what service/offer they wanted, whether they bought, what they bought, or why not. Purpose: see what marketing
  spend brings in (leads, conversions) and what needs fixing. Acne/skin webinar leads (Webinar Form | Wojo,
  tag webinar_opt) DO go on the tracker. "Google Business Profile" = came from the free Google listing/Maps
  (utm gmb-listing), separate from paid Google Ads.
  Lalita (Dec 20): "Website" leads are most likely from the Google listing too. Use "Google Business Profile" when
  the form link shows utm gmb-listing; untracked website leads stay "Website" (likely Google listing).
- Leads who only call or text the spa number get a bare GHL contact (tag "name via lookup", no source, no opportunity),
  so they never show on a pipeline. Add them by hand (Lalita, Dec 21, 2026). Massage Therapy Pipeline id
  HScZdy0ksBVwO2rvnH7Q; stages: New Lead 1cca4b06-5e45-4fa4-85d9-281c16e23b9b, Didn't respond 5f77ee37-44a1-4e13-9e50-badbd2b5146c,
  Responded but need follow up 6f3b931c-c6ad-43b1-9c57-2860346ca7a3, New Booking c438b567-86ee-4f0b-81e0-a65cb1cbc6d3,
  Lost & Cant Contact c93535ee-5c17-446b-805f-cf35fadd535c. Create: POST /opportunities/ {locationId,pipelineId,
  pipelineStageId,contactId,name,status:"open",source}. Suggested fix: a GHL workflow that adds new call/text contacts
  to the pipeline automatically (must be built in the dashboard).
- GHL pipelines map to offers (e.g. "Lymphatic lead form meta ads", "Lash Services", "Wojo Webinar Pipeline",
  "GLP & Hormone Gut Audit", "7 Day - GLP1 & Hormone Reset Program", "Lymphatic drainage training program",
  "Acne Treatments", "Body Contouring services", "Cacao Ceremony", "Deep Recovery Retreat").
- December tab col U = "Offer / Campaign" (added Dec 21, 2026): the form/pipeline/ad a lead came through, e.g.
  "Gut-Skin Webinar (Wojo) – Facebook ad", "Lymphatic lead form meta ads (12-16-2026)", "Google Ads – Lash Services form",
  "Home page form – Google listing", "Online booking calendar", "Phone call". Webinar leads: G "Gut-Skin Connection Webinar",
  H "Acne & Skin Program", F Facebook. Col L can be filled when the reason is a fact in GHL ("Opted out (DND)",
  "Did not attend webinar", "Attended webinar, no purchase yet"); otherwise leave L for the team.
- Lalita's own massages (booked under her contact with a therapist): payroll-only row (col A blank, not a lead),
  therapist gets commission on the price-list amount; no charge (Lalita, Dec 21, 2026).
- Gift bookings (someone books and pays for another person): log on the lead date of the person who called, name column
  "<recipient> (booked & paid by <buyer>)", note "Gift ... Already paid", and add a GHL appointment note saying it is
  already paid so the recipient is not charged (Lalita, Dec 21, 2026).
- Repeat sign-ups (Lalita, Dec 21, 2026): count each person ONCE, on their first sign-up date. If they first came in this
  month, keep one row with col A = first date and note the later sign-up in col T (no new row). If they were already a
  contact before this month, log col B = "Repeat Sign-up" (daily stats and Marketing ROI skip it).
- Couples / two-person bookings: one row per person, each with its own therapist; tips paid together are split evenly
  per therapist. Payment by gift card counts as collected (M); anything over the price is a tip (Dec 21, 2026).
- Leads who book by replying to a text campaign: F "Other", U names the campaign (e.g. "Christmas gift text (12/21)").
  Old contacts who book for the first time count as "New Client". Replies to a text campaign go on the tracker ONLY
  if they buy or book (Lalita, Dec 21, 2026). Chat widget leads: F "Website", U "Chat widget".
- Lead dates use Eastern time (GHL timestamps are UTC). Team test submissions (e.g. Russel's own FB lead) are skipped.
- Ad spend: no Google Ads / Meta Ads connector yet. Options suggested Dec 21: Adspirer Marketing Analytics (read-only),
  Windsor.ai, Supermetrics (all cover Google + Meta). Lalita chose **Windsor.ai** (Dec 21, 2026); use it for ad spend
  (Google Ads, Meta Ads, Google Business Profile) once connected.
  Connected Dec 21, 2026. Windsor accounts: facebook 8313906198733091, google_ads 191-720-5815,
  google_my_business locations/3817468812296675208, instagram iam.lalita.sundari.
  Campaign names: Meta "Leads - Webinar - Wojo - 28/10/26", "Static | CBO | Lymphatic | Messaging | 12-07-2026",
  "Static | CBO | Lymphatic | Lead form | 12-16-2026", "Static | a | Gift Cards | Website | 12-14-2026 - Copy";
  Google "Massage & Spa - Leads - Athens GA" (22788976700), "Lymphatic Massage" (23443797556),
  "Body Contouring" (23999231405), "Esthetics Services" (24160306070), "Reiki Therapist", "Brand Campaing".
  GHL form links carry utm_campaign = Google campaign id, so leads can be matched to campaigns.
- **Marketing ROI tab** (built Dec 21, 2026; sheetId 1696944352): rows 6–21 = channel/offer, col B = Source match
  (December col F), col C = regex on Category (col H), col D = ad spend (typed in from Windsor.ai; B3 = "spend through"
  date), E–K = live formulas from the December tab (leads, booked, booking rate, revenue = P else M + R of booked rows,
  cost per lead, cost per booking, ROAS). Row 22 TOTAL. Rows 25–36 = raw Windsor campaign table.
  To refresh: pull spend from Windsor (facebook + google_ads, campaign + spend) and update D6–D13, B3 and rows 27–36.
  Webinar sign-ups for Dec 1–18 were backfilled to December rows 319–415 (one row per person, first sign-up date).
- Truist payroll: therapists are entered as hourly REGULAR hours + "Tips" other compensation.
  Hours = (Total pay - Tips) / hourly rate. Hourly rates live on the Staff tab, col H (added Dec 21, 2026).
  Payslip All Therapists table cols V-Y show Truist rate, TRUIST: Hours, TRUIST: Tips, and a wages check
  (a few cents of rounding difference is normal).
  Staff col I = Type. Employees: hours = commission / rate, tips entered separately in Truist.
  Contractors: hours = (commission + tips) / rate, no separate tips (Lalita, Dec 21, 2026).
- Couples guests: the second guest (or both guests, when someone books for others) often shows up in GHL as a
  new contact with only Massage Intake answers (emergency contact = the booker), created around the visit.
  That is NOT a new lead; it belongs to the booker's couples booking. Use guest names on the two rows if known.
- The Google Sheets connector is connected to thewomenstemplecoaching@gmail.com (same account as
  Drive), reconnected Dec 20, 2026. If it ever says "Spreadsheet not found", it's on the wrong account.

- NUMBERS DASHBOARD (Lalita, Dec 26: wants something visual, the sheet doesn't help her brain): "BTS numbers dashboard"
  https://claude.ai/artifact/TjtceFLYW8dfTzfM1mwc61 (slug d88aa6ee-98aa-48d7-9211-10955674a13e, Data type; page source
  `operations/dashboard/index.html`). Reads LIVE from the sheet (December!A37:U2000 + 'Marketing ROI'!A5:K22) through Google Sheets:
  tiles (leads, booked, booking rate, revenue, ad spend, cost per paid lead), leads/bookings per day, leads by source, revenue by service,
  why not booked, ads table. Private to Lalita (revenue is owner-only). Next month: change the range to the new tab.
  She also wants to try NOTION (connect at https://claude.ai/customize/connectors, then a new session).
  2 tabs (Dec 26): "Leads & ads" (gift cards count as bought; pies of ad spend / leads / revenue per ad channel) and "Money & therapist pay"
  (all money in = col M on every row; therapist commission at Staff tab %, for rows with N + a December appointment date, like the Payslip;
  tips separate; what's left = money in − commission − ad spend, before other costs). Staff!A1:B30 is a 3rd live source.
  3rd tab "Top services" (Lalita, Dec 26): the main service per group by revenue. Service GROUPS (Lalita, Dec 26): Permanent Makeup on its
  own; anything lymphatic (incl. Lymphatic Drainage Sculpting, Luminous Facial Lift) = Lymphatic Manual Drainage; "Body Contouring" and
  "Body Sculpting & Contouring" = ONE group (body sculpting services only); lashes + waxing under Esthetics. Revenue = finished visits at
  service price (P, else M) + add-ons, plus gift cards / deposits / ClassPass at M (col M is often blank on done visits). TIPS are neither
  revenue nor spa cost: shown separately; "Paid to therapists" = commission only, the pay table adds tips for total pay.
  MONEY TAB = MATCHES THE BANK (Lalita, Dec 26): "All money in" = revenue + tips (compare with bank deposits; card fees and ClassPass
  lump-sum payouts make it differ a little). 4 tiles (Lalita, Dec 26): All money in | Paid to therapists (commission + tips in ONE card) | Ad spend | What's left for the spa.
  ADS AUDIT Dec 26 (Lalita: check GHL, not only the sheet): `operations/ads-audit-2026-12.md` = per-ad lead counts from GHL, 14 rows to
  re-source and 31 missing ad leads to add (WAITING for her OK), Dec 1–26 spend from Windsor (ROI tab not updated yet). Done: body
  contouring rows 137/151 → Google Ads, rows 545–546 added. The "Google Ad's - Massage Jun 2026" form sits on the home page with no click
  id: it does NOT prove a Google ad (stays Website).
  Marketing ROI note: the "Facebook – Gift Cards ad" row matches Source "Gift Card", so it credits ALL gift card sales to the ad (wrong).
  DASHBOARD v8 (Lalita asked, Dec 27): leads tile splits service leads vs gift card leads; "Booked or bought" splits services vs gift cards.
  New "What each channel brought in" table is computed IN the dashboard from the rows (every lead in ONE channel: each FB/Google ad from
  F + U + H, free channels GBP / Website / Phone / ClassPass / IG, and the gift card payment link on its own since it can't be tracked);
  spend per ad still comes from the Marketing ROI tab (through 12/20 until she OKs the refresh). The FB gift card ad shows spend only.
  New "Where each service's clients came from" cards (incl. package/repeat visits with no lead row). Luminous Facial Lift + any
  facial = Esthetics (Lalita, Dec 27), not Lymphatic. A gift card counts as bought when M or P has its amount.
  Daniela's arms package was paid 12/1 (3 Sculpted Arms + hair test, see row T): only the session price shows on the tracker.
  ADS AUDIT APPLIED Dec 27 (Lalita OK): 17 rows re-sourced to the ad (F + U, note in T; incl. 3 found under other names: rows 58, 114, 249),
  20 missing ad leads added (rows 570–589; the other 11 were already on the sheet). Marketing ROI spend now through 12/27 (B3, D6–D13,
  raw table rows 25–36; Google Massage row = Massage + Reiki + Brand campaigns; FB Lymphatic = messaging + lead form). Row 9 renamed to say
  it holds ALL gift card sales with the FB gift card ad spend (buyers can't be tied to the ad yet). Last used December row: 589.
  DASHBOARD v9 (Lalita, Dec 27): "What each channel brought in" is GROUPED + COLORED by family, one after the other: Google Ads | Facebook |
  Website & Google listing (Website + Google Business Profile + Walk-in, which she thinks is the Google listing too) | Phone | ClassPass |
  Repeat & package clients (own line: repeat/package visits with no lead row + Repeat Client rows) | Instagram | Gift card link | Other.
  Bold family total line, then each ad/source under it. Google Business Profile = leads through the tagged listing link (utm gmb-listing).
  REPEAT CLIENTS (Lalita, Dec 27): a repeat client = anyone who came in this month AND has been to the spa more than once overall
  (2+ different visit days, ever). Tab "Repeat Clients" (sheetId 1898454355) lists every client with a December visit (name, Repeat / New,
  visits ever, December visits, first + last visit, came before December?), built by `operations/scripts/repeat_clients.py YYYY-MM`
  (re-run and rewrite the tab to refresh; Lalita herself, staff and tests are skipped). Dashboard 4th tab "Repeat clients" reads it live.
  READ VISIT HISTORY WELL (Lalita, Dec 27, after a member showed 3 visits instead of 10): the GHL calendar search by user misses service
  calendars and therapists who left. Always count from each client's /contacts/{id}/appointments (all calendars), and add a 2nd contact
  with the same phone/email. Use the NAME IN THE APPOINTMENT TITLE (a guest can be booked under someone else's contact); leave out
  interviews/meetings (podcast, team meetings, lunches). Cross-check against the tracker's done December visits (therapist in N, not
  Cancelled). Dec 1–27: 99 clients, 37 repeat (33 from before December, 4 new this month who already came back), 62 once.
  Dashboard v10 (Lalita, Dec 27): the channel table's "Repeat & package clients" family now uses the Repeat Clients tab: line
  "Repeat clients (came before December)" = every tracker row (lead row or not) whose client is a repeat client who first came before
  December (name match: first name + another name word), so those visits leave their old channel (e.g. ClassPass regulars). Other
  no-lead-row visits = "Package & other visits (no lead row)". Repeat tab has a "Revenue from repeat clients" tile (Dec 1–27: ~1/3 of
  service revenue).
  ClassPass stays its own channel in the channel table.
  MONEY CHECK (Lalita, Dec 27): GHL dashboard "total revenue" $25.59K = Dec successful GHL payments ($25,590.65 Dec 1–27); the dashboard's
  "All money in" ($25,601) matches it within ~$10. "Revenue from booked leads" ($21.7K) is a different number: only people who came in
  as leads this month (no repeat/package visits, no tips).
  LTV & CAC TAB (Lalita, Dec 27, Hormozi's numbers): dashboard 5th tab "LTV & CAC" reads tab "Client Value" (sheetId 764395168), built by
  `operations/scripts/client_value.py` from ALL GHL payments since Jul 2025 (cohort = month of first payment; avg paid in first
  30/90/180 days/12 months, % came back, visits). LTV = 12-month value of cohorts 13+ months old (~$202); gross margin = (revenue −
  commission) ÷ revenue (~77%, products not included); LTGP = LTV × GM (~$156). Paid CAC = spa ad spend (all ads except the acne webinar)
  ÷ new clients the ads brought (Dec: $3,072 ÷ 14 = ~$219 → LTGP:CAC ~0.7 to 1, goal 3 to 1; first 30 days pays back ~0.5x, goal 1x);
  blended CAC = ÷ all new paying clients (105 → ~$29, 5.3 to 1). Only ~19% of new clients come back for a 2nd visit. Per-ad CAC table;
  the webinar is a different offer (acne program) and isn't compared with spa LTV. Refresh the tab monthly (re-run the script).
  LTV/CAC PLAN (Lalita asked, Dec 27): `operations/ltv-cac-plan.md`. Come-back rate by FIRST visit (1,054 past clients): first-time
  massage special 13%, regular massage 19%, couples 9%, ClassPass 27%, lymphatic 40%, esthetics 15%, body sculpting 10%. Median 27 days to
  the 2nd visit; 74% of those who return do it within 60 days. Plan: rebook at checkout, membership offer at the first visit, packages
  with money up front, day-21 and day-45 coming-back texts, solo offer for couples guests, add-ons; pause or fix Google Body Contouring
  (0 booked) and look at Facebook Lymphatic follow-up (0 booked); target come-back 19% → 35% in 90 days. NOTHING done yet: waiting on Lalita.
  HORMOZI NOTES (Lalita shared 2 transcripts Dec 27, "save it, we continue tomorrow"): `operations/sales-training/hormozi-ltv-pricing-notes.md`
  (LTGP:CAC, 8 ways to raise LTV, CAC front to back, pricing: big head/long tail, monthly vs quarterly vs annual churn, VIP annual).
  CONTINUE Dec 28: go over the LTV/CAC plan + these notes with Lalita.
  EXPENSES / QUICKBOOKS (Lalita, Dec 27): she wants other expenses in the dashboard, automated from QuickBooks (connector works:
  company "Lalita Sundari Enterprises INC"). Example: Athens Scoop marketing $550 paid in December, but it's for results that come in
  JANUARY, so spend must count in the month it works for, not the month it was paid. Proposed: an "Expenses" sheet tab
  (date paid | vendor | amount | QuickBooks category | channel | month(s) it counts for), filled from QuickBooks monthly; the dashboard
  shows cash paid vs expense for the month and puts marketing on the channel in the month it works for. Waiting on her OK.

- YEARLY DASHBOARD (Lalita, Dec 31): "BTS 2026 numbers by month" https://claude.ai/artifact/B1adKPKqdrbxkb3gsTeXaf (slug
  51101c05-2f51-4b3f-bce6-6de6e80feb40, Data type). Page source `operations/dashboard-2026/index.html`; data = 3 attached CSVs
  (monthly, sources, services) built by `operations/dashboard-2026/agg.py` from the GHL year rebuild (`year_month_rows.py` per month)
  + Windsor ad spend / GBP / Search Console / GA4 (`operations/year-2026/`). Spa leads exclude the acne webinar; money in = all GHL
  successful payments incl. tips, minus refunds. Private to Lalita (revenue). To refresh: rerun the pulls + agg.py, upload new CSVs.
  FOCUS (Lalita, Dec 31): for the year's business numbers what matters is the APPOINTMENTS made and the CHANNEL each client came
  from; therapists don't matter for past months. December tab is done/good, don't touch it. Appointments by channel =
  `operations/dashboard-2026/appt_channels.py` (returning clients stay under their first channel; ClassPass by title).

## Google reviews per therapist (Lalita, Dec 31, 2026)

- Pull reviews from Windsor (connector google_my_business, Reviews fields: review_create_time, review_reviewer, review_star_rating,
  review_comment, review_reply_comment). Credit a review to a therapist when the review names them; otherwise match the reviewer to
  their visit on the month tab (therapist in N, or "Done by" in T). Couples/group visits credit every therapist on the booking.
  Reviews written by staff (Kira, Elvira) are counted apart. "Melinda/Malinda" in reviews = Malynda.
- Dec 2026: 23 reviews (all-time 484, average 5.0).
- On the 2026 dashboard (Dec 31): reviews per month, reviews per therapist per month, low reviews list. Built by
  `operations/dashboard-2026/reviews.py` (Jan–Nov auto-matched; December credits checked by hand). Former therapists named in
  2026 reviews: Jasmine, Kaitlyn, Julia, Greg, Teira ("Lolita" = Lalita, "Anne" = Ann).

## Monthly Google review winner ("Review of the Month", Lalita, Dec 31, 2026)

- NAME IN EMAILS (Lalita, Dec 31): call it the "raffle" ("Our December Raffle Winners"), not "Review of the Month". Kit button color = peachy clay orange #D9865E. Email layout: everything CENTERED, no divider lines, no quote bars, no numbered lists (Lalita: they look AI-generated). Sign-off = "With love," + her Custom Esignature block (photo, logo, social icons; copied from the Nov 17, 2026 webinar broadcasts) as an HTML block.
- PRIZE: $170 credit = the REGULAR price of a 90 min Deep Recovery (not the first-time special), usable on any service, plus ONE free
  upgrade of their choice. No cash value, not split across visits.
- CLAIM RULES: post on Instagram, Facebook or TikTok saying they won + sharing their experience, tag @thebodytemplespa (public post),
  send us a screenshot; credit unlocks after the screenshot. Post within 14 days, book within 60 days. They agree to first name + last
  initial in the winners email.
- WHO CAN WIN: 4-5 star Google review that month, paying client (at least one paid visit), not staff/family, not a winner in the last 12 months.
- SCORE (100): total spent 35 | review detail (length, names therapist, says what helped) 25 | number of visits 20 | visited in the last
  3 months 10 | service we want more of (lymphatic, treatment plans, packages) 10. Show Lalita the top 3; she picks.
  Data: reviews from Windsor (google_my_business), spend = GHL successful payments of the contact (+ the booker's when someone else paid),
  visits = /contacts/{id}/appointments (distinct days). Scoring work files: scratchpad raffle/ (client names stay out of the repo).
- December 2026 winner picked by Lalita (Dec 31): the only repeat client in the top 3 (name in scratchpad raffle/README.txt).
- RUNNER-UP PRIZE WINDOW (Lalita, Jan 1, 2027): the free upgrade is added to their account and can be used within 30 days.
  Prize texts stay SHORT (Lalita, Jan 1). Final Dec winners texts written Jan 1 from her dictation (voice typing writes "Lita" = Lalita).
- RUNNER-UP (Lalita, Dec 31): a free upgrade on the next visit + a personal text inviting them back (December: the group booker
  who paid for 3 people). Winner message also apologizes for anything that went wrong (December winner: a last-minute reschedule +
  door screen trouble cost the 5th star).
- EMAIL WORDING (Lalita, Dec 31): don't say "root cause" in client emails; say "we look beyond the symptoms to what your body truly
  needs". Mission line: "to help you heal, recover and feel confident in yourself, so you can impact the world around you in the best
  way possible." Community line: "helps us help our community toward healing, longevity and beauty."
  Dec 31: Kit draft broadcast 27970946 (Happy New Year + December winners), all subscribers, to send Jan 1 6 AM ET (Lalita schedules in Kit).
- Then a Kit blast announcing the winner (Lalita names the campaign; show the draft, send only on "send email").

## Website attribution sheet (Lalita, Dec 31, 2026)

- Sheet "Attribution - thebodytemplespas.com" (ID 1BZUTMOx6sZkZ7WAwNHHYmp0HW3qXGi86aNwZIRJSrls, tab Sheet1), installed late Dec 2026
  (first rows Dec 28). READ ONLY: view the data, never write to it (Lalita). Use it from now on to see each website lead's journey,
  since GHL only says "Website".
- One row per website conversion (ghl_form_submit): contact columns, Conversion Time (UTC), touch_path (JSON list of every visit:
  s=source, m=medium, c=campaign, k=keyword, t=time), ft_* = FIRST touch, lt_* = LAST touch, ads_click_id (gclid/gbraid).
- How to read it: c "gmb-listing" = Google Business Profile; m "cpc" with c 22788976700 = Google Ads Massage, 24160306070 = Esthetics
  (keyword in k); facebook/paid = Facebook ads. Match to GHL/tracker rows by the contact. The first data row is a test entry: skip it.
  SOURCE FIXES APPLIED Dec 31 (Lalita OK): 10 Dec 28-30 rows re-sourced from this sheet (4 Website → Google Ads Massage, 6 →
  Google Business Profile, incl. one first-touch listing / last-touch ad lead). FIRST TOUCH WINS (Lalita confirmed Dec 31: "Google listing").
  Credit the lead source from the FIRST touch, and note the last touch when it differs (e.g. found us on the listing, came back via a Google ad).

## Email marketing (Kit)

- Kit (email marketing) is connected to Claude (Dec 21, 2026); the mcp__Kit__* tools work in new sessions.
- A Kit V4 API key is saved as a network secret for api.kit.com (header X-Kit-Api-Key), so scripts can call
  https://api.kit.com/v4/... directly (bulk download / import). If Lalita replaces the key in Kit, update the
  saved secret in the environment settings too.
- GHL → Kit sync stopped in Aug 2026: ~1,136 GHL contacts with email are missing from Kit (Dec 21 audit).
  Plan: `marketing/kit-sync-plan.md`. Kit sequences: Welcome Sequence (5 emails), Christmas Gift Cards,
  Funtional Black Friday (+ copy), Funtional Medicine Introduction, Functional Health Coaching - 30 days (empty),
  "Wojo Ance-Gut Webinar Attented" / "Did Not Attented" (12 emails each, never used as of Dec 21).
  Never add opted-out, bounced, spam or DND contacts to Kit. Adding people to a sequence sends emails: get approval.
- Import done Dec 21, 2026: all 1,136 added to Kit, tagged "Imported from GHL – Dec 2026" + group tags ("GHL: Spa client
  (booked)", "GHL: Website / Google listing lead", "GHL: Esthetics / body contouring lead", "GHL: Anxiety & depression plan lead",
  "GHL: Google Ads lead", "GHL: Lymphatic", "GHL: Gift card", "GHL: Acne webinar - attended / - did not attend",
  "GHL: Feminine Gut / 7-Day Reset", "GHL: Untagged contact", "GHL: Not booked") + existing service tags (massage therapy,
  lymphatic drainage, esthetics, waxing, permanent makeup, body sculpting).
- **Welcome Sequence rule (Lalita, Dec 21, 2026):** the Welcome Sequence is ONLY for spa-service leads who did NOT book:
  website/Google listing, esthetics, anxiety & depression plan, Google Ads, lymphatic, gift cards. NOT for booked clients,
  NOT for Acne/Gut-Skin webinar or Feminine Gut leads (different offers, not spa services), not for untagged contacts.
  "Not booked" = no appointment in GHL. 322 added on Dec 21.
- Acne webinar facts (Dec 21, 2026): weekly live training Sundays 5 PM EST; sign-up page thebodytemplespas.com/info;
  offer = Feminine Gut Clear Skin Program (personalized, four months, high ticket); CTA = free personalized acne
  consultation at thebodytemplespas.com/heal-acne. GHL's Wojo workflow already sends reminders, the attended →
  free-consultation email and the weekly "You missed it" re-invite. The Kit "Wojo Ance-Gut Webinar Attented / Did Not
  Attented" sequences were Black Friday copies (placeholder subject "ghsfgh"); new drafts in
  `marketing/kit-webinar-sequences.md` (not yet in Kit, awaiting approval).
- Lalita wants a separate nurture sequence per service/problem (Dec 21, 2026), since leads come in with different problems.
- RE-SYNC BEFORE EVERY BLAST (Lalita, Dec 31, 2026): before a Kit campaign, make sure every GHL contact with an email is in Kit with
  its service tags (massage therapy, lymphatic drainage, esthetics, waxing, lash & brow, permanent makeup, body sculpting, treatment
  plans). Dec 31 re-sync: 113 added + ~950 tagged (details in marketing/kit-sync-plan.md). Check no Kit automation is ON before tagging.
- Kit API key can't use /v4/bulk/* endpoints (OAuth only); tag one by one: POST /v4/tags/{tag}/subscribers/{id}.
  Rate limit ~120 requests/min ("Retry later"): pause ~0.5 s between calls.

## Zoom

- Zoom is connected ("Zoom for Claude", Dec 21, 2026): mcp__Zoom_for_Claude__* tools (meeting_create, search_meetings,
  recordings, meeting assets). Use it to create Zoom meetings for the team.
- Google Calendar invites get a Google Meet link added by default; when a meeting is on Zoom, say so in the invite.
- The Zoom link she has used for team meetings is in her Nov 10, 2026 Gmail "October performance meeting"
  (us06web.zoom.us meeting 831 0912 7750).

## Automations

- Esthetics pre-care automations (facials, waxing, lash & brow, chemical peels): `automations/esthetics.md`.
  Instructions written by Mabry (esthetics; has "Mabry's Personal Calendar" in GHL). Screenshots in `automations/screenshots/`.
- GHL calendars: Body Sculpting services, Personalized Acne Consultation, Mabry's Personal Calendar,
  Lalita Sundari's Personal Calendar, Malynda's Practicioner Calendar, Virtual Assistant's Personal Calendar.
- GHL workflows can't be created via API; they're built in the dashboard.

## Front desk daily process (Jan 1, 2027; being written with Lalita)

- Draft: operations/front-desk-daily-process.md (morning check of therapists + rooms + confirmations + cards, then follow-ups).
  GENERAL PROCEDURE (Lalita, Jan 1): the doc is a general business SOP: no dated examples, client names, technical API
  details or "(Lalita, date)" tags in it. History/working notes go in operations/front-desk-process-notes.md; tech in CLAUDE.md.
- Therapist schedule = Google Sheet "Weekly Therapist Schedule" 1y3X0FGG3trNWauK3eAUFVDNrSQfhnYwFiKPI3Qjk1MU (Lalita, Jan 1).
- Rooms (Lalita, Jan 1): Room 1 = couples massage room; Room 2 = individual room, the ONLY esthetics room; body sculpting and
  vaginal steaming = either room; the Office = emergency only (Lalita works there). No intake-form check.
  15 MIN BETWEEN CLIENTS in the same room, always (Lalita, Jan 1). ROOMS CORRECTED (Lalita, Jan 1): ROOM 1 = massages
  (couples or individual), body sculpting, vaginal steaming; ROOM 2 = esthetics: ALL waxing, facials, lashes, permanent makeup.
  ROOM NOTES (Lalita, Jan 1): EVERY appointment gets its room in a GHL appointment note ("ROOM 1" / "ROOM 2 ..."),
  moving forward, to stop misunderstandings when clients arrive. Georgina makes sure it's done; Claude helps add them (she stays aware/checks):
  POST /calendars/appointments/{eventId}/notes {body,userId} (Version 2021-04-15). Pull the day with /calendars/events PER USER
  (the services/bookings list missed 3 bookings on Jan 2).
  ROOM 3 USES (Lalita, Jan 1): Room 3 (the Office) is still emergency-only, but when used it can take massage, lymphatic,
  vaginal steaming, body contouring, functional (longevity) coaching / functional appointments, and ancestral healing.
  FUNCTIONAL LONGEVITY COACHING and ANCESTRAL HEALING = ONLY Room 1 or Room 3, never Room 2 (Lalita, Jan 1, final).
  NEVER ASK CLIENTS WHO AREN'T TOGETHER TO SHARE the couples room (Lalita, Jan 1): if two clients at the same time aren't together, one goes to another room (Room 3 if needed).
  THE OFFICE = ROOM 3 (Lalita, Jan 1): name it Room 3 in notes/emails; still emergency only, ask Lalita first.
  ROOM CHECK (Lalita, Jan 1): check every booking overlapping the new one's WHOLE length; it fits only if nobody ends up in the Office.
  Wax/esthetics bookings show no room in GHL but take Room 2.
- CONFIRMED = paid via the prepay link, in full or a 30% deposit; a card on file alone does NOT count (Lalita, Jan 1).
  Package / membership visits = already paid = confirmed. REPEAT CLIENTS ALSO NEED THE 30% DEPOSIT (Lalita, Jan 1,
  corrected): ONLY packages and memberships skip the deposit/prepay link; everyone else falls under the 8 PM rule. Not confirmed by 8 PM the day before = cancelled (Lalita, Jan 1).
  DEPOSIT TIMING (Lalita, Jan 1, corrected): WHEN BOOKING, the team CHARGES THE CARD ON FILE the 30% deposit right then
  (the prepay link does NOT go out with the booking). The morning check catches bookings with no deposit charged.
  PREPAY LINK only when the card on file doesn't work or there's no card (Lalita, Jan 1).
  GIFT CARD = CONFIRMED (Lalita, Jan 1): a client paying with a gift card needs no deposit.
  GIFT CARD BALANCE (Lalita, Jan 2): when a client pays part of a visit with a gift card (someone else's included), add a GHL
  contact note with the card, what was used (service + tip) and the REMAINING balance for the next visit. A tip paid from the gift
  card still goes in S for the therapist's payroll.
  SAME FOR ANY PREPAID CREDIT (Lalita, Jan 2), e.g. a prepaid couples massage one guest never came to: the money counted on
  the day it was paid (M on that row), so later visits paid from the credit have M blank, P = service price, S = tip, N = therapist,
  T = "paid from <buyer>'s prepaid credit, $X left"; GHL contact note with the remaining balance.
  FAILED MEMBERSHIP CHARGE (Lalita, Jan 2): the front desk CALLS the member to update the card, so they keep their membership
  discount and don't pay the $50 setup fee again if they come back (Lalita asked for an email to Georgina, Jan 2; show first).
- GOAL (Lalita, Jan 1): take decision-making and time OFF Lalita. Georgina decides schedule/room fixes herself; asks Lalita only
  about Lalita's own schedule/appointments she can cover, and before using the Office.
- FOLLOW-UPS (Lalita, Jan 1): Georgina approves each card move. Lalita + Claude work the lead list together first, then hand it to Georgina.
  STAGE 3 NEW (Jan 1, in the team guide): same-day call if no answer by end of day; Q1 day-1 check-in "Hey [Name], I get it,
  life gets busy. I want to make sure I help you. Did you receive my last text?"; Q2 day 2 = recommend one option + yes/no.
  Unconfirmed (link sent, not paid): B2 text + call. The Call Guide "Confirm" step is ONLY for confirming a new booking on the phone.

- Jan 1: email "Tomorrow (Sat, Jan 2): rooms + 4 fixes" SENT to Georgina (hello@, Lalita OK): room rules, Jan 2 rooms, 4 fixes
  (a wax to 11:15, two 3:00 clients: couples room if together else one to Room 3, a 3:30 booking to 4:15 with Adam, the
  90 min First-Time service assigns online bookings to Lalita). Room notes added in GHL to all 12 Jan 2 appointments.

## Front desk booking commission (Dec 31, 2026)

- The scale lives in the Google Doc "Front Desk Commision Structures" (18EGJ4_0_pBXRxBJN5umnSznYZLtB3rjBB9I3rxzlqa4): tiers by monthly
  booking count, with higher tiers only when the show-up rate and performance-score bar in that doc are met. Couples = 2 bookings.
- How to count a scheduler's bookings (Lalita, Dec 31: use SERVICE bookings, not calendar events): GET
  /calendars/services/bookings?locationId=...&startTime=<ms>&endTime=<ms> (Version 2021-04-15, epoch ms, 5-day chunks, no limit param);
  each booking has createdBy.userId, dateAdded, status, services[] (one per service; serviceAddOns[] per service). Count bookings whose
  createdBy.userId is that team member and dateAdded is in the month (any appointment date); leave out staff/owner bookings. Couples
  come in as 2 bookings. Add-ons are NOT bookings: count them separately (an older June payroll workbook gives +$0.10 per add-on for
  the scheduler tiers; the Front Desk doc itself doesn't mention add-ons, so confirm with Lalita). Cancelled/no-show appointments are deleted from the GHL calendar, so the
  show-up rate can't be measured from GHL alone (a no-show/cancel log is needed).
  RULE (Lalita, Dec 31): commission is calculated ONLY on the bookings still in GHL; cancelled and missed (no-show) bookings are
  deleted from GHL and don't count.
  PERFORMANCE SCORE METHOD (Lalita, Dec 31): she rates each item of the doc's 5 categories 0-4 (never → always, halves OK);
  category score = average ÷ 4 × the category's points; total out of 100 (85+ needed). December scoring done with Lalita (Dec 31).
  Monthly feedback reports for the front desk are written as Claude Docs (first one Dec 31, 2026).
  SELF-EVALUATION (Lalita, Dec 31): the front desk sends a monthly self-evaluation (0-4 on every item + 2-3 things to improve) the
  day before the last day of the month (30th in 31-day months, 29th in 30-day months, 27th in a 28-day February). Operations also
  covers coordinating with the therapists. Commission PDF (new rules from Jan 2027) built Dec 31.
  Dec 31: email "Your December performance report and commission" SENT to the front desk (hello@) with 2 PDFs: her December report
  and "Front Desk Commission Structure 2027". The Front Desk Google Doc itself still needs the 2027 rules (no Docs editor connector).
  HIGH-TICKET COMMISSION (Lalita, Dec 31, DRAFT, to add to the Front Desk doc): body sculpting and permanent makeup bookings of
  $315+ earn $10; over $700 $20; over $1,000 $35; over $1,500 a flat amount (Lalita: "like $50", instead of 10%). These don't count
  toward the per-booking tiers; same quality rule (85 score + 80% show-up). Missing the rule = $1.50 per high-ticket appointment
  instead (Lalita, Dec 31). Packages count: the commission is on the package purchase. Appointments that use a package or membership (sessions
  already paid for) earn NO booking commission at all ($0.50/$1.00/$1.50); only the package/membership sale itself counts (Lalita, Dec 31).
  ANY PACKAGE (Lalita, Dec 31): the high-ticket commission covers ANY package sale of $315+ (lymphatic packages too, not only body
  sculpting / PMU); visits that use any package or membership earn nothing. Still to write into the Front Desk Google Doc
  (no Google Docs editor connector in this session).
  "Revenue protection awareness" (Lalita, Dec 31) = SELF-RELIANCE: the front desk finds and solves money at risk herself, the same
  day, without asking or telling Lalita: unpaid done visits (charge the card on file), double charges / deposit on top of full price,
  missing or failed cards, unanswered leads, cancellations (fill the spot, offer a new date). Asking Lalita to solve it doesn't score.
