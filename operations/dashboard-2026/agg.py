import json,collections,datetime as dt
M=[f"2026-{m:02d}" for m in range(1,13)]
tx=json.load(open('all_tx2.json'))
def et(s): return (dt.datetime.fromisoformat(s.replace('Z','+00:00'))-dt.timedelta(hours=5)).strftime('%Y-%m')
first={};money=collections.Counter();pays=collections.defaultdict(set)
for t in sorted(tx,key=lambda t:t['createdAt']):
    if t.get('status')!='succeeded' or not t.get('liveMode',True): continue
    m=et(t['createdAt']);a=(t.get('amount') or 0)-(t.get('amountRefunded') or 0)
    if a<=0: continue
    money[m]+=a;c=t.get('contactId')
    if c:
        first.setdefault(c,m);pays[m].add(c)
out=[]
for m in M:
    r=json.load(open(f'rows_{m}.json'))
    leads=[x for x in r if x[0]]
    spa=[x for x in leads if x[7]!='Acne & Skin Program']
    web=[x for x in leads if x[7]=='Acne & Skin Program']
    src=collections.Counter(x[5] or 'Other' for x in spa)
    bsrc=collections.Counter(x[5] or 'Other' for x in spa if x[10]=='Yes')
    cat=collections.Counter(x[7] or 'Not known' for x in spa)
    bcat=collections.Counter(x[7] or 'Not known' for x in spa if x[10]=='Yes')
    visits=[x for x in r if x[3] and x[20]!='Payment only' and 'not payroll' in (x[19] or '')]
    vcat=collections.Counter(x[7] or 'Not known' for x in visits)
    newc=sum(1 for c,f in first.items() if f==m); payc=len(pays[m])
    out.append(dict(m=m,leads=len(spa),booked=sum(1 for x in spa if x[10]=='Yes'),web=len(web),webbooked=sum(1 for x in web if x[10]=='Yes'),
      src=src,bsrc=bsrc,cat=cat,bcat=bcat,visits=len(visits),vcat=vcat,money=round(money[m],2),newc=newc,retc=payc-newc,payc=payc))
json.dump(out,open('dash_data.json','w'))
for o in out: print(o['m'],o['leads'],o['booked'],o['web'],o['visits'],o['money'],o['newc'],o['retc'],dict(o['src']))
