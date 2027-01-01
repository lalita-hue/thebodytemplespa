# Front desk daily process (Georgina, with Claude): DRAFT, being written with Lalita (started Jan 1, 2027)

One document for the whole day. Built part by part with Lalita; parts marked OPEN still need her answers.

## Daily order
1. 7 AM: tracker for yesterday (section 0 of operations/georgina-daily-workflow.md).
2. Morning check: the day can run (below).
3. 9 AM: follow-ups (/leads-today): replies → new leads → due follow-ups → revives → cards to move.
4. End of day: what did I miss, column L.

## Part 1. Morning check: the day can run (Lalita, Jan 1)
Georgina makes sure the spa is ready for what the day demands:
- **Therapist schedule** matches today's bookings: every booking has a therapist who is working that day; no therapist
  double-booked; enough therapists for a busy day.
- **Rooms** are coordinated with the bookings: no two bookings in the same room at once; couples in a room for two; each
  service in the room / with the equipment it needs.
- **Clients confirmed** for TODAY and TOMORROW (see CONFIRMATIONS STEP below).
- Times that look wrong (e.g. 11 PM instead of 11 AM). (Intake forms are NOT part of the check: Lalita, Jan 1.)

THERAPIST SCHEDULE (Lalita sent it, Jan 1): Google Sheet "Weekly Therapist Schedule"
(1y3X0FGG3trNWauK3eAUFVDNrSQfhnYwFiKPI3Qjk1MU, Sheet1): one row per therapist (role, name), hours per weekday
Mon-Sun ("CLOSED" = not working), notes. Read it LIVE each morning (it changes) and compare with the day's GHL bookings:
a booking outside the therapist's hours or on a CLOSED day = flag. Lalita's own row says INTERNAL BOOKING / WEBSITE hours
and she covers as needed outside her hours on Tue, Wed, Thu, Sun. "PENDING CONFIRMATION" = ask Georgina.

ROOMS STEP (every morning, for TODAY and TOMORROW; Lalita, Jan 1)
What each room is for:
- Room 1: massages (couples or individual), body sculpting, vaginal steaming, coaching, ancestral healing.
- Room 2: waxing, facials, lashes, permanent makeup, body sculpting, vaginal steaming. Massages only if Room 1 is busy.
- Room 3 (the Office): emergencies only, Georgina asks Lalita first. Can take massage, lymphatic, vaginal steaming,
  body sculpting, coaching, ancestral healing. (Lalita works there.)
