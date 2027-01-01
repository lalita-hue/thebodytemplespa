---
name: daily-tracker
description: Daily lead & payroll tracker update for The Body Temple Spa. Pulls one day's leads, bookings, payments, tips and missed calls from GHL, proposes rows for the month tab of the payroll tracker sheet, and writes them only after Lalita or Georgina approves. Use when Lalita or Georgina says "daily tracker", "lead tracker", "update the tracker", "do yesterday's tracker", or types /daily-tracker [YYYY-MM-DD | yesterday].
---

# Daily tracker

The sheet, its tabs and every tracker rule are in CLAUDE.md under "Google Sheets". Read that section first; it wins over
anything below.

## Steps
0. WHO IS RUNNING IT: Georgina runs it every morning for the DAY BEFORE (Lalita, Jan 1, 2027). Georgina may approve the
   WHOLE plan herself (Lalita, Jan 1: "Everything"). Lalita can still run it too. Write the plan in plain words, short lines,
   full client names; no sheet jargon beyond the column letter + what it means (e.g. "N (therapist)").
1. Date = the argument ("yesterday" = the day before, Eastern); with no argument: yesterday when run before 6 PM ET,
   else today (Eastern). Run `python3 operations/scripts/daily_tracker.py <date>` and save the output in
   the scratchpad. It lists new contacts, opportunities created, appointments that day or booked that day, payments (with tips)
   and inbound conversations.
2. Read the month tab (col C names, col D dates) to find the last used row and the rows that already exist for these people
   (bookings made on earlier days, couples guests, earlier lead rows). Count each person once.
3. Build the plan in three groups:
   - **Updates to existing rows:** money collected at the visit (M = total incl. deposit), tips (S), the therapist who really
     did it (GHL calendar), status (E: Cancelled / No-show / Rescheduled), appointment date (D), facts for col L (DND etc.).
   - **New rows:** bookings and payments (gift cards, ClassPass), then leads not booked (webinar, Facebook lead forms,
     Google Ads forms, website and treatment-plan forms, texts, calls), then payroll-only rows (col A blank: package or
     membership visits, a 2nd service or 2nd guest of a booking, the owner's own massages).
   - **Questions:** manual payments with no item, overpayments, missing therapist or price. Say which ones only Lalita can answer.
3b. SHOW THE PLAN IN THIS ORDER (Lalita, Jan 1, 2027), each person on one line with full name:
   1. Appointments DONE yesterday: service, therapist (N), price, add-ons, tip, how they paid.
   2. Appointments NOT done: cancelled, no-show, rescheduled (gone from the GHL calendar), booked but not on the sheet.
   3. New BOOKINGS made yesterday (any appointment date) WITH THEIR SOURCE (where the client came from + offer/campaign).
   4. New LEADS not booked, with their source and service wanted.
   5. Other money: gift cards, packages, memberships, ClassPass.
   6. Questions (say which are for Lalita).
   MISMATCHES = ASK GEORGINA FIRST (Lalita, Jan 1): anything that doesn't match (GHL calendar vs sheet, therapist, price vs Price
   List, payment vs service, a name that differs, a booking with no payment, money with no booking) goes to Georgina as a short
   clarifying question before writing. Only what she can't answer goes to Lalita (the "WAITING ON LALITA" email).
4. Show the plan and wait for "yes" before writing (from Lalita or Georgina). Then write with Google Sheets update_values,
   re-sync Payroll Data if rows were inserted, and list the rows written.
4a. ALWAYS DOUBLE-CHECK (Lalita, Jan 1): before showing the plan, check every row against GHL a 2nd time (calendar, payments,
   invoices + order items, conversations). After writing, READ THE ROWS BACK from the sheet and compare them with the plan
   (right row, name, D, N, M, P, R, S), confirm the Payroll Data mirror covers them, and that yesterday's done visits on the
   sheet = the confirmed appointments on the GHL calendar. Tell Georgina "Double-check done: all match" or list what differs.
4b. QUESTIONS FOR LALITA (when Georgina runs it): write everything else, leave the unclear cells blank with T starting
   "WAITING ON LALITA: <question>", then write ONE short email FROM hello@thebodytemplespas.com TO lalita@thebodytemplespas.com (Georgina sends it
   from the hello@ inbox; via GHL only if she asks), subject "Tracker questions for <date>", one line per question (client name, what happened, what we need to know). Show it to
   Georgina; she says "send". No email when there are no questions. When Lalita answers, fill the cells and clear the note.
5. Save any new rule she gives to CLAUDE.md, commit and push.

## Key rules (summary)
- Col A = the Eastern date the lead came in. Col D = the day the service is DONE: therapists are paid on D, never on the
  booking date. Deposits go in M when paid.
- ABSOLUTE RULE (Lalita, Dec 25, 2026; never change it): a booking that isn't done yet NEVER gets a therapist in N, even with a
  deposit or full prepayment. Fill D, K, M, O, P and note "Booked with <therapist>" in T. On the appointment day, once the visit
  is done (GHL shows it showed/paid), put the therapist in N; that is the only way it reaches payroll. Cancelled / no-show: N stays blank.
- LATE SALES: a morning run for yesterday already sees the whole day. Only a same-day evening run misses what comes in later:
  then the next run also pulls that day again and adds anything not on the sheet yet (gift cards especially; 4 were missed in Dec).
- Every daily run: check rows whose D = that day and N is blank, and propose filling N for the visits that were done.
  "Done" = the appointment is still on the GHL calendar as confirmed (or showed) after its time: the team DELETES no-shows and
  cancellations from the calendar (Lalita, Dec 25). Booked on the sheet but gone from the calendar = ask Lalita (likely cancelled/no-show).
- Tips come from the GHL order tip, invoice "Tip" lines, or separate ClassPass tip invoices. An overpayment with no clear
  reason is NOT a tip until Lalita confirms; note it in col T.
- Couples: one row per person with their own therapist; tips split evenly.
- Missed calls go on as leads with L = "Missed call" (named callers and unknown numbers). Callers who said what they wanted
  get the service in G. Skip vendors, staff, ClassPass system numbers, existing clients' guests and test contacts.
- Text-campaign replies only if they book or buy.
- Col U = offer/campaign (form, pipeline, ad, "Phone call", "Text message", "Online booking calendar", "ClassPass", ...).
- Leave col L for the team unless the reason is a fact in GHL.

## Upgrades and add-ons: ALWAYS read them (Lalita, Dec 30, 2026)
Every payment line in the script's output may have an `items:` line (the booking's order in GHL). Any item after the main
service is an upgrade or add-on (e.g. "Scalp Massage Upgrade - 15 min $45", "Hot Stones Upgrade $15"): put it in Q (name)
and R (price). Never call money over the service price "extra" or a tip before checking the items. Invoices from the
calendar checkout can also carry add-on lines.


## After inserting rows: re-sync Payroll Data (Dec 30, 2026)
'Payroll Data' mirrors the month tab row by row. Inserted month rows are NOT mirrored. After any insert, re-copy the month block's
first Payroll Data row down the whole block (copyPaste PASTE_FORMULA) and confirm the Payslip appointment count matches GHL.
December block: PD rows 6375-7436 = December rows 40-1101.

## Invoices: read the title and notes (Lalita, Dec 31, 2026)
A payment from an invoice ("invoice:New invoice") can be a tip, an add-on or a balance. Open the invoice in GHL and read its title,
notes and line items before deciding; an invoice titled as a tip is the tip (col S). Check the Universal Tracking Sheet (read only)
for every website form lead's source (first touch).
