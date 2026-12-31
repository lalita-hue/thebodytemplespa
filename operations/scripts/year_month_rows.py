"""2026 rebuild: build tracker rows (December layout, A..U) for one past month from saved GHL pulls (read-only).
Usage: python3 year_month_rows.py YYYY-MM DATADIR  -> DATADIR/rows_YYYY-MM.json + summary on stdout.
Inputs in DATADIR (made by the year pull scripts): year_contacts.json, year_cappts.json (contact -> appointments),
year_events.json, all_tx2.json, year_orders.json, year_opps.json, year_pipelines.json, year_subs.json, year_msgs.json.
Rules (Lalita, Dec 30-31, 2026): one row per lead (contact created that month, spam/tests/applicants/intake-only guests
left out) and one row per done visit; past months are NUMBERS ONLY: N (therapist) stays blank, therapist goes in T;
a GHL appointment that is confirmed/showed and in the past = done; cancelled/no-show/invalid = not done."""
import json,sys,collections,datetime as dt,re
from zoneinfo import ZoneInfo
ET=ZoneInfo("America/New_York");month=sys.argv[1];D=sys.argv[2].rstrip("/")+"/"
J=lambda f:json.load(open(D+f))
C=J("year_contacts.json");CA=J("year_cappts.json");EV=J("year_events.json");TX=J("all_tx2.json")
OR=J("year_orders.json");OP=J("year_opps.json");PI={p["id"]:p["name"] for p in J("year_pipelines.json")}
try: MS=J("year_msgs.json")
except Exception: MS={}
USERS={"0HOBgrOWiZcEsQTJfW7F":"Adam","okHTaQE5BnJLGV2nmymL":"Ann","HQBHPOJjwfn4aqOdFCCo":"Elvira","PQNgnHiiBOm4QsPyLqkW":"Kira",
 "l9RzLvtlZA2vYqYLhGIM":"Lalita","gszFoEKVK6cxXYTyuWAI":"Malynda","P2px2IsTpgbpAgd5A575":"Marty","GsYbT3st89lCZ9br97vA":"Georgina"}
et=lambda iso:dt.datetime.fromisoformat(iso.replace("Z","+00:00")).astimezone(ET)
md=lambda d:d.strftime("%m/%d/%Y")
today=dt.datetime.now(ET).date()
byid={c["id"]:c for c in C}
SUBS=collections.defaultdict(list)
for s in J("year_subs.json"): SUBS[s.get("contactId")].append(s)
OPS=collections.defaultdict(list)
for o in OP: OPS[o.get("contactId")].append(o)
minute=collections.Counter(x["dateAdded"][:16] for x in C)
def lead_ok(x):
    tags=[t.lower() for t in x.get("tags") or []];src=(x.get("source") or "").lower().replace("\xa0"," ")
    if x["id"]=="W8A9dHjwVHorYDOFnnKB": return False
    if any(t in ("save as spam","spam likely","massage therapist") for t in tags): return False
    if any(s in src for s in ("spa experience feedback","intake form","massage intake","lymphatic intake","mobile massage therapist")): return False
    if not (x.get("phone") or x.get("email")): return False
    if not src and (minute[x["dateAdded"][:16]]>15 or any(t.startswith("warm up") for t in tags)): return False
    n=(x.get("firstName") or "")+" "+(x.get("lastName") or "")
    if re.search(r"\btest\b",n.lower()): return False
    return True
def cat_of(text):
    t=text.lower()
    if "webinar" in t or "acne" in t: return "Gut-Skin Connection Webinar","Acne & Skin Program"
    if "anxiety" in t or "depres" in t: return "Treatment Plan – Anxiety & Depression","Massage Therapy"
    if "chronic pain" in t: return "Treatment Plan – Chronic Pain","Massage Therapy"
    if "reproduct" in t or "womb" in t or "steam" in t: return "Treatment Plan – Women's Reproductive Health","Massage Therapy"
    if "permanent" in t or "pmu" in t or "brow design" in t: return "Permanent Makeup","Permanent Makeup"
    if "body cont" in t or "countor" in t or "sculpt" in t and "lymph" not in t or "lipo" in t: return "Body Sculpting & Contouring","Body Sculpting & Contouring"
    if "lash" in t: return "Lash Services","Esthetics"
    if "wax" in t: return "Waxing","Esthetics"
    if "facial" in t or "esthetic" in t or "skin" in t or "dermaplan" in t or "peel" in t: return "Facial","Esthetics"
    if "lymph" in t: return "Lymphatic Drainage","Lymphatic Manual Drainage"
    if "gift" in t: return "Gift Card","Gift Card"
    if "reiki" in t: return "Reiki","Reiki Therapy"
    if "glp" in t or "feminine gut" in t or "reset" in t or "gut audit" in t: return "Feminine Gut / 7-Day Reset","Feminine Gut Program"
    if "cacao" in t: return "Cacao Ceremony","Events"
    if "couples" in t: return "Couples Massage","Massage Therapy"
    if "massage" in t or "deep" in t or "swedish" in t or "first time" in t: return "Massage","Massage Therapy"
    return "",""
