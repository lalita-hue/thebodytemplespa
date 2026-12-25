"""Georgina's daily lead list: who is due today in each spa pipeline, and what to send.
Reads GHL (opportunities, conversations, appointments). Writes nothing to GHL.
Usage: python3 daily_lead_list.py [out.md]"""
import json, subprocess, sys, time, datetime as dt
from zoneinfo import ZoneInfo
L = "oz27FgTyetnlFEnG2O11"; H = "https://services.leadconnectorhq.com"; ET = ZoneInfo("America/New_York")
PIPES = ["Massage Therapy Pipeline", "Facial services pipeline", "Wax Services", "Lash Services", "Permanent Make Up",
         "Lymphatic Clients Pipeline", "Lymphatic lead form meta ads", "Body Contouring services",
         "ANXIETY & DEPRESSION TREATMENT PLAN", "CHRONIC PAIN TREATMENT PLAN", "WOMEN'S REPRODUCTIVE HEALTH TREATMENT PLAN"]
# old stage names -> new 8-stage key
STAGE = {"new lead": "new", "didn't respond (day 0-2)": "d02", "didn't respond": "d02", "contacted first time": "d02",
         "contacted": "d02", "responded but needs follow up": "resp", "responded but need follow up": "resp",
         "responde & needs follow": "resp", "needs follow up": "resp", "no reply - 1 week follow up": "w1",
         "didn't responde": "w1", "proposal sent": "w1", "no reply - 2 weeks follow up": "w2", "new booking": "booked",
         "new book": "booked", "closed": "booked", "no response - nurture": "nurture", "didn't book": "nurture",
         "lost & can't contact": "lost", "lost & cant contact": "lost"}
SERVICE = {"Massage Therapy Pipeline": "massage", "Facial services pipeline": "facial", "Wax Services": "waxing",
           "Lash Services": "lash & brow", "Permanent Make Up": "permanent makeup", "Lymphatic Clients Pipeline": "lymphatic",
           "Lymphatic lead form meta ads": "lymphatic", "Body Contouring services": "body contouring",
           "ANXIETY & DEPRESSION TREATMENT PLAN": "anxiety & depression plan", "CHRONIC PAIN TREATMENT PLAN": "chronic pain plan",
           "WOMEN'S REPRODUCTIVE HEALTH TREATMENT PLAN": "women's reproductive plan"}
# services.py key per pipeline, for the pre-filled texts
SKEY = {"Massage Therapy Pipeline": "massage", "Facial services pipeline": "facial", "Wax Services": "wax", "Lash Services": "lash",
        "Permanent Make Up": "pmu", "Lymphatic Clients Pipeline": "lymph", "Lymphatic lead form meta ads": "lymph",
        "Body Contouring services": "body", "ANXIETY & DEPRESSION TREATMENT PLAN": "anx", "CHRONIC PAIN TREATMENT PLAN": "pain",
        "WOMEN'S REPRODUCTIVE HEALTH TREATMENT PLAN": "womb"}
