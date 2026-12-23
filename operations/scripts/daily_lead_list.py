"""Georgina's daily lead list: who is due today in each spa pipeline, and what to send.
Reads GHL (opportunities, conversations, appointments). Writes nothing to GHL.
Usage: python3 daily_lead_list.py [out.md]"""
import json, subprocess, sys, time, datetime as dt
from zoneinfo import ZoneInfo
L = "oz27FgTyetnlFEnG2O11"; H = "https://services.leadconnectorhq.com"; ET = ZoneInfo("America/New_York")
PIPES = ["Massage Therapy Pipeline", "Facial services pipeline", "Wax Services", "Lash Services", "Permanent Make Up",
         "Lymphatic Clients Pipeline", "Lymphatic lead form meta ads", "Body Contouring services"]
# old stage names -> new 8-stage key
STAGE = {"new lead": "new", "didn't respond (day 0-2)": "d02", "didn't respond": "d02", "contacted first time": "d02",
         "contacted": "d02", "responded but needs follow up": "resp", "responded but need follow up": "resp",
         "responde & needs follow": "resp", "needs follow up": "resp", "no reply - 1 week follow up": "w1",
         "didn't responde": "w1", "proposal sent": "w1", "no reply - 2 weeks follow up": "w2", "new booking": "booked",
         "new book": "booked", "closed": "booked", "no response - nurture": "nurture", "didn't book": "nurture",
         "lost & can't contact": "lost", "lost & cant contact": "lost"}
SERVICE = {"Massage Therapy Pipeline": "massage", "Facial services pipeline": "facial", "Wax Services": "waxing",
           "Lash Services": "lash & brow", "Permanent Make Up": "permanent makeup", "Lymphatic Clients Pipeline": "lymphatic",
           "Lymphatic lead form meta ads": "lymphatic", "Body Contouring services": "body contouring"}

def get(path, v="2021-07-28"):
    for _ in range(4):
        r = subprocess.run(["curl", "-sS", "-H", "Version: " + v, H + path], capture_output=True, text=True).stdout
        try: return json.loads(r)
        except Exception: time.sleep(2)
    return {}

now = dt.datetime.now(dt.timezone.utc)
def ts(x):
    if x is None: return None
    if isinstance(x, (int, float)): return dt.datetime.fromtimestamp(x / 1000, dt.timezone.utc)
    return dt.datetime.fromisoformat(x.replace("Z", "+00:00"))
def ago(t):
    h = (now - t).total_seconds() / 3600
    return f"{h:.0f} h" if h < 48 else f"{h/24:.0f} days"

pipes = [p for p in get(f"/opportunities/pipelines?locationId={L}")["pipelines"] if p["name"] in PIPES]
rows = []
for p in pipes:
    sname = {s["id"]: s["name"] for s in p["stages"]}
    after = ""
    while True:
        d = get(f"/opportunities/search?location_id={L}&pipeline_id={p['id']}&status=open&limit=100{after}")
        for o in d.get("opportunities", []):
            key = STAGE.get(sname.get(o["pipelineStageId"], "").lower().replace("–", "-"), "?")
            if key in ("nurture", "lost", "booked"): continue
            rows.append((p["name"], sname.get(o["pipelineStageId"]), key, o))
        m = d.get("meta", {})
        if not m.get("nextPage"): break
        after = f"&startAfter={m['startAfter']}&startAfterId={m['startAfterId']}"

