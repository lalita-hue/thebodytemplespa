"""Client value cohorts (read-only), for the 'Client Value' tab and the dashboard's LTV & CAC tab.
Usage: python3 client_value.py [out.json]
Money = every successful GHL payment (all time; refunds taken off; payments made WITH a gift card skipped, since the money
was counted when the card was sold). A client's cohort = the month of their first payment. Visits = days with a past
confirmed/showed appointment on their contact (all calendars; interviews/meetings left out). ClassPass pays in a lump sum
outside GHL, so ClassPass-only clients aren't in here. Skips Lalita's test contact and her own contact."""
import json,subprocess,sys,time,collections,datetime as dt
from zoneinfo import ZoneInfo
ET=ZoneInfo("America/New_York");L="oz27FgTyetnlFEnG2O11";H="https://services.leadconnectorhq.com"
SKIP={"W8A9dHjwVHorYDOFnnKB","PGQMcc46gh88x32i8n6r"}
def get(p):
    for t in range(4):
        try:
            d=json.loads(subprocess.run(["curl","-sS","-H","Version: 2021-07-28",H+p],capture_output=True,text=True).stdout)
            if "statusCode" not in d or d.get("statusCode")==200: return d
        except Exception: pass
        time.sleep(2*(t+1))
    return {}
tx=[];off=0
while True:
    b=get(f"/payments/transactions?altId={L}&altType=location&limit=100&offset={off}").get("data",[]);tx+=b
    if len(b)<100: break
    off+=100
day=lambda x:dt.datetime.fromisoformat(x["createdAt"].replace("Z","+00:00")).astimezone(ET).date()
pay=collections.defaultdict(list)
for x in tx:
    if x.get("status") in("succeeded","partially_refunded") and x.get("paymentProviderType")!="gift_card" and x.get("contactId") and x["contactId"] not in SKIP:
        pay[x["contactId"]].append((day(x),(x.get("amount") or 0)-(x.get("amountRefunded") or 0)))
today=dt.datetime.now(ET).date()
def visits(c):
    ev=get(f"/contacts/{c}/appointments").get("events",[])
    return {a["startTime"][:10] for a in ev if a.get("appointmentStatus") in("showed","confirmed") and not a.get("deleted")
            and a["startTime"][:10]<=str(today) and not any(w in a.get("title","").lower() for w in ("interview","meeting","lunch","podcast"))}
co=collections.defaultdict(list)
for c,v in pay.items():
    f=min(d for d,_ in v); co[f.strftime("%Y-%m")].append((f,v,visits(c)))
rows=[]
for m in sorted(co):
    g=co[m];n=len(g);age=(today-dt.date.fromisoformat(m+"-01")).days
    w=lambda D:round(sum(sum(a for d,a in v if (d-f).days<D) for f,v,_ in g)/n,2)
    seen=[vs for _,_,vs in g if vs]
    rows.append([m,n,w(30),w(90),w(180),w(365),w(99999),round(100*sum(len(vs)>=2 for vs in seen)/len(seen),1) if seen else "",
                 round(sum(len(vs) for vs in seen)/len(seen),2) if seen else "", "Yes" if age>=60 else "No","Yes" if age>=365+31 else "No"])
json.dump(rows,open(sys.argv[1] if len(sys.argv)>1 else "client_value.json","w"));print(*rows,sep="\n")
