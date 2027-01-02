# Front Desk Daily Procedure

The Body Temple Spa · front desk, working with Claude.
Draft: being built part by part. Working notes and history: front-desk-process-notes.md.

## Daily order
1. 7 AM: tracker for yesterday.
2. Morning check: the day can run (Part 1).
3. 9 AM: follow-ups (Part 2).
4. End of day: what was missed, and "why didn't they book" (Part 3, to write).

## Who decides
The front desk solves schedule and room problems on her own: move a booking to another time, room or working
therapist, and contact the therapist or client. Ask Lalita only about:
- Lalita's own schedule, or appointments Lalita can cover.
- Using Room 3 (Lalita's office).

## Part 1. Morning check: the day can run
Every morning, check TODAY and TOMORROW:
- Therapists: every booking has a therapist who works that day, at that time, and nobody is booked twice at once.
- Rooms: every booking has a room that fits (see Rooms).
- Confirmations: every client is confirmed (see Confirmations).
- Times that look wrong (for example 11 PM instead of 11 AM).
Intake forms are not part of this check.

### Therapist schedule
- Read the "Weekly Therapist Schedule" sheet every morning (it changes).
- "CLOSED" = not working that day. A booking outside a therapist's hours or on a closed day = fix it.
- Lalita's row shows her internal booking / website hours; she covers as needed on Tue, Wed, Thu and Sun.
- "PENDING CONFIRMATION" = check with the therapist.

### Rooms
What each room is for:
- Room 1: massages (couples or individual), body sculpting, vaginal steaming, functional longevity coaching, ancestral healing.
- Room 2: waxing, facials, lashes, permanent makeup, body sculpting, vaginal steaming. Massages only if Room 1 is busy.
- Room 3 (the Office): emergencies only, ask Lalita first. Massage, lymphatic, vaginal steaming, body sculpting,
  functional longevity coaching, ancestral healing.
- Coaching and ancestral healing never go in Room 2.

Rules:
- Always 15 minutes between clients in the same room.
- Clients who aren't together never share the couples room. Don't ask them to. One goes to Room 2 if it's free,
  otherwise Room 3 (with Lalita's OK).
- To fit a new booking, check every booking that overlaps it from start to end. It fits only if nobody ends up in Room 3.
- Waxes don't show a room in GHL, but they always take Room 2.

Steps:
1. Claude makes the room plan for today and tomorrow: time · client · therapist · room.
2. Claude flags problems: no 15-minute gap, more bookings than rooms, two clients at the same time who may not be
   together, a therapist booked twice, bookings that landed on Lalita by default.
3. The front desk fixes them.
4. Every appointment gets its room as a note in GHL ("ROOM 1", "ROOM 2", or "ROOM 1 if ..., else ROOM 3").
   Claude can add the notes; the front desk checks them. When a booking moves, update its note.

### Confirmations
How a booking gets confirmed:
- When booking, charge the 30% deposit to the client's card on file right then.
- Send the prepay link only when the card doesn't work or there is no card.
- Packages, memberships and gift cards are already paid: no deposit, no link.
- Repeat clients pay the 30% deposit like everyone else.

Who is confirmed:
- 30% deposit charged (or paid in full), by card or through the prepay link.
- Using a package or membership.
- Paying with a gift card (the gift card is already paid).
- A card on file with nothing charged is NOT confirmed.

Deadline: confirmed by 8 PM the day before, or the booking is cancelled and the spot is freed.

Not confirmed:
- Tomorrow's booking: call today. No answer = send the text below.
- Today's booking: missed the 8 PM deadline = cancelled. Check each one before removing it from the calendar.

What to say when the prepay link wasn't paid:
- Call: "Hi [Name], this is just [your name] from The Body Temple. We sent you the link for your reservation on [day]
  at [time], and it looks like it hasn't gone through yet. Do you need any help with it, or do you still want to secure
  your time for [problem]?"
- Text: "Hi [Name], good [morning/afternoon]! We sent the link for your reservation on [day] at [time], and it looks
  like it hasn't gone through yet. Do you need any help, or do you still want to secure your time for [problem]?"

After charging the deposit on a rebooking (repeat client), confirm them: "Oh, okay, no problem! I'll confirm you for
[day], and we'll see you [day] at [time]."

Claude checks the GHL payments for each booking. No payment = not confirmed.

## Part 2. Follow-ups (in progress)
- Claude proposes each card move; the front desk says yes to each one.
- Lalita and Claude work the list together first; then it's handed to the front desk.
- Move a card to "Responded but Needs Follow Up" ONLY when the client replies, never after our own text.
- Share prices only AFTER they answer our question (except one-price services: give the price right away).

### They asked a question, we answered with a question, and they went quiet
- The card stays in "Responded but Needs Follow Up".
- Same day: no answer by the end of the day = call them.
- Day 1 (check-in): "Hey [Name], I get it, life gets busy. I want to make sure I help you. Did you receive my last text?"
- Day 2: recommend ONE option that fits what they asked about, then an easy yes/no: "...Would it be helpful if I send
  you the price for that one?" (full text in the team guide, Stage 3).
- Still quiet after day 2: "No Reply – 1 Week Follow Up", then "No Reply – 2 Weeks Follow Up", then "No Response – Nurture".