import os as _os
sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), ".."))
from services import S as SV
REVIVE_PER_DAY = 15
def first(n): return (n or "").split(" ")[0].title() or "[Name]"
def texts(key, name, generic=False):
    d = SV.get(key, SV["massage"]); n = first(name)
    if generic:
        r1 = f"Hi {n}, this is just [your name] from The Body Temple here in Athens. A while ago you reached out to us through our website. I don't want to assume anything… are you still looking for some help to feel better in your body?"
        r2 = f"Hi {n}, this is [your name] from The Body Temple Spa here in Athens. I know we haven't been able to connect. You reached out to us through our website, and we haven't heard back from you. Are you still wanting help, or should I close your file now?"
    else:
        r1 = f"Hi {n}, this is just [your name] from The Body Temple here in Athens. A while ago you reached out to us about {d['svc']}. I don't want to assume anything… have you found what you were looking for, or are you still looking for help with {d['wf']}?"
        r2 = f"Hi {n}, this is [your name] from The Body Temple Spa here in Athens. I know we haven't been able to connect. You reached out to us for {d['svc']}, and we haven't heard back from you. Are you still wanting help, or should I close your file now?"
    return {"A2": f"Hi {n}, good morning! This is just [your name] from The Body Temple, here in Athens. I know you really wanted to {d['problem']}. I'm sorry we couldn't connect. May I know if you were able to get that taken care of, or {d.get('a2end','are you still needing to care for yourself')}?",
            "A3": f"Hi {n}, just making sure that we are able to help best. {d['a3']}",
            "F2": f"Hi {n}, I tried to reach you a few times about your {d['short']} but didn't hear back from you… How would you like to go from here? 💛",
            "O1": f"Opener 1: \"Hi {n}, this is just [your name] from The Body Temple Spa. I saw you put your information to possibly receive {d['svc']}. May I know how I can help make your day better today? {d['oq']}\"",
            "O3": f"Opener 3: \"{n}? This is just [your name] from The Body Temple here in Athens. I saw you wanted {d['svc']} a little while ago. I don't want to assume anything… have you found what you were looking for, or are you still looking for help to {d['problem']}?\"",
            "R1": r1, "R2": r2}
def no_texts(con):  # whole-contact DND, or SMS opted out by a STOP reply (GHL keeps that per channel, dnd stays False)
    return bool(con.get("dnd")) or ((con.get("dndSettings") or {}).get("SMS") or {}).get("status") in ("active", "permanent")
def say(t): return f"\n    > {t}"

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
rows = []; nrows = []
for p in pipes:
    sname = {s["id"]: s["name"] for s in p["stages"]}
    after = ""
    while True:
        d = get(f"/opportunities/search?location_id={L}&pipeline_id={p['id']}&status=open&limit=100{after}")
        for o in d.get("opportunities", []):
            key = STAGE.get(sname.get(o["pipelineStageId"], "").lower().replace("–", "-"), "?")
            if key == "nurture": nrows.append((p["name"], sname.get(o["pipelineStageId"]), key, o)); continue
            if key in ("lost", "booked"): continue
            rows.append((p["name"], sname.get(o["pipelineStageId"]), key, o))
        m = d.get("meta", {})
        if not m.get("nextPage"): break
        after = f"&startAfter={m['startAfter']}&startAfterId={m['startAfterId']}"

CUR = {}
class Bucket(list):  # remembers which card each entry is about, for the JSON dump
    def append(self, item): super().append(tuple(item) + (CUR.get("id"), CUR.get("pid"), CUR.get("cid")))
