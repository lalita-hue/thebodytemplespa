# Georgina's daily workflow with Claude

Georgina works in a Claude session on the spa account (same GHL and tracker access). Claude prepares everything;
Georgina calls, sends the texts from GHL herself, and confirms before Claude changes anything.
She also runs the daily lead & payroll tracker for the day before, every morning, and approves it herself (Lalita, Jan 1, 2027).

Scripts and objections: the BTS team guide (Call Guide + Scripts by service).
Before EVERY follow-up, read the whole conversation (see the Follow-up lessons doc): answer what they last asked, about the service they want.
Texts go out 9 AM – 8 PM, max 1 text a day per person.

---

## 0. First thing: the tracker for YESTERDAY (7 AM when she comes in, ~15-30 minutes)

Why first: texts to leads only go out from 9 AM, so 7-9 AM is the quiet time for the tracker.

From January 2027 Georgina does the daily lead & payroll tracker herself, for the day before, and approves it herself.

Type:

> **/daily-tracker yesterday**

(For another day: **/daily-tracker 2027-01-05**. On Monday, do Saturday and Sunday one at a time.)

Claude pulls yesterday from GHL (new leads, calls, texts, forms, bookings, payments, tips, visits) and shows the plan in this order:

1. **Appointments done**: service, therapist, price, add-ons, tip, how they paid.
2. **Appointments not done**: cancelled, no-show, rescheduled.
3. **New bookings** made yesterday, with where each client came from (their source).
4. **New leads not booked**, with their source and the service they wanted.
5. **Other money**: gift cards, packages, memberships, ClassPass.
6. **Questions**: anything that doesn't match (GHL vs the sheet, therapist, price, payment). Claude asks YOU first; only what you can't answer goes to Lalita.

Then:

| Step | What to do |
|---|---|
| Check the plan | Open GHL next to it. Look at each visit: did it happen (still on the calendar as confirmed), right therapist, right price? |
| Something looks wrong | Tell Claude: **"[Name] was with [therapist], not [therapist]"** or **"[Name] cancelled"** |
| You know the answer to a question | Answer it: **"The extra $20 from [Name] is a tip"** |
| Only Lalita knows (money you're not sure about, refunds, packages, prices not on the Price List) | Say **"ask Lalita"**. Claude leaves those cells empty with "WAITING ON LALITA" and drafts one email to her. |
| Everything is right | Say **"yes, write it"**. Claude writes the rows and tells you which ones. |
| The email to Lalita | Claude writes it out. Copy it into the hello@ inbox and send it to lalita@thebodytemplespas.com (or ask Claude to send it through GHL). |
| After writing | Claude always double-checks: it reads the rows back and compares them with GHL, then says "Double-check done: all match" or lists what differs. |

Rules Claude follows for you (so you don't have to remember them):
- A therapist is paid only for a visit that was DONE. Future bookings never get a therapist in N, even if they paid.
- No-shows and cancellations are deleted from the GHL calendar: a past visit still on the calendar as confirmed = done.
- Money over the price is NOT a tip until someone confirms it. Check the invoice title and lines in GHL first.
- Packages bought through ThriveCart (Stripe) don't show in GHL. If you see a card in "New Package Purchase", tell Claude the package.

Once Lalita answers: **"Lalita says [answer] for [Name]."** Claude fills it in.

---

## 1. Lead list (9 AM, when texting opens)

Type:

> **/leads-today**

Claude pulls every spa pipeline (including the 3 treatment-plan pipelines) and gives today's list, in this order:

1. **They replied: answer today** (first, always)
2. **New leads: call now** (with the opener to use)
3. **Day 0–2 follow-ups due today** (the Day 1 / Day 2 text already written for each person)
4. **1-week follow-ups** (Opener 3 call)
5. **2-week follow-ups** (tip text or the final F2 text) and cards to move to Nurture
6. **Revive batch** (up to 15 old leads a day: Revive 1 or Revive 2 text already written)
7. **Cards to move** (booked → New Booking, opted out → Lost, no reply to Revive 2 → Lost)

Each person shows: name, phone, service, stage, what's due, and the exact text to send.

## 2. While working the list

Copy and paste these, filling in the [brackets]:

| Situation | Type this |
|---|---|
| Someone replied | **[Name] replied: "[their message]". What do I answer?** |
| An objection on a call | **[Name] said "[what they said]" about [service]. What do I say?** |
| Called, no answer | **I called [Name], no answer. What's next and where does the card go?** |
| They booked | **Booked [Name] for [service] on [day] at [time].** |
| Not sure what to send | **What do I send [Name] today?** |
| They said no / stop / wrong number | **[Name] said "[message]". Close the card?** |
| Revive: they want help | **[Name] answered the revive text: "[message]".** |
| Revive 2: they said close it | **[Name] said to close the file.** |

Claude reads the conversation in GHL first, then answers with the script wording.
Claude moves a card only after Georgina says "yes, move it".

## 3. End of the day (before leaving)

> **What did I miss today?**

Shows anything due today that is still open.

> **Fill column L for today.**

Claude reads every lead from today that didn't book, proposes the "why didn't they book" reason, and writes
it on the tracker after Georgina checks it.

---

## The cycle (for reference)

| Stage | When | What |
|---|---|---|
| New Lead | right away | Auto text → call (Opener 1) |
| Didn't Respond (Day 0–2) | day 0–2 | Call 6–8 h later · Day 1 text A2 + call · Day 2 text A3 |
| Responded but Needs Follow Up | same day | Answer · B1 nudge next day |
| No Reply – 1 Week Follow Up | day 3–7 | Opener 3 call (text F1-R only if they replied before) |
| No Reply – 2 Weeks Follow Up | day 8–14 | V1 tip · final voicemail + F2 text |
| No Response – Nurture | day 14 + | Emails |
| Revive 1 | 1 month after the last text | Check-in text |
| Revive 2 | 3 months after Revive 1 | "…or should I close your file now?" · no reply in 24 h → Lost |
| Lost & Can't Contact | | No, STOP, wrong number, bad fit, booked elsewhere, or no reply to Revive 2 |