- "Coaching" = functional longevity coaching. Coaching and ancestral healing go ONLY in Room 1 or Room 3, never Room 2.
Rules:
- Always 15 minutes between clients in the same room.
- Clients who aren't together NEVER share the couples room (don't even ask them). Two massages at the same time from
  different people = one goes to Room 2 if free, else Room 3 (with Lalita's OK).
- Fitting a new booking: check EVERY booking that overlaps its whole length (start to end), and every booking that
  starts during it. It fits only if nobody ends up in Room 3. Waxes show no room in GHL but always take Room 2.
Steps:
1. Claude pulls today's and tomorrow's appointments from GHL (each therapist's calendar: the services list can miss
   bookings; on Jan 2 it missed 3) and makes the room plan: time · client · therapist · room.
2. Claude flags clashes: no 15 minutes between clients, more bookings than rooms, two clients at once who may not be
   together, a therapist booked twice at once, bookings landing on Lalita by default.
3. Georgina fixes them herself (move a time, change room or therapist, call the client). She asks Lalita only about
   Lalita's own schedule and before using Room 3.
4. Every appointment gets its room as a NOTE in GHL ("ROOM 1", "ROOM 2", or "ROOM 1 if ..., else ROOM 3").
   Claude can add them (POST /calendars/appointments/{eventId}/notes, Version 2021-04-15); Georgina checks them.
   When a booking moves, update its note.
Example: Sat Jan 2, 2027 (worked with Lalita, Jan 1): 12 appointments got room notes; 4 fixes sent to Georgina
(a wax moved for the 15-minute gap, two 3:00 clients not known to be together, a 3:30 booking moved to 4:15 with
Adam, the 90 min First-Time service putting online bookings on Lalita).

CONFIRMATIONS STEP (every morning, for TODAY and TOMORROW; Lalita, Jan 1)
Who is confirmed:
- Paid through the prepay link: in full, or at least a 30% deposit.
- Using a package or membership (already paid).
- A card on file alone is NOT confirmed.
- Repeat clients rebooking ALSO need the 30% deposit (Lalita, Jan 1). ONLY packages and memberships skip the
  deposit / prepay link. Everyone else follows the 8 PM rule.
- DEPOSIT TIMING (Lalita, Jan 1, corrected): WHEN BOOKING, the team CHARGES THE CARD ON FILE the 30% deposit right then
  (the prepay link does NOT go out with the booking). The morning check catches bookings with no deposit charged.

What to do for each booking that is not confirmed:
- TOMORROW's booking: call them today. If they don't answer, send the text below.
- TODAY's booking: it had to be confirmed by 8 PM last night, so it is cancelled. Georgina checks each one before it
  is removed from the calendar.

The deadline: confirmed by 8 PM the day before, or the booking is cancelled and the spot is freed.

What to say (the B2 wording, team guide Stage 3):
- Call: "Hi [Name], this is just [your name] from The Body Temple. We sent you the link for your reservation on [day]
  at [time], and it looks like it hasn't gone through yet. Do you need any help with it, or do you still want to secure
  your time for [problem]?"
- Text: "Hi [Name], good [morning/afternoon]! We sent the link for your reservation on [day] at [time], and it looks
  like it hasn't gone through yet. Do you need any help, or do you still want to secure your time for [problem]?"
- (Old, on hold: repeat-client line "Oh, okay, no problem! I'll confirm you for [day]..." was for no-deposit rebooking;
  asked Lalita if it stays, now that repeat clients pay the deposit.)
- (The Call Guide "Confirm" step is only for confirming a NEW booking on the phone, not for these.)

How Claude checks: GHL payments / invoices for each booking. No payment = not confirmed.
Answered (Lalita, Jan 1): yes, repeat clients need the 30% deposit and fall under the 8 PM rule.

WHO DECIDES (Lalita, Jan 1): the goal is to take decision-making and time OFF Lalita. Georgina solves schedule/room
problems HERSELF (move a booking to another room, time or working therapist, contact the therapist or client). She asks
Lalita ONLY about: (1) Lalita's own schedule / appointments Lalita can cover, and (2) using the Office as an extra room
(it's Lalita's office). Part 1 is complete.

## Part 2: Follow-ups (started Jan 1, 2027)

- CARD MOVES (Lalita, Jan 1): Georgina says YES to each card move (Claude proposes, she approves).
- FIRST, LALITA + CLAUDE WORK THE LIST TOGETHER for a while, so Lalita sees how the workflow runs; then it's handed to Georgina.
- Size (Jan 1 /leads-today run, holiday backlog included): 207 cards due: 19 replies, 5 new leads, 9 day 0-2, 64 one-week,
  53 two-week/Nurture, 2 booked, 5 opted out, 41 backlog to Nurture, 15 revives. A normal day should be far smaller once
  the backlog is cleared (to measure after the first weeks).
- FINDING (Jan 1 review of the 19 "replies"): none had replied. Georgina sent personal New Year texts on Dec 31 to ~19 old
  facial + wax leads (price answers, offers, "sorry we never answered") and moved each card to "Responded but Needs Follow Up".
  Responded is only for people who REPLIED (whose move is it? ours). After WE text and they're quiet, the card stays/moves to
  the no-reply stage (or Nurture + revive window). Proposed lesson for operations/follow-up-lessons.md (waiting on Lalita).
- HOW WE BUILD PART 2 (Lalita, Jan 1): Lalita goes through real conversations in GHL, sends a screenshot, and says what the
  case is and what to do; Claude turns each into a rule/script in this doc (and the team guide/lessons where it fits).
  Each case is saved as it comes (no client names in the repo).

### Case 1: they asked, we answered with a question, they went quiet (Lalita, Jan 1)
- Stay in "Responded but Needs Follow Up" while talking.
- SAME DAY (NEW, Lalita): no answer to our text by the end of the day → CALL them.
- Day 1: B1 nudge. Still quiet after day 2 → "No Reply – 1 Week Follow Up" (call + F1-R text), then
  "No Reply – 2 Weeks Follow Up" (tip text day 8-10, F2 call + text day 12-14), then "No Response – Nurture".
- Matches the Dec 22 process (operations/pipeline-follow-up-process.md) except the same-day call, which is new.
- Case 1b (Lalita, Jan 1): B1 ("I still have [day] at [time] open") only fits when a TIME was offered. When they asked
  PRICES and went quiet after our problem question, day 1 and day 2 need different texts; card stays in Responded both days,
  then 1 Week. DRAFT (waiting on Lalita):
  - Day 1: "Hi [Name]! It's just [your name] from The Body Temple Spa 😊 I'd love to get you your prices. So I can share the
    options that fit you best… [price question per service, e.g. facials: are you wanting clearer skin, more glow, or rejuvenation?]"
  - Day 2 (her approved Day 2 wording): "Hi [Name], just making sure that we are able to help best. Are you still looking for
    [service] to help with [problem]?"
  HORMOZI-STYLE VERSION (Claude's proposal, Jan 1; waiting on Lalita):
  - Day 1 = make it EASY to answer (one word, pick one): "Hi [Name]! It's just [your name] from The Body Temple Spa 😊 I didn't
    want to leave you without your prices! Just so I send you the right ones… is it more clearer skin, more glow, or
    rejuvenation you're wanting? Even one word is perfect 💛"
  - Day 2 = don't assume + make the decision for them + yes/no: "Hi [Name], it's [your name] again from The Body Temple 💛 I don't
    want to assume anything… If it helps, most people who aren't sure start with our Reveal Custom Facial: we look at your skin
    first and tailor it to exactly what it needs. Would it be helpful if I send you the price for that one?"
  - No reply after day 2 → No Reply – 1 Week Follow Up.
  LALITA'S DAY 1 (Jan 1, replaces the drafts above): a CHECK-IN, not a new question. Her words: "Hey [Name], I get it, life
  gets busy. I want to make sure I help you. Did you receive my last text?" (Lalita fixed: "help you", not "help you out".)
  Day 2 = the easy-choice text (recommend ONE option + "Would it be helpful if I send you the price for that one?").
  ADDED to the team guide Stage 3 as Q1 (day 1) + Q2 (day 2) + the same-day call line, for every service (Jan 1).
