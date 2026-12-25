# Objections tab (team guide) – plan

Lalita asked (Dec 25, 2026): add an **Objections** tab to the BTS team guide (third tab next to Call Guide and
Scripts by service), built from Alex Hormozi's objection-handling "loops" in the training
"Building High-Performing Sales Teams" (transcript: `hormozi-building-sales-teams-transcript.txt`, loops section
starts around "Now we're entering the looping stage"). Written in our spa wording and tone. Status: NOT built yet.
Lalita reviews it before it goes to Georgina or the GHL page.

## His method (from the transcript)
- A loop = what you say when they say anything but yes. Then you ask again. "No is the job."
- Order: triage → first loop (confirm value) → find the main concern → 5 universal loops, with AAA between each →
  5 specific objections → next step.
- First loop, confirm value: "Completely hear you. Do you mind if I ask a quick question? Do you think [this] could help
  you get closer to your goal?" (closer = directional, easy yes). Then "So what's your main concern? What are you afraid
  of having happen?" ~25% close here.
- AAA between loops: Acknowledge ("totally understand, and…"), Associate (with people who get the best results / a
  compliment: "that's exactly what our best clients ask"), Ask (next question). "Do you mind if I share what I told a
  client last week who had the same concern?"
- Rule: make NO statements in objection handling, only questions. Don't prove them wrong. Give them a way to save face.
- 5 universal loops, in order: 1 Reason (their reason not to is the reason to); 2 Hypothetical ("if this weren't an
  issue, would you do it?" → isolate and solve that one thing); 3 Zoom out ("You want X, we do X, what part am I
  missing?"); 4 Scale 1–10 ("what would make it a 10?" / any number: "only way to be a 10 is after you've tried it");
  5 Best case / worst case (doing nothing is the real risk).
- 5 specific objections: Time (it's priorities, not time; "when-then" fallacy; start while busy so it lasts);
  Money (value: "if it were free would you take it?"; you'll spend the money either way; resourcefulness);
  Decision maker ("What if they say no?" → "What would they disagree with?" → "Do they know you're unhappy with
  [problem]?" → ask for support, not permission); Fit/preference (trade-offs: is this worth getting the result?);
  Stall ("need to think": waiting has a cost; what information are you missing?; direction not perfection;
  "burned twice" for a bad past experience; extrapolate: if nothing changes…).
- Never end without a next step: book the next call while still on the call.

## Our spa version (decisions so far)
- Third tab "Objections" in `operations/team-guide/` (build.sh + single.py must include it; republish the team
  guide artifact and re-send the GHL single file).
- Spa tone: soft, caring, "May I…", no pressure, no profanity, no guarantees we don't offer.
- Keep Lalita's already-approved objection answers (Call Guide) as the main answers; the loops go around them.
- Service picker fills [service] and the goal/problem from `operations/services.py`.
- Calls: loop live. Texts: one loop per message (max 1 text a day).
- Leave out the edgier lines (e.g. "I could do it for more") unless Lalita wants them.
- Mark everything "New · needs Lalita's OK" until she reviews it.
