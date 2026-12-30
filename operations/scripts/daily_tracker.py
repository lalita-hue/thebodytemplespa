"""Daily lead/payroll tracker pull (read-only). Usage: python3 daily_tracker.py [YYYY-MM-DD]  (Eastern date, default today)
Prints: new leads (contacts + opportunities created), appointments that day, bookings created that day,
payments that day (with tips), and inbound conversations. Claude turns this into tracker rows; writes only after Lalita approves."""
import json,subprocess,sys,datetime as dt
from zoneinfo import ZoneInfo
ET=ZoneInfo("America/New_York");L="oz27FgTyetnlFEnG2O11";H="https://services.leadconnectorhq.com"
SKIP={"W8A9dHjwVHorYDOFnnKB"}  # Lalita's test contact
def get(p,v="2021-07-28",method="GET",body=None):
    cmd=["curl","-sS","-X",method,"-H","Version: "+v,"-H","Content-Type: application/json",H+p]
    if body: cmd+=["-d",json.dumps(body)]
    try: return json.loads(subprocess.run(cmd,capture_output=True,text=True).stdout or "{}")
    except Exception: return {}
day=dt.date.fromisoformat(sys.argv[1]) if len(sys.argv)>1 else dt.datetime.now(ET).date()
s=dt.datetime.combine(day,dt.time(),ET);e=s+dt.timedelta(days=1)
A=s.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ");B=e.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
ms=lambda d:int(d.timestamp()*1000)
et=lambda iso:dt.datetime.fromisoformat(iso.replace("Z","+00:00")).astimezone(ET).strftime("%m/%d %I:%M %p") if iso else ""
users={u["id"]:u["name"] for u in get(f"/users/?locationId={L}")["users"]}
pipes={p["id"]:(p["name"],{x["id"]:x["name"] for x in p["stages"]}) for p in get(f"/opportunities/pipelines?locationId={L}")["pipelines"]}
cname={}
def contact(cid):
    if cid not in cname:
        c=get(f"/contacts/{cid}").get("contact",{})
        cname[cid]=c
    return cname[cid]
print(f"# Daily tracker pull · {day} (Eastern)\n")
print("## New contacts")
d=get("/contacts/search","2021-07-28","POST",{"locationId":L,"pageLimit":100,"filters":[{"field":"dateAdded","operator":"range","value":{"gt":A,"lt":B}}]})
for c in sorted(d.get("contacts",[]),key=lambda c:c["dateAdded"]):
    if c["id"] in SKIP: continue
    print(f"- {et(c['dateAdded'])} | {c.get('firstName','')} {c.get('lastName','')} | src={c.get('source')} | tags={c.get('tags')} | {c.get('phone')} {c.get('email')} | {c['id']}")
print("\n## Opportunities created")
o=get(f"/opportunities/search?location_id={L}&limit=100&date={day.strftime('%m-%d-%Y')}&order=added_desc")
for x in get(f"/opportunities/search?location_id={L}&limit=100&order=added_desc").get("opportunities",[]):
    if A<=x.get("createdAt","")<B and x["contactId"] not in SKIP:
        pn,st=pipes.get(x["pipelineId"],("?",{}))
        print(f"- {et(x['createdAt'])} | {x['name']} | {pn} / {st.get(x['pipelineStageId'])} | source={x.get('source')} | {x['contactId']}")
print("\n## Appointments")
ev={}
for uid in users:
    for x in get(f"/calendars/events?locationId={L}&userId={uid}&startTime={ms(s-dt.timedelta(days=1))}&endTime={ms(e+dt.timedelta(days=60))}","2021-04-15").get("events",[]): ev[x["id"]]=x
for x in sorted(ev.values(),key=lambda x:x["startTime"]):
    on=x["startTime"][:10]==str(day); new=A<=x.get("dateAdded","")<B
    if (on or new) and x.get("contactId") not in SKIP:
        tag=("TODAY " if on else "")+("BOOKED-TODAY" if new else "")
        print(f"- [{tag.strip()}] {x['startTime'][:16]} | {x['title'][:70]} | {x.get('appointmentStatus')} | {users.get(x.get('assignedUserId'))} | added {et(x.get('dateAdded'))} | {x.get('contactId')}")
print("\n## Payments (amountSummary tip shown when present)")
t=get(f"/payments/transactions?altId={L}&altType=location&startAt={A[:19]}.000Z&endAt={B[:19]}.000Z&limit=100")
for p in sorted(t.get("data",[]),key=lambda p:p["createdAt"]):
    tip="";items=""
    if p.get("entitySourceType") in ("order","calendar") or p.get("entityType")=="order":
        # calendar bookings are orders too: their line items show upgrades / add-ons (e.g. "Scalp Massage Upgrade - 15 min @ 45")
        od=get(f"/payments/orders/{p.get('entityId')}?altId={L}&altType=location"); tip=(od.get("amountSummary") or {}).get("tip","")
        items="; ".join(f"{(i.get('name') or '').split(' - ')[0][:60]} ${(i.get('price') or {}).get('amount')}" for i in od.get("items",[]) or [])
    print(f"- {et(p['createdAt'])} | {p.get('contactName')} | ${p.get('amount')} | {p.get('status')} | {p.get('entitySourceType')}:{p.get('entitySourceName')} | tip={tip} | {p.get('contactId')}"+(f"\n    items: {items}" if items else ""))
print("\n## Inbound conversations (non-automated)")
since=ms(s);allc=[];after=None
while True:
    cs=get(f"/conversations/search?locationId={L}&limit=100&sortBy=last_message_date&sort=desc"+(f"&startAfterDate={after}" if after else ""),"2021-04-15").get("conversations",[])
    if not cs: break
    allc+=cs;after=cs[-1]["lastMessageDate"]
    if after<since: break
for c in allc:
    if c["lastMessageDate"]<since or c["contactId"] in SKIP: continue
    m=get(f"/conversations/{c['id']}/messages?limit=40","2021-04-15").get("messages",{}).get("messages",[])
    win=[x for x in m if A<=x.get("dateAdded","")<B]
    if any(x.get("direction")=="inbound" and "ACTIVITY" not in (x.get("messageType") or "") for x in win):
        print(f"\n### {c.get('fullName') or c.get('contactName') or c.get('phone')} ({c['contactId']})")
        for x in sorted(win,key=lambda x:x["dateAdded"]):
            print(f"  {et(x['dateAdded'])[6:]} {(x.get('messageType') or '').replace('TYPE_','')} {x.get('direction')} | {(x.get('body') or '')[:180]}".replace("\n"," "))
