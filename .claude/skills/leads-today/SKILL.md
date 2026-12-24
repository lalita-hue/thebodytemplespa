---
name: leads-today
description: Georgina's daily lead list for The Body Temple Spa. Pulls every spa pipeline (incl. the 3 treatment-plan pipelines) from GHL and shows who to answer, call, text, revive and which cards to move today, with each text already written. Use when Georgina or Lalita types /leads-today, or says "today's leads", "lead list", "who do I call today", "what's due today".
---

# Leads today

Workflow and prompts: `operations/georgina-daily-workflow.md`. Stages, timing, revive rules and every script rule are in
CLAUDE.md ("Working the pipeline" and the REVIVE notes). They win over anything below.

## Steps
1. Run `python3 operations/scripts/daily_lead_list.py <scratchpad>/leads-<date>.md` (takes a few minutes; run it in the
   background if needed). It reads GHL only and writes nothing.
2. Show the list in the chat, section by section, in the order the file gives (replies first). Keep each person's pre-written
   text as a quote so it can be copied. Replace [your name] with the name of the person working (ask once if unknown).
3. Say how many are due in each section, and offer to start with the replies.

## While working the list
- Before suggesting an answer to a reply, read that person's GHL conversation. Use the BTS team guide wording
  (`operations/services.py`, Call Guide objections). Never quote treatment-plan prices; offer the $10 consultation.
- Never send a text or email yourself. The team sends texts from GHL.
- Move a card, add a tag or write col L only after the person working (Georgina or Lalita) says yes to that exact change.
  Georgina may approve those herself (Lalita, Dec 24). Other tracker columns, emails, Kit and prices still need Lalita.
- "Fill column L for today": read each lead from today's tracker rows that didn't book, propose the reason from the
  conversation, and write col L only after it is confirmed.
- Skip DND contacts and Lalita's test contact. Texts 9 AM – 8 PM, max 1 a day per person.
