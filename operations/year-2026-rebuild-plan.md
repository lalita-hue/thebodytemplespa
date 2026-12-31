# 2026 full-year numbers rebuild (started Dec 30, 2026)

Lalita (Dec 30): redo the lead tracker for every 2026 month, matched against GHL, plus ads / Google listing data,
so the whole year's numbers are right. Start Dec 30, continue Dec 31.

## What we have (checked Dec 30)
| Month | GHL contacts created | GHL payments (count) | Sheet "New Clients" |
|---|---|---|---|
| Jan | 293 | 186 | 0 (tab empty) |
| Feb | 299 | 228 | 0 |
| Mar | 274 | 244 | 0 |
| Apr | 275 | 250 | 0 |
| May | 282 | 318 | 0 |
| Jun | 295 | 283 | 0 |
| Jul | 332 | 277 | 0 |
| Aug | 417 | 358 | 0 |
| Sep | 421 | 426 | 240 |
| Oct | 428 | 396 | 153 |
| Nov | 505 | 236 | 61 |
| Dec | 611 | 210 | 496 (done) |
GHL contacts include spam, team, tests and non-leads; they get filtered.

## Rules
- Past cycles are already paid: rows added for Jan–Nov are numbers only (N blank, therapist in T), like the Dec 1–5 backfill.
  Never change existing N values on Sep–Nov rows.
- Jan–Aug tabs use an older column layout (Payroll Data reads P/W there): check the layout before writing.
- After inserting rows in a tab, re-sync that month's Payroll Data block (see CLAUDE.md).
- Windsor trial only returns the last 30 days: ad spend / Google listing for Jan–Nov needs another source
  (Windsor upgrade, Ads Manager / Google Ads exports, or QuickBooks advertising expense, categorized through Nov).
- Show Lalita each month's plan before writing.

## Order
1. Nov → Oct → Sep (sheet already has rows: fill the gaps vs GHL).
2. Aug → Jan (empty tabs: full build from GHL).
3. Ad spend per month per channel, then the Marketing ROI + dashboard for the year.

## Decisions (Lalita, Dec 30)
- Jan–Aug: FULL rows (one row per lead and per visit, like December).
- Ad spend: Lalita will UPGRADE Windsor, so spend/clicks/leads per campaign + Google listing calls/clicks come from Windsor for the whole year.

## Layout finding (Dec 30)
Jan–Nov tabs use the OLD 23-column layout (A Date, B Client Type, C Source, D Service, E Category, F Responded, G Conversation,
H Booked, I Service Booked, J $ Value, K Why not, L Amount Collected, M Client Name, N Booked By, O Appt Date, P Therapist,
Q Service Done, R Cost, S Add-on, T Add-on $, U Tip, V Payroll Notes, W Status), header row 39, data from row 40.
December uses the NEW 21-column layout (A–U). Question for Lalita (Dec 31): rebuild Jan–Nov in the new December layout
(duplicate the December tab structure per month, move Sep–Nov rows over, re-point Payroll Data), or keep the old layout.
Recommended: new layout, so every month reads the same in the dashboard.
DECISION (Lalita, Dec 30): use the NEW December layout for Jan–Nov. Steps: duplicate the December tab structure per month
(empty rows + the month summary formulas pointing at that month), move the existing Sep–Nov rows into the new columns
(old→new: A→A, B→B, M→C name, O→D appt date, W→E status, C→F source, D→G service, E→H category, F→I, G→J, H→K booked,
K→L why not, L→M collected, P→N therapist, Q→O service done, R/J→P cost, S→Q, T→R, U→S tip, V/I→T notes, U offer new),
then re-point that month's Payroll Data block to the new columns (N therapist, E status, D date, C name, O/G service, P/M cost, Q, R, S).
Keep the old tabs as hidden backups until Lalita checks the new ones.
- Lalita (Dec 30): GHL appointments with no therapist were most likely Julia or Elvira (massage) and Mabry (esthetics).
  For the past months the therapist matters less than the client, the lead and the channel.
- Past payroll stays as paid: Payroll Data keeps reading the OLD month tabs (kept hidden as backups), so past payslips don't change.
  The new tabs are for numbers only.
- AFTER the rebuild (Lalita, Dec 30): a SEPARATE document on ORGANIC growth: social media accounts (Instagram, Facebook, TikTok,
  YouTube) followers/reach + Google listing calls/clicks/views, month by month.
- Lalita (Dec 30, going home): "continue without me and save it". Working rule while she's away: build the new-layout months as
  DRAFT tabs ("<Month> 2026 (new)"), don't rename/hide the old tabs or re-point the Yearly Dashboard until she reviews.

## Dec 31, 2026: draft tabs filled
- "January 2026 (new)" … "November 2026 (new)" now hold the rebuilt rows from row 40 (year_month_rows.py output), copied in via a
  temporary staging sheet (trashed afterwards). Row counts: Jan 357, Feb 432, Mar 417, Apr 428, May 503, Jun 455, Jul 475, Aug 550,
  Sep 662, Oct 642, Nov 620 (lead rows + done visits + payment-only rows). N (therapist) is blank on all of them (numbers only).
- Fixed on the drafts: H36 month booking rate = F36/(B36+C36) (the copied formula added up the daily rates; December's own H36
  has the same bug, not fixed: live tab), and cleared December's old "yellow dates" note in D37.
- Still with Lalita: review, then rename/hide the old Jan–Nov tabs and point the Yearly Dashboard / Category tabs at the new ones.