out = {k: Bucket() for k in ["book", "new", "resp", "d02", "w1", "w2", "dnd", "wait", "oldreply", "backlog", "rev", "revlost"]}
OPTOUT = ["remove me", "stop texting", "unsubscribe", "take me off", "stop messaging", "do not contact", "don't contact"]
TEAM_CONTACTS = {"W8A9dHjwVHorYDOFnnKB"}  # "Adriana Sanchez Loyer" = Lalita's own test contact
OLD = 14  # days: anything quiet longer than this is backlog, not today's work
for pname, stage, key, o in rows:
    CUR.update(id=o["id"], pid=o["pipelineId"], cid=o["contactId"])
    cid = o["contactId"]; c = o.get("contact") or {}
    name = c.get("name") or o["name"]; svc = SERVICE[pname]; TX = texts(SKEY[pname], name)
    if "test" in name.lower() or name.lower().startswith("russel cabudbud") or cid in TEAM_CONTACTS: continue  # team tests
    entered = ts(((o.get("stageTime") or {}).get("currentStage") or {}).get("enteredAt")) or ts(o.get("lastStageChangeAt"))
    con = get(f"/contacts/{cid}").get("contact", {})
    created = min(filter(None, [ts(o["createdAt"]), ts(con.get("dateAdded"))]))  # a card added later keeps the lead's real date
    if no_texts(con): out["dnd"].append((name, pname, stage, "Opted out (DND) → move to Lost & Can't Contact")); continue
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
            if msg.get("direction") == "inbound" and (any(w in body for w in OPTOUT) or body.strip(" .!") == "stop"): opted = True
            if msg.get("direction") == "inbound" and body.startswith("hello! i filled out your form"): continue
            if msg.get("direction") == "inbound" and body.startswith(("liked “", "loved “", "liked \"", "loved \"", "emphasized “", "laughed at “")): continue  # tapback reaction, not a reply  # FB lead-form auto message, not a reply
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
        out["new"].append((name, pname, stage, f"{info} · came in {ago(created)} ago → call now (Opener 1, or 2 if it's been hours), move to Didn't Respond (Day 0–2)" + say(TX["O3"] if age > 24 * 7 else TX["O1"])))
    elif key == "d02":
        if age < 6: out["wait"].append((name, pname, stage, f"{info} · 6–8 h call later today"))
        elif age < 24: out["d02"].append((name, pname, stage, f"{info} · Day 0 → call again (no text)"))
        elif age < 48: out["d02"].append((name, pname, stage, f"{info} · Day 1 → text A2, then call" + say(TX["A2"])))
        elif age < 72: out["d02"].append((name, pname, stage, f"{info} · Day 2 → text A3, move to No Reply – 1 Week Follow Up" + say(TX["A3"])))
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
        elif since >= 0: out["w1"].append((name, pname, stage, f"{info} · call (Opener 3), move to No Reply – 2 Weeks Follow Up" + say(TX["O3"])))
    elif key == "w2":
        since = (now - (entered or created)).days
        if last_out and entered and last_out > entered and since >= 7:
            out["w2"].append((name, pname, stage, f"{info} · 2-week message sent, no answer → move to No Response – Nurture"))
        elif not (last_out and entered and last_out > entered):
            out["w2"].append((name, pname, stage, f"{info} · send V1 tip (day 8–10) or F2 final voicemail + text (day 12–14)" + say(TX["F2"])))
        else: out["wait"].append((name, pname, stage, f"{info} · final message sent, wait"))
    else:
        out["wait"].append((name, pname, stage, f"{info} · unknown stage"))

# Revives (No Response – Nurture): R1 = 1 month after our last text, R2 = 3 months after R1, no reply to R2 in 24 h → Lost.
# Detected from our own message text, so nothing extra to tag. Oldest first, max REVIVE_PER_DAY a day.
nrows.sort(key=lambda r: r[3].get("lastStageChangeAt") or r[3]["createdAt"])
for pname, stage, key, o in nrows:
    CUR.update(id=o["id"], pid=o["pipelineId"], cid=o["contactId"])
    if len(out["rev"]) >= REVIVE_PER_DAY: break
    cid = o["contactId"]; c = o.get("contact") or {}; name = c.get("name") or o["name"]
    if "test" in name.lower() or cid in TEAM_CONTACTS: continue
    con = get(f"/contacts/{cid}").get("contact", {})
    if no_texts(con) or not (c.get("phone") or con.get("phone")): continue  # can't text without a phone
    convs = get(f"/conversations/search?locationId={L}&contactId={cid}", "2021-04-15").get("conversations", [])
    last_text = last_in = r1 = r2 = None
    for cv in convs[:2]:
        for msg in get(f"/conversations/{cv['id']}/messages?limit=40", "2021-04-15").get("messages", {}).get("messages", []):
            mt = msg.get("messageType") or ""; t = ts(msg["dateAdded"]); body = (msg.get("body") or "").lower()
            if msg.get("direction") == "inbound" and "CALL" not in mt and "ACTIVITY" not in mt: last_in = max(filter(None, [last_in, t]))
            if msg.get("direction") == "outbound" and mt in ("TYPE_SMS", "TYPE_FACEBOOK", "TYPE_INSTAGRAM", "TYPE_WHATSAPP"):
                last_text = max(filter(None, [last_text, t]))
                if "a while ago you reached out to us" in body: r1 = max(filter(None, [r1, t]))
                if "should i close your file" in body: r2 = max(filter(None, [r2, t]))
    if last_in and last_text and last_in > last_text:
        out["resp"].append((name, pname, stage, f"{name} · {pname} · in Nurture · **replied {ago(last_in)} ago** → answer today, move to Responded but Needs Follow Up")); continue
    generic = (o.get("source") or "").startswith("Revive batch")
    TX = texts(SKEY[pname], name, generic)
    info = f"{name} ({c.get('phone') or con.get('phone') or ''}) · {pname} · in Nurture"
    since = (now - (last_text or ts(o.get("lastStageChangeAt")) or ts(o["createdAt"]))).days
    if r2:
        if (now - r2).total_seconds() > 24 * 3600: out["revlost"].append((name, pname, stage, f"{info} · no reply to Revive 2 → move to Lost & Can't Contact"))
        continue
    if len(out["rev"]) >= REVIVE_PER_DAY: continue
    if r1 and (now - r1).days >= 90: out["rev"].append((name, pname, stage, f"{info} · Revive 1 sent {ago(r1)} ago → send Revive 2" + say(TX["R2"])))
    elif not r1 and since >= 30: out["rev"].append((name, pname, stage, f"{info} · last text {ago(last_text) if last_text else 'never'} → send Revive 1" + say(TX["R1"])))

