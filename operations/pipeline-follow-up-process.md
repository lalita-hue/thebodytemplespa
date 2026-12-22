# Lead Follow-Up Process – The Body Temple Spa

*For Georgina and anyone working leads. Drafted Dec 22, 2026.*

**The golden rule:** a card's stage always tells you **whose move it is and what to do next.**
Move the card **right after** you contact someone, not days later.

---

## 1. Pipeline stages (same for every spa-service pipeline)

Use these stages in Massage Therapy, Facial Services, Lymphatic (Meta ads), Lash, Body Contouring, Waxing and
Permanent Makeup. The Webinar pipeline is separate, because GHL's webinar automation handles it.

| # | Stage | Meaning | Today in GHL |
|---|---|---|---|
| 1 | **New Lead** | Nobody has contacted them yet | New Lead (keep) |
| 2 | **Contacted – Waiting for Reply** | We reached out (days 0–2), no answer yet | rename "Didn't respond" |
| 3 | **No Reply – Week 2 Follow-up** | Still no answer after day 2; slower follow-up | **new** |
| 4 | **Responded – Needs Follow-up** | They replied, **we owe them an answer** | Responded but need follow up (keep) |
| 5 | **Followed Up – Waiting on Them** | We answered (price, times, link); their move | **new** |
| 6 | **New Booking** | Booked | New Booking (keep) |
| 7 | **No Response – Nurture** | 14 days, no answer → Kit emails take over | **new** |
| 8 | **Lost** | Clear "no": not interested, STOP, wrong number, not a fit, booked elsewhere | rename "Lost & Cant Contact" |

> "Didn't answer" is **never** Lost. Silence goes to **Nurture**. Lost is only for a clear no, and always gets a reason
> in column L of the lead tracker.

---

## 2. Follow-up timing

### Track A: new lead who hasn't answered

| Day | Action | Then |
|---|---|---|
| **Day 0, within 5 min** | Call. No answer → text + email (auto text/email already goes out) | Move to **Contacted – Waiting** |
| **Day 0, 3–4 h later** | Second call (no extra text) | stays |
| **Day 1** | Call + text (template A2) | stays |
| **Day 2** | Text only, easy yes/no question (A3) | Move to **No Reply – Week 2** |
| **Day 4–5** | Call + text with a reason to come in (A4) | stays |
| **Day 7** | "Should I close your file?" text (A5) | stays |
| **Day 10** | Last friendly text with booking link (A6) | stays |
| **Day 14** | Stop contacting by hand | Move to **Nurture** (they get Kit emails) |

### Track B: they replied, then went quiet

| When | Action | Then |
|---|---|---|
| **When they reply** | Answer the same day (price, times, link) | Move to **Followed Up – Waiting on Them** |
| **Same day** (if they asked for a specific day) | Follow up again within a few hours, because that slot won't wait | stays |
| **Day 1** | Nudge with a specific time (B1) | stays |
| **Day 3** | Helpful check-in (B2) | stays |
| **Day 7** | "Should I close your file?" (B3) | stays |
| **Day 10–14** | No answer | Move to **Nurture** |

**Anytime** someone replies, the card goes back to **Responded – Needs Follow-up**.
**Anytime** they book, the card goes to **New Booking**.
**Anytime** they say no or STOP, the card goes to **Lost** (reason in column L).

### Ground rules
- At most **one text per day**, only **9 AM – 8 PM**.
- Every follow-up says something **new** (a time, an offer, an answer). Never just "checking in."
- STOP = DND + Lost, always.
- Calls and texts from new numbers don't create a card. **Add them to the pipeline yourself** (New Lead or
  Responded – Needs Follow-up) and leave a note after every call.

---

## 3. Daily routine (in this order)

1. **New Lead**: contact everyone. Move each card to *Contacted – Waiting* as you go.
2. **Responded – Needs Follow-up**: answer everyone. Move to *Followed Up – Waiting on Them* or *New Booking*.
3. **Contacted – Waiting**: day 0–2 cards that are due today.
4. **No Reply – Week 2** and **Followed Up – Waiting on Them**: only cards that are **due**
   (day 4–5, 7, 10). Sort by "time in stage."
5. Day-14 cards → **Nurture**. Clear "no" → **Lost** with a reason.
6. End of day: fill **column L** ("why not booked") on the lead tracker.

---

## 4. Text templates

Replace **[Name]**, **[service]**, **[times]**, **[link]**. Booking link: https://thebodytemplespas.com
Address: 2350 Prince Ave Unit #21, Athens, GA 30606.

**Track A: no reply yet**

- **A1 (Day 0, after missed call):** Hi [Name]! This is [your name] from The Body Temple Spa 🌿 I just tried calling about your [service] request. Is text easier? I'd love to help you find a time.
- **A2 (Day 1):** Hi [Name]! We have openings for [service] on [day] at [time] or [time]. Would one of those work for you? 💛
- **A3 (Day 2):** Hi [Name], quick question: are you still looking for a [service] this week? A simple yes or no is perfect 🙂
- **A4 (Day 4–5):** Hi [Name]! If it's your first visit, our First-Time Deep Recovery Special is $125 for 60 min (hot stones, aromatherapy, the pressure you like). Want me to save you a spot this week?
- **A5 (Day 7):** Hi [Name], I don't want to keep bugging you! Should I close your request, or would you still like to book your [service]?
- **A6 (Day 10):** No pressure at all, [Name] 💛 Whenever you're ready, you can book here: [link]. We'd love to care for you.

**Track B: replied, then went quiet**

- **B1 (Day 1):** Hi [Name]! Want me to hold [day] at [time] for you? I can lock it in with a quick deposit.
- **B2 (Day 3):** Hi [Name], I was thinking about what you mentioned ([their concern]). [One helpful sentence about the service.] Happy to answer any questions!
- **B3 (Day 7):** Hi [Name], should I close your file, or would you still like to come in? Either way is totally okay 🙂

---

## 5. GHL setup (one time, in the dashboard)

**Stages:** in each spa-service pipeline, rename and add stages to match section 1.

**Automations** (Automation → Workflows → Create):

1. **Reply moves the card**
   - Trigger: *Customer Replied* (SMS, email, Facebook, Instagram, chat).
   - Condition: opportunity stage is *Contacted – Waiting*, *No Reply – Week 2*, *Followed Up – Waiting on Them*
     or *No Response – Nurture*.
   - Action: *Update opportunity* → stage **Responded – Needs Follow-up**; notify the assigned user.
2. **Day 14 → Nurture**
   - Trigger: *Stale Opportunities*, 14 days in *No Reply – Week 2* or *Followed Up – Waiting on Them*.
   - Actions: move to **No Response – Nurture**; add tag `nurture` (Kit picks them up for the Welcome / service
     sequence).
3. **New callers and texters get a card**
   - Trigger: *Contact Created* where source is a call or SMS (or tag `name via lookup`).
   - Action: *Create opportunity* in **Massage Therapy Pipeline → New Lead**; create a task for Georgina:
     "New caller: add service + note."
4. **Lost on STOP**
   - Trigger: *Contact DND* (opted out).
   - Action: move the open opportunity to **Lost**.

Optional: a daily task reminder at 9 AM for Georgina, "Work New Leads + Responded first."
