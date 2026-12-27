"""Repeat clients for a month (read-only). Usage: python3 repeat_clients.py YYYY-MM [out.json]
Finds that month's clients on the GHL calendar, then reads each one's FULL appointment history on their contact
(past confirmed/showed only, plus a 2nd contact with the same phone/email), and lists each client with a visit in that month: Repeat = 2+ different visit days ever. Writes rows for the
'Repeat Clients' tab (Client, Type, Visits ever, Month visits, First visit, Last visit, Came before the month?).
Skips Lalita's test contact, staff, tests/events and Lalita herself. CHECK BY HAND after: appointment titles whose name
differs from the contact (guests booked under someone else; interviews/meetings to drop) and the tracker's done visits. The dashboard reads that tab live."""
import json,subprocess,sys,datetime as dt,collections
L="oz27FgTyetnlFEnG2O11";H="https://services.leadconnectorhq.com";SKIP={"W8A9dHjwVHorYDOFnnKB"}
def get(p,v="2021-04-15"):
    r=subprocess.run(["curl","-sS","-H","Version: "+v,H+p],capture_output=True,text=True).stdout
    try: return json.loads(r or "{}")
    except Exception: return {}
month=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else "repeat_clients.json"
users=get(f"/users/?locationId={L}","2021-07-28")["users"];cals=get(f"/calendars/?locationId={L}").get("calendars",[])
ms=lambda d:int(d.timestamp()*1000);today=dt.date.today().isoformat()
ev={};start=dt.datetime(2022,1,1,tzinfo=dt.timezone.utc);end=dt.datetime.now(dt.timezone.utc)+dt.timedelta(days=1)
for key,ids in (("userId",[u["id"] for u in users]),("calendarId",[c["id"] for c in cals])):
    for i in ids:
        t=start
        while t<end:
            t2=min(t+dt.timedelta(days=90),end)
            for x in get(f"/calendars/events?locationId={L}&{key}={i}&startTime={ms(t)}&endTime={ms(t2)}").get("events",[]): ev[x["id"]]=x
            t=t2
# The calendar search only finds who came THIS month (service calendars can't be searched by calendarId, and
# visits with therapists who left aren't under any current user). For each of those clients, read their FULL history
# from /contacts/{id}/appointments, and add visits from a 2nd contact with the same phone/email.
import urllib.parse
ok=lambda a:a.get("appointmentStatus") in ("showed","confirmed") and not a.get("deleted") and a["startTime"][:10]<=today
mc={x["contactId"] for x in ev.values() if ok(x) and x["startTime"][:7]==month and x.get("contactId")}
days={}
for c in mc:
    s=set(a["startTime"][:10] for a in get(f"/contacts/{c}/appointments","2021-07-28").get("events",[]) if ok(a))
    k=get(f"/contacts/{c}","2021-07-28").get("contact",{})
    for q in [k.get("phone"),k.get("email")]:
        if not q: continue
        for o in get(f"/contacts/?locationId={L}&query={urllib.parse.quote(q)}&limit=20","2021-07-28").get("contacts",[]):
            if o["id"]!=c: s|=set(a["startTime"][:10] for a in get(f"/contacts/{o['id']}/appointments","2021-07-28").get("events",[]) if ok(a))
    days[c]=s
staff={u["name"].lower() for u in users}
f=lambda x:f"{x[5:7]}/{x[8:10]}/{x[:4]}";rows=[]
for c,s in days.items():
    m=[d for d in s if d.startswith(month)]
    if not m or c in SKIP: continue
    k=get(f"/contacts/{c}","2021-07-28").get("contact",{});n=" ".join([k.get("firstName") or "",k.get("lastName") or ""]).strip()
    if n.lower() in staff or "test" in n.lower() or "event" in n.lower() or n=="Lalita Sundari": continue
    s=sorted(s);rows.append([n,"Repeat" if len(s)>=2 else "New (1st visit)",len(s),len(m),f(s[0]),f(s[-1]),"Yes" if s[0]<month+"-01" else "No"])
rows.sort(key=lambda r:(r[1]!="Repeat",-r[2],r[0].lower()))
json.dump(rows,open(out,"w"),ensure_ascii=False);print(len(rows),"clients,",sum(r[1]=="Repeat" for r in rows),"repeat ->",out)
