# Plan: raise LTV, fix the ads (Dec 27, 2026)

Numbers from the dashboard's LTV & CAC tab and GHL history (1,054 clients whose first visit was before Oct 27, 2026).

## Where we are

- A new client is worth ~$156 gross profit in year one (LTV ~$202 × 77% margin).
- A client from an ad costs ~$219 (paid CAC) → 0.7 to 1. Goal: 3 to 1, and the first 30 days should cover CAC.
- Only 19% of new clients ever come back for a 2nd visit.
- Clients who do come back mostly do it fast: median 27 days; 55% within 30 days, 74% within 60. After ~60 days they're mostly gone.

Come-back rate by FIRST visit:

| First visit | First visits | Came back |
|---|---|---|
| First-time massage special | 381 | 13% |
| Massage (regular) | 158 | 19% |
| Couples massage | 133 | 9% |
| ClassPass | 129 | 27% |
| Lymphatic | 121 | 40% |
| Esthetics | 72 | 15% |
| Body sculpting | 20 | 10% |

The first-time special brings the most new clients and keeps the fewest. Lymphatic keeps the most.

## Part 1: raise LTV (biggest lever)

Hormozi's money model: attraction offer → upsell at the first visit → downsell → continuity (membership).
The first-time special is the attraction offer; what's missing is the upsell and the continuity.

1. **Rebook before they leave (week 1).** At checkout, the therapist/front desk offers the next visit in 2–4 weeks,
   with the first-time price held for 30 days if they book today. Track it: "rebooked at checkout" yes/no on the tracker.
2. **Offer the membership at the first visit (week 1).** 90 min Deep Recovery membership ($165/mo) as the "keep feeling
   this way" option; first month with the setup fee waived for first-time clients who join that day (Lalita to decide).
3. **Packages with money up front (week 2).** 3- or 5-session packages per service (lymphatic series first: it already has
   40% come-back, and the 15% series discount exists for body contouring). Money up front lifts the first-30-day gross
   profit, which is what pays back the ad.
4. **Day-21 check-in text (week 2).** Every new client who hasn't rebooked gets a coming-back text ~3 weeks after the visit
   (the coming-back texts per service already in the team guide). Day 45 second try. After 60 days → revive cycle.
5. **Couples / gift clients (week 3).** 9% come back: after the visit, offer each guest their own first-time price
   for a solo visit within 30 days.
6. **Add-ons at booking (ongoing).** Offer one add-on per booking (hot stones, LED mask, sauna blanket…) to raise the
   value of each visit.

Target in 90 days: come-back rate from 19% → 35%, which takes LTGP from ~$156 to roughly $250–300.

## Part 2: lower paid CAC

Per ad, December (spend ÷ new clients the ad brought):

| Ad | Spend | New clients | CAC | LTGP : CAC |
|---|---|---|---|---|
| Google Esthetics | $665 | 6 | $111 | 1.4 to 1 |
| Google Massage | $523 | 4 | $131 | 1.2 to 1 |
| Google Lymphatic | $689 | 4 | $172 | 0.9 to 1 |
| Google Body Contouring | $514 | 0 | – | – |
| Facebook Lymphatic | $521 | 0 (70 leads) | – | – |
| Facebook Gift cards | $159 | can't track | – | – |
| Facebook Webinar (acne program) | $1,298 | 1 | different offer | – |

1. **Pause or fix Google Body Contouring** (5 leads, 0 booked in December). Ask Russel to pause it until the body
   sculpting offer and follow-up are fixed, or cut it to a test budget.
2. **Facebook Lymphatic: 70 leads, 0 booked.** This is a follow-up/lead-quality problem before it's an ad problem:
   check speed-to-lead (call within 5 minutes), and whether the form asks enough (service, area, timing). Give it 2 weeks
   with the new follow-up process; if still 0 bookings, pause.
3. **Lead lymphatic ads with the series.** Lymphatic clients come back the most (40%), so their LTV is higher than the
   average. Lymphatic ads should sell a first visit + series, not a single session.
4. **Keep Google Esthetics and Massage** (closest to break-even) and judge them again once LTV goes up: at an LTGP of
   ~$300, a $111–131 CAC is 2.3–2.7 to 1.
5. **Gift card ad: add tracking first** (UTM + pixel purchase, already asked of Russel) so we can see if it works.
6. **Webinar:** judge it against the acne program's own value (high-ticket), not the spa LTV. Waiting on Joe about the
   missing leads.

## Part 3: track it every month

- Re-run `operations/scripts/client_value.py` and `repeat_clients.py` at month end; refresh Windsor spend in Marketing ROI.
- Watch on the dashboard: come-back rate, LTGP : paid CAC per ad, first-30-day payback.
- New tracker column idea: "Rebooked at checkout?" (needs Lalita's OK before adding).

Nothing in this plan is done yet: ad changes go through Russel, texts and offers need Lalita's approval.