def source_of(x):
    a=x.get("attributionSource") or {};src=(x.get("source") or "").replace("\xa0"," ").strip();sl=src.lower()
    tags=[t.lower() for t in x.get("tags") or []];url=(a.get("url") or "")+" "+(a.get("utmContent") or "")
    us=(a.get("utmSource") or "").lower();um=(a.get("utmMedium") or "").lower();med=(a.get("medium") or "").lower()
    pip=[PI.get(o.get("pipelineId"),"") for o in OPS[x["id"]]]
    if "webinar" in sl or "webinar_opt" in tags: return "Facebook","Gut-Skin Webinar (Wojo) – Facebook ad"
    if a.get("gclid") or us in ("google_ads","googleads") or um=="cpc": return "Google Ads",src or "Google Ads"
    if "google ad" in sl: return "Website",src+" (no click id)"
    if us in ("fb_ad","facebook") or a.get("sessionSource")=="Paid Social" or sl=="facebook" or any("meta ads" in p.lower() for p in pip): return "Facebook",src or (pip[0] if pip else "Facebook ad")
    if "gmb" in url.lower() or "gmb" in us or "organic lead gmb listing" in tags: return "Google Business Profile",src or "Google listing"
    if "classpass" in sl or any("classpass" in t for t in tags): return "ClassPass","ClassPass"
    if sl=="payment_link" or "gift card" in sl: return "Gift Card",src
    if med=="instagram" or us=="ig": return "IG","Instagram"
    if med=="facebook": return "Facebook","Facebook Messenger"
    if med in ("form","chat_widget","calendar","order_form") or sl=="service_booking": return "Website",src or ("Chat widget" if med=="chat_widget" else "Online booking calendar")
    if "name via lookup" in tags or "couldn't find caller name" in tags or med=="conversation": return "Phone","Phone call / text"
    if med in ("manual","crm ui"): return "Other","Added by hand in GHL"
    return "Other",src or "Unknown"
def msgs(cid):
    m=MS.get(cid)
    if m is None: return None,None
    auto=re.compile(r"(filled out your form|our team will contact|reply stop|appointment (is )?(confirmed|reminder)|thank you for (booking|your purchase))",re.I)
    inb=[x for x in m if x[0]=="inbound" and x[1] not in ("TYPE_CALL",) and not re.match(r"^(liked|loved|emphasized) ",x[3] or "",re.I) and not auto.search(x[3] or "")]
    outb=[x for x in m if x[0]=="outbound"]
    return ("Yes" if inb else "No"),("Yes" if outb else "No")
# --- visits ---
appts={}
for cid,lst in CA.items():
    for a in lst: appts[a["id"]]=a
for a in EV: appts.setdefault(a["id"],a)
BAD=re.compile(r"(interview|meeting|podcast|lunch|team|training|block|busy|test)",re.I)
def done(a):
    d=a["startTime"][:10]
    return a.get("appointmentStatus") in ("showed","confirmed") and not a.get("deleted") and d<=today.isoformat()
allv=sorted([a for a in appts.values() if a["startTime"][:4]=="2026" and done(a) and not BAD.search(a.get("title") or "")],key=lambda a:a["startTime"])
visits=[a for a in allv if a["startTime"][:7]==month]
# payments by contact
pay=collections.defaultdict(list)
for t in TX:
    if t.get("status")=="succeeded" and (t.get("createdAt") or "")[:4]=="2026": pay[t.get("contactId")].append(t)
used=set();claim={}
def pay_for(cid,day):
    best=[]
    for t in pay[cid]:
        if t["_id"] in used: continue
        d=et(t["createdAt"]).date();dd=(d-day).days
        if -45<=dd<=3: best.append((abs(dd),t))
    best.sort(key=lambda z:z[0])
    if not best: return None
    t=best[0][1];used.add(t["_id"]);return t
for a in allv:
    t=pay_for(a.get("contactId"),dt.date.fromisoformat(a["startTime"][:10]))
    if t: claim[a["id"]]=t
rows=[];leadrow={}
for x in sorted(C,key=lambda c:c["dateAdded"]):
    d=et(x["dateAdded"])
    if d.strftime("%Y-%m")!=month or not lead_ok(x): continue
    F,U=source_of(x)
    txt=" ".join([x.get("source") or ""]+(x.get("tags") or [])+[PI.get(o.get("pipelineId"),"") for o in OPS[x["id"]]]+[s.get("name","")+" "+json.dumps(s.get("others",{}).get("eventData",{}).get("page",{})) for s in SUBS[x["id"]][:1]])
    G,H=cat_of(txt)
    I,Jc=msgs(x["id"])
    dnd=any(v.get("status")=="active" for v in (x.get("dndSettings") or {}).values()) or x.get("dnd")
    name=" ".join([(x.get("firstName") or "").strip(),(x.get("lastName") or "").strip()]).strip().title() or (x.get("email") or x.get("phone"))
    r=[md(d),"New Client",name,"","",F,G,H,I or "",Jc or "","No","Opted out (DND)" if dnd else "","","","","","","","","",U]
    if "webinar" in U.lower(): r[11]=r[11] or ("Attended webinar, no purchase yet" if "attended" in [t.lower() for t in x.get("tags") or []] else "Did not attend webinar")
    leadrow[x["id"]]=len(rows);rows.append(r)
