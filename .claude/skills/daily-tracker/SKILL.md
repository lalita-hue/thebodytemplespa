---
name: daily-tracker
description: Daily lead & payroll tracker update for The Body Temple Spa. Pulls one day's leads, bookings, payments, tips and missed calls from GHL, proposes rows for the month tab of the payroll tracker sheet, and writes them only after Lalita approves. Use when Lalita says "daily tracker", "lead tracker", "update the tracker", or types /daily-tracker [YYYY-MM-DD].
---

# Daily tracker

The sheet, its tabs and every tracker rule are in CLAUDE.md under "Google Sheets". Read that section first; it wins over
anything below.

## Steps
1. Date = the argument, else today (Eastern). Run `python3 operations/scripts/daily_tracker.py <date>` and save the output in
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
   - **Questions:** manual payments with no item, overpayments, missing therapist or price.
4. Show Lalita the plan and wait for her OK before writing. Then write with Google Sheets update_values and tell her the rows.
5. Save any new rule she gives to CLAUDE.md, commit and push.

## Key rules (summary)
- Col A = the Eastern date the lead came in. Col D = the day the service is DONE: therapists are paid on D, never on the
  booking date. Deposits go in M when paid.
- ABSOLUTE RULE (Lalita, Dec 25, 2026; never change it): a booking that isn't done yet NEVER gets a therapist in N, even with a
  deposit or full prepayment. Fill D, K, M, O, P and note "Booked with <therapist>" in T. On the appointment day, once the visit
  is done (GHL shows it showed/paid), put the therapist in N; that is the only way it reaches payroll. Cancelled / no-show: N stays blank.
- LATE SALES: the scheduled run is at 8 PM ET, so payments/leads after 8 PM are missed. Every run ALSO pulls the previous day
  (`daily_tracker.py <yesterday>`) and adds anything from after 8 PM that isn't on the sheet yet (gift cards especially; 4 were missed in Dec).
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
