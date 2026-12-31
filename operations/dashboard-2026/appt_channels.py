"""Appointments per month by the channel the client first came from (2026). Reuses year_month_rows.py's loaders and rules.
Usage: python3 appt_channels.py DATADIR OUT.csv
Done = confirmed/showed, past, not deleted, not an interview/meeting. Channel = source_of(contact); ClassPass if the
appointment title or contact says ClassPass; contacts made before the 2026 pull = 'Client from before 2026'."""
import sys,runpy,collections,csv,re
D=sys.argv[1];OUT=sys.argv[2]
sys.argv=["x","2026-12",D]
g=runpy.run_path(__file__.replace("dashboard-2026/appt_channels.py","scripts/year_month_rows.py"))
appts,done,BAD,byid,source_of=g["appts"],g["done"],g["BAD"],g["byid"],g["source_of"]
first={}
for a in appts.values():
    if done(a) and a.get("contactId") and not BAD.search(a.get("title") or ""):
        first[a["contactId"]]=min(first.get(a["contactId"],"9"),a["startTime"][:10])
NM={"Google Business Profile":"Google listing","IG":"Instagram","Other":"Other / not known"}
cnt=collections.Counter()
for a in appts.values():
    if a["startTime"][:4]!="2026" or not done(a) or BAD.search(a.get("title") or ""): continue
    cid=a.get("contactId");c=byid.get(cid)
    if re.search("classpass|\\bcp\\b",(a.get("title") or "").lower()): ch="ClassPass"
    elif c: ch=NM.get(source_of(c)[0],source_of(c)[0])
    else: ch="Client from before 2026"
    kind="New client (first visit)" if first.get(cid,"")==a["startTime"][:10] else "Returning client"
    cnt[(a["startTime"][:7],ch,kind)]+=1
with open(OUT,"w",newline="") as f:
    w=csv.writer(f);w.writerow(["month","channel","client","appointments"])
    for (m,ch,k),n in sorted(cnt.items()): w.writerow([m,ch,k,n])
print(sum(cnt.values()))
for m in sorted({k[0] for k in cnt}): print(m,sum(v for k,v in cnt.items() if k[0]==m),{ch:sum(v for k,v in cnt.items() if k[0]==m and k[1]==ch) for ch in sorted({k[1] for k in cnt})})