out = {k: [] for k in ["book", "new", "resp", "d02", "w1", "w2", "dnd", "wait", "oldreply", "backlog"]}
OPTOUT = ["remove me", "stop texting", "unsubscribe", "take me off", "stop messaging", "do not contact", "don't contact"]
TEAM_CONTACTS = {"W8A9dHjwVHorYDOFnnKB"}  # "Adriana Sanchez Loyer" = Lalita's own test contact
OLD = 14  # days: anything quiet longer than this is backlog, not today's work
for pname, stage, key, o in rows:
    cid = o["contactId"]; c = o.get("contact") or {}
    name = c.get("name") or o["name"]; svc = SERVICE[pname]
    if "test" in name.lower() or name.lower().startswith("russel cabudbud") or cid in TEAM_CONTACTS: continue  # team tests
    entered = ts(((o.get("stageTime") or {}).get("currentStage") or {}).get("enteredAt")) or ts(o.get("lastStageChangeAt"))
    created = ts(o["createdAt"])
    con = get(f"/contacts/{cid}").get("contact", {})
    if con.get("dnd"): out["dnd"].append((name, pname, stage, "Opted out (DND) → move to Lost & Can't Contact")); continue
    appts = get(f"/contacts/{cid}/appointments", "2021-04-15").get("events", [])
    future = [a for a in appts if a.get("appointmentStatus") not in ("cancelled", "noshow", "invalid")
              and ts(a["startTime"].replace(" ", "T") + ("" if "+" in a["startTime"] or "Z" in a["startTime"] else "-05:00")) > now]
    if future:
        a = future[0]
        out["book"].append((name, pname, stage, f"Has an appointment {a['startTime'][:16]} → move to New Booking")); continue
    convs = get(f"/conversations/search?locationId={L}&contactId={cid}", "2021-04-15").get("conversations", [])
    last_in = last_out = None; opted = False
    for cv in convs[:2]:
        msgs = get(f"/conversations/{cv['id']}/messages?limit=30", "2021-04-15").get("messages", {}).get("messages", [])
        for msg in msgs:
            mt = msg.get("messageType") or ""
            if "ACTIVITY" in mt: continue
            t = ts(msg["dateAdded"])
            body = (msg.get("body") or "").lower()
            if msg.get("direction") == "inbound" and any(w in body for w in OPTOUT): opted = True
            if msg.get("direction") == "inbound" and body.startswith("hello! i filled out your form"): continue  # FB lead-form auto message, not a reply
            if msg.get("direction") == "inbound": last_in = max(filter(None, [last_in, t]))
            elif msg.get("direction") == "outbound" and ("FACEBOOK" in mt or "INSTAGRAM" in mt) \
                    and "our team will contact you" not in body:  # personal Messenger/IG replies (sent from Meta, no GHL user)
                last_out = max(filter(None, [last_out, t]))
            elif msg.get("direction") == "outbound" and msg.get("userId") and msg.get("source") in (None, "app") \
                    and "EMAIL" not in mt:  # promo emails sent from the app are not personal follow-up  # a person on the team, not an automation
                last_out = max(filter(None, [last_out, t]))
    if opted:
        out["dnd"].append((name, pname, stage, "Asked to be removed (\"remove me\" / \"stop\") → mark DND, move to Lost & Can't Contact")); continue
    phone = c.get("phone") or con.get("phone") or ""
    info = f"{name} ({phone}) · {pname} · in “{stage}” {ago(entered) if entered else ''}"
    last_any = max(filter(None, [last_in, last_out, created]))
    if last_in and (not last_out or last_in > last_out) and (now - last_in).days > OLD:
        out["oldreply"].append((name, pname, stage, f"{info} · replied {ago(last_in)} ago and never got an answer → one checking-back text (Opener 3 wording), then 1-week stage")); continue
    if not (last_in and (not last_out or last_in > last_out)) and (now - last_any).days > OLD and key in ("new", "d02", "w1", "resp"):
        out["backlog"].append((name, pname, stage, f"{info} · quiet {ago(last_any)} → move to No Response – Nurture")); continue
    if last_in and (not last_out or last_in > last_out):
        out["resp"].append((name, pname, stage, f"{info} · **replied {ago(last_in)} ago, we owe them an answer** → answer today"
                            + ("" if key == "resp" else ", move to Responded but Needs Follow Up"))); continue
    age = (now - created).total_seconds() / 3600
    if key == "d02" and entered: age = (now - entered).total_seconds() / 3600  # day count starts when first contacted
    if key == "new" and last_out and age > 48:
        out["w1"].append((name, pname, stage, f"{info} · contacted before but card never moved → call (Opener 3), move to No Reply – 2 Weeks Follow Up"))
    elif key == "new":
        out["new"].append((name, pname, stage, f"{info} · came in {ago(created)} ago → call now (Opener 1, or 2 if it's been hours), move to Didn't Respond (Day 0–2)"))
    elif key == "d02":
        if age < 6: out["wait"].append((name, pname, stage, f"{info} · 6–8 h call later today"))
        elif age < 24: out["d02"].append((name, pname, stage, f"{info} · Day 0 → call again (no text)"))
        elif age < 48: out["d02"].append((name, pname, stage, f"{info} · Day 1 → text A2, then call"))
        elif age < 72: out["d02"].append((name, pname, stage, f"{info} · Day 2 → text A3, move to No Reply – 1 Week Follow Up"))
        else: out["w1"].append((name, pname, stage, f"{info} · past day 2 → call (Opener 3, 1-week follow-up), move to No Reply – 2 Weeks Follow Up"))
    elif key == "resp":
        if last_out and (now - last_out).days >= 2:
            out["w1"].append((name, pname, stage, f"{info} · quiet {ago(last_out)} since our answer → send F1-R, move to No Reply – 1 Week Follow Up"))
        elif last_out and (now - last_out).days >= 1:
            out["resp"].append((name, pname, stage, f"{info} · quiet since our answer yesterday → send B1 nudge"))
        else: out["wait"].append((name, pname, stage, f"{info} · we answered recently, wait"))
    elif key == "w1":
        since = (now - (entered or created)).days
        if last_out and entered and last_out > entered: out["wait"].append((name, pname, stage, f"{info} · 1-week follow-up already sent → 2-week one next"))
        elif since >= 0: out["w1"].append((name, pname, stage, f"{info} · call (Opener 3), move to No Reply – 2 Weeks Follow Up"))
    elif key == "w2":
        since = (now - (entered or created)).days
        if last_out and entered and last_out > entered and since >= 7:
            out["w2"].append((name, pname, stage, f"{info} · 2-week message sent, no answer → move to No Response – Nurture"))
        elif not (last_out and entered and last_out > entered):
            out["w2"].append((name, pname, stage, f"{info} · send V1 tip (day 8–10) or F2 final voicemail + text (day 12–14)"))
        else: out["wait"].append((name, pname, stage, f"{info} · final message sent, wait"))
    else:
        out["wait"].append((name, pname, stage, f"{info} · unknown stage"))

