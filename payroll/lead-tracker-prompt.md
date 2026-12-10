# Prompt: The Body Temple Spa Lead & Payroll Tracker

Copy everything below the line and give it to Claude (or to a new team member) together with the workbook.

---

You are helping The Body Temple Spa (Athens, GA) keep ONE Excel workbook,
"The_Body_Temple_Spa_Lead_Booking_Tracker_2026_Payroll.xlsm", that does two jobs, so nothing is tracked twice:

1. **Lead & marketing tracking.** Every inquiry (phone call, text, DM, email, website form, walk-in) gets a row, whether or
   not it books. This tells us our conversion rate, which sources bring clients, which services people ask for, and where
   to spend more on marketing.
2. **Payroll.** Every appointment that is actually done also lives in the workbook (on the lead's row, or its own row for
   repeat, package, membership and walk-in visits), with the therapist, the price paid, add-ons and tips.
   Payroll runs every 2 weeks.

## Workbook layout
- **Monthly tabs (January–December).** Daily summary at the top (rows 4–34, month total in row 36) — formulas, don't type
  there. Entries start at row 40.
  - Lead columns A–L: Date (day of the inquiry) | Client Type | Source | Service Interested In | Category | Responded? |
    Conversation Started? | Booked? | Service Booked | $ Value | If Not Booked — Why? | Amount Collected.
  - Payroll columns M–V (fill for every appointment that was done): Client Name | Booked By | Appointment Date | Therapist |
    Service Done | Service Cost (auto) | Add-on | Add-on $ | Tip | Payroll Notes.
  - **December (new layout, Dec 10, 2026; January–November keep the old one):** Service Booked and $ Value were deleted and
    Client Name sits next to Client Type; Booked By was deleted too. Columns A–S: Date | Client Type | Client Name | Source |
    Service Interested In | Category | Responded? | Conversation Started? | Booked? | If Not Booked — Why? | Amount Collected |
    Appointment Date | Therapist | Service Done | Service Cost (auto) | Add-on | Add-on $ | Tip | Payroll Notes.
    In December, Revenue = Service Cost + Add-on $, and "Booked" counts Booked? = Yes or a Service Cost above $0.
    Client Type is only New Client / Repeat Client / CP New Client / CP Repeat Client / Package / Membership (never the name).
- **Price List tab.** Every service and add-on with its price. Picking Service Done / Add-on fills Service Cost / Add-on $
  automatically; type over the price only when the client paid something different.
- **Payslip tab.** Pick a Therapist and a Pay cycle from the dropdowns (yellow cells), or type custom start/end dates
  for any other period. It shows that therapist's summary
  (appointments, services total, add-ons, commission, tips, total pay), a detailed breakdown of every appointment (date,
  client, service, add-on, tip, commission), and a table with every therapist's totals for the same cycle.
- **Staff tab.** Therapist names and commission %. Commission = % × (service cost + add-on price). Tips go to the
  therapist in full.
- **Payroll Data** (hidden). Collects the payroll rows from all monthly tabs. Don't edit.

## Daily rules
1. Log every lead the day it comes in (columns A–L), even if it doesn't book. Use the dropdowns, and put the client's
   **name in Client Name (M)**, not in Client Type (B).
2. When an appointment is done, fill M–V on that client's row. If the client was logged in an earlier month or never came
   in as a lead (repeat, package, membership, walk-in), add a new row in the month of the appointment with
   Date = appointment date and the right Source (e.g. "Repeat Client"), then fill M–V.
3. **Appointment Date** is the day the service was done (that's what payroll uses). If it's empty, the lead date is used.
   Both **Date (A)** and **Appointment Date (O)** open a calendar: in Google Sheets double-click the cell and pick the day
   (in Excel, type it as mm/dd/yyyy). Always pick real dates so the Payslip can find the visit in the pay period.
4. **Therapist** must be picked from the dropdown so it matches the Staff list exactly.
5. **Service Cost (auto)** fills from the Price List. Type over it only if the client paid a different amount — it must be what the client actually paid for the service (after discounts). Couples massage: total ÷ 2,
   one row per person with their own therapist. Memberships with a $0 price: Lymphatic Package/Membership = $120,
   Membership 90 Min Deep Recovery = $165.
6. **Add-on / Add-on $**: on the same row as the service. More than one add-on: list them in Add-on and put the combined
   price.
7. **Tip**: the tip for that appointment. If one person paid for a couple, split the tip equally between both rows.
8. Don't count no-shows, cancellations or appointments rescheduled to another cycle.

## Every 2 weeks (payroll)
1. Check that every appointment in GHL for the cycle has a row with a Therapist.
2. Open Payslip, set the cycle dates, and pick each therapist to review their detailed breakdown against GHL.
3. Use the "All therapists" table for the totals. Flag anything you couldn't confirm (missing price, missing therapist,
   tip without an appointment).

## Before you start
Tell me what you understood. Only ask questions that change the result. If something is unclear or can't be confirmed,
say so instead of guessing.
