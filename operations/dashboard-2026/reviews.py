"""Google reviews per month and per therapist (2026). Usage: python3 reviews.py REVIEWS.json ROWSDIR OUTDIR
REVIEWS.json = list of Windsor google_my_business rows (review_create_time, review_reviewer, review_star_rating, review_comment).
Rule (Lalita, Dec 31): a therapist named in the review gets it; otherwise the reviewer's visit (name match, visit 0-30 days
before the review, therapist from 'Done by X' in T or N). Group/couples visits credit every therapist on that day's booking.
Staff reviewing their own visit are 'Staff review'. Not matched = 'Not matched'."""
import json,sys,re,csv,glob,collections,datetime as dt
R=json.load(open(sys.argv[1]));RD=sys.argv[2];OUT=sys.argv[3]
TH={"lalita":"Lalita","malynda":"Malynda","melinda":"Malynda","malinda":"Malynda","marty":"Marty","adam":"Adam","kira":"Kira",
    "elvira":"Elvira","ann":"Ann","anne":"Ann","mabry":"Mabry","julia":"Julia","lolita":"Lalita",
    "jasmine":"Jasmine","jasmin":"Jasmine","jamine":"Jasmine","kaitlyn":"Kaitlyn","katelyn":"Kaitlyn","greg":"Greg","teira":"Teira"}
STAFF={"kira t","elvira ambe"}
STARS={"ONE":1,"TWO":2,"THREE":3,"FOUR":4,"FIVE":5}
visits=[]
for f in sorted(glob.glob(RD+"/rows_2026-*.json")):
    for x in json.load(open(f)):
        if not x[3]: continue
        th=x[13] or (re.search(r"Done by (\w+)",x[19] or "") or [None,None])[1]
        visits.append((x[2].lower(),dt.datetime.strptime(x[3],"%m/%d/%Y").date(),th))
def words(n): return [w for w in re.findall(r"[a-z]+",n.lower()) if len(w)>2]
rows=[];per=collections.Counter();mon=collections.defaultdict(lambda:[0,0])
for r in sorted(R,key=lambda r:r["review_create_time"]):
    d=dt.date.fromisoformat(r["review_create_time"][:10]);m=d.strftime("%Y-%m");st=STARS.get(r["review_star_rating"],0)
    mon[m][0]+=1;mon[m][1]+=st
    who=(r["review_reviewer"] or "").strip();txt=(r.get("review_comment") or "").lower()
    if who.lower() in STAFF: ths=["Staff review"];how="Staff member"
    else:
        ths=sorted({v for k,v in TH.items() if re.search(r"\b"+k+r"\b",txt)});how="Named in review"
        if not ths:
            w=words(who);hit=[]
            if len(w)>=2:
                for n,vd,th in visits:
                    if all(x in words(n) for x in w[:1]) and w[-1] in n and 0<=(d-vd).days<=30 and th: hit.append((vd,th))
            if hit:
                last=max(h[0] for h in hit);same=[h for h in hit if h[0]==last]
                ths=sorted({h[1] for h in same});how="Matched to visit "+last.strftime("%m/%d")
                # group booking: other therapists the same day under that name's booking
            else: ths=["Not matched"];how=""
    for t in ths: per[(m,t,st>=4)]+=1
    rows.append([m,d.isoformat(),who,st,", ".join(ths),how])
with open(OUT+"/reviews.csv","w",newline="") as f:
    w=csv.writer(f);w.writerow(["month","date","reviewer","stars","credited_to","how"]);w.writerows(rows)
with open(OUT+"/reviews_by_therapist.csv","w",newline="") as f:
    w=csv.writer(f);w.writerow(["month","therapist","good_reviews","low_reviews"])
    for (m,t) in sorted({(k[0],k[1]) for k in per}): w.writerow([m,t,per[(m,t,True)],per[(m,t,False)]])
with open(OUT+"/reviews_by_month.csv","w",newline="") as f:
    w=csv.writer(f);w.writerow(["month","reviews","avg_stars"])
    for m in sorted(mon): w.writerow([m,mon[m][0],round(mon[m][1]/mon[m][0],2)])
print(len(rows));print(collections.Counter(t for (m,t,g),n in per.items() for _ in range(n)).most_common())