T = {"book": "✅ Already booked: move to New Booking", "dnd": "⛔ Opted out: move to Lost & Can't Contact",
     "resp": "1. They replied: answer today", "new": "2. New leads: call now", "d02": "3. Day 0–2 follow-ups due today",
     "w1": "4. 1-week follow-ups due", "w2": "5. 2-week follow-ups / move to Nurture", "wait": "Waiting (nothing due today)",
     "oldreply": "6. Old replies never answered (one-time cleanup)", "backlog": "7. Backlog: quiet over 2 weeks → move to No Response – Nurture (one-time cleanup)"}
today = now.astimezone(ET).strftime("%A, %b %d, %Y %I:%M %p ET")
lines = [f"# Daily lead list – {today}", "", "Texts and scripts: see the follow-up process (section 4). Texts 9 AM – 8 PM, max 1 a day.", ""]
for k in ["resp", "new", "d02", "w1", "w2", "book", "dnd", "oldreply", "backlog", "wait"]:
    lines.append(f"## {T[k]} ({len(out[k])})")
    for r in out[k]:
        lines.append(f"- {r[3] if k not in ('book','dnd') else f'{r[0]} · {r[1]} · in “{r[2]}” · {r[3]}'}")
    lines.append("")
text = "\n".join(lines)
open(sys.argv[1] if len(sys.argv) > 1 else "daily_lead_list.md", "w").write(text)
print({k: len(v) for k, v in out.items()}, "cards:", len(rows))