T = {"book": "✅ Already booked: move to New Booking", "dnd": "⛔ Opted out: move to Lost & Can't Contact",
     "resp": "1. They replied: answer today", "new": "2. New leads: call now", "d02": "3. Day 0–2 follow-ups due today",
     "w1": "4. 1-week follow-ups due", "w2": "5. 2-week follow-ups / move to Nurture", "wait": "Waiting (nothing due today)",
     "oldreply": "6. Old replies never answered (one-time cleanup)", "backlog": "7. Backlog: quiet over 2 weeks → move to No Response – Nurture (one-time cleanup)",
     "rev": f"8. Revive batch (max {REVIVE_PER_DAY} a day): stay in Nurture unless they reply", "revlost": "9. No reply to Revive 2 → move to Lost & Can't Contact"}
today = now.astimezone(ET).strftime("%A, %b %d, %Y %I:%M %p ET")
lines = [f"# Daily lead list – {today}", "", "Texts and scripts: see the follow-up process (section 4). Texts 9 AM – 8 PM, max 1 a day.", ""]
for k in ["resp", "new", "d02", "w1", "w2", "book", "dnd", "oldreply", "backlog", "rev", "revlost", "wait"]:
    lines.append(f"## {T[k]} ({len(out[k])})")
    for r in out[k]:
        link = f"[open in GHL](https://app.gohighlevel.com/v2/location/oz27FgTyetnlFEnG2O11/contacts/detail/{r[-1]})" if r[-1] else ""
        body = r[3] if k not in ('book','dnd') else f'{r[0]} · {r[1]} · in “{r[2]}” · {r[3]}'
        if k not in ('book','dnd') and body.startswith(r[0]): body = f"**{r[0]}**" + body[len(r[0]):]
        lines.append(f"- {body} · {link}" if "\n" not in body else f"- {body.split(chr(10),1)[0]} · {link}\n{body.split(chr(10),1)[1]}")
    lines.append("")
text = "\n".join(lines)
import json as _json
_json.dump({k: [list(r) for r in v] for k, v in out.items()},
           open((sys.argv[1] if len(sys.argv) > 1 else "daily_lead_list.md").rsplit(".", 1)[0] + ".json", "w"))
open(sys.argv[1] if len(sys.argv) > 1 else "daily_lead_list.md", "w").write(text)
print({k: len(v) for k, v in out.items()}, "cards:", len(rows))