# gift card / payment-link buyers among leads: mark bought
for cid,i in leadrow.items():
    for t in pay[cid]:
        if et(t["createdAt"]).strftime("%Y-%m")==month and (t.get("entitySourceType")=="payment_link" or "gift" in (t.get("entitySourceName") or "").lower()):
            if t["_id"] in used: continue
            rows[i][10]="Yes";rows[i][12]=(rows[i][12] or 0)+t["amount"];rows[i][11]="";used.add(t["_id"])
first_visit_any={}
for a in appts.values():
    if done(a) and a.get("contactId"): first_visit_any[a["contactId"]]=min(first_visit_any.get(a["contactId"],"9"),a["startTime"][:10])
for a in sorted(visits,key=lambda a:a["startTime"]):
    cid=a.get("contactId");day=dt.date.fromisoformat(a["startTime"][:10])
    title=a.get("title") or "";parts=[p.strip() for p in title.split(" - ")]
    who=parts[0] if parts else "";svc=" - ".join(parts[1:]) or title
    G,H=cat_of(svc or title)
    t=claim.get(a["id"]);M="";P="";S="";note=[]
    if t:
        M=t["amount"];o=OR.get(t.get("entityId") or "",{})
        tip=o.get("tip") or 0
        if isinstance(tip,dict): tip=tip.get("amount") or tip.get("value") or 0
        if tip: S=tip;P=round(M-tip,2)
        else: P=M
        pt=t.get("paymentProviderType") or ""
        if pt=="manual": note.append("cash")
        if pt=="gift_card": note.append("paid with gift card")
        items="; ".join(f"{n} ${p}" for n,p,q in o.get("items",[])[:3])
        if items: note.append("items: "+items)
    else: note.append("no GHL payment found (ClassPass / package / membership / unpaid)")
    th=USERS.get(a.get("assignedUserId"),"")
    note.insert(0,f"Done by {th}" if th else "Therapist not in GHL (likely Julia/Elvira for massage, Mabry for esthetics)")
    note.append("numbers only, not payroll")
    fv=first_visit_any.get(cid,"")
    B="New Client" if fv[:10]==a["startTime"][:10] else "Repeat Client"
    if cid in leadrow and not rows[leadrow[cid]][3]:
        r=rows[leadrow[cid]];r[3]=md(day);r[4]="";r[10]="Yes";r[11]="";r[14]=svc;r[15]=P;r[12]=M;r[18]=S;r[19]="; ".join(note)
        if not r[6]: r[6],r[7]=G,H
        continue
    k=byid.get(cid) or {}
    rows.append(["",B,who.title() or " ".join([k.get("firstName") or "",k.get("lastName") or ""]).strip(),md(day),"","Repeat Client" if B=="Repeat Client" else "","",H,"","","Yes","",M,"",svc,P,"","",S,"; ".join(note),"Visit (no lead row this month)"])
# leftover payments in the month not tied to a visit (gift cards, packages, deposits for later visits)
for cid,lst in pay.items():
    for t in lst:
        if t["_id"] in used or et(t["createdAt"]).strftime("%Y-%m")!=month: continue
        k=byid.get(cid) or {};n=t.get("contactName") or " ".join([k.get("firstName") or "",k.get("lastName") or ""])
        G,H=cat_of((t.get("entitySourceName") or "")+" "+" ".join(x[0] for x in OR.get(t.get("entityId") or "",{}).get("items",[])))
        rows.append(["","Repeat Client" if cid not in leadrow else "New Client",n.title(),"","","",G or (t.get("entitySourceName") or ""),H,"","","Yes","",t["amount"],"","","","","","",f"Payment {md(et(t['createdAt']))} not tied to a visit this month ({t.get('entitySourceType')}: {t.get('entitySourceName')})","Payment only"])
json.dump(rows,open(D+f"rows_{month}.json","w"),ensure_ascii=False)
L=[r for r in rows if r[0]];V=[r for r in rows if r[3]]
print(month,"rows",len(rows),"| leads",len(L),"booked/bought",sum(r[10]=="Yes" for r in L),"| done visits",len(V),
 "| collected",round(sum(r[12] for r in rows if isinstance(r[12],(int,float))),2))
print("lead sources",collections.Counter(r[5] for r in L).most_common())
print("lead categories",collections.Counter(r[7] for r in L).most_common())
