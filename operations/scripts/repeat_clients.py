"""Repeat clients for a month (read-only). Usage: python3 repeat_clients.py YYYY-MM [out.json]
Pulls every GHL calendar appointment (all users + calendars, since 2022), keeps confirmed/showed ones in the past,
and lists each client with a visit in that month: Repeat = 2+ different visit days ever. Writes rows for the
'Repeat Clients' tab (Client, Type, Visits ever, Month visits, First visit, Last visit, Came before the month?).
Skips Lalita's test contact, staff, tests/events and Lalita herself. The dashboard reads that tab live."""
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
days=collections.defaultdict(set)
for x in ev.values():
    d=x["startTime"][:10]
    if x.get("appointmentStatus") in ("showed","confirmed") and d<=today and x.get("contactId"): days[x["contactId"]].add(d)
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
