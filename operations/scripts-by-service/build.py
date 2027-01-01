import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from services import S
import html
SVC=[(k,v) for k,v in S.items()]
PLANPRICE="It really depends on what you need. You can always do one session at a time, but normally people do a treatment plan. But I suggest to start with a consultation. It's only $10 and it goes toward the service if you end up doing it, so the therapist can see you and know exactly what you need. Will that be helpful for you?"
def steps(s):
    k,d=s;label=d["label"];svc=d["svc"];svc2=d["short"];prob=d["problem"]
    T=lambda t:"<b>"+html.escape(t)+"</b>"
    return [
 ("Stage 1 · New Lead","Day 0, right away",[
  ("Auto text","Goes out by itself when they put their info. Wait 1–2 minutes for a reply.",None),
  ("Call · Opener 1",None,f"Hi [Name], this is just [your name] from The Body Temple Spa. I saw you put your information to possibly receive {T(svc)}. May I know how I can help make your day better today? {T(d['oq'])}"),
  ("Voicemail",None,f"Hi [Name], this is [your name] from The Body Temple in Athens. I just saw your request for {T(svc)} and wanted to reach you right away. I'll be at the front for a little bit, so you can call or text me back at this number."),
  ("No text now","Give them some time. Move the card to Didn't Respond (Day 0–2).",None)]),
 ("Night lead","Came in when nobody was on shift: call first thing when we open (Opener 2)",[
  ("Text A1 · if no answer",None,f"Good [morning/afternoon] [Name], I saw you put your information to {T(prob)}. I called! I'm sorry we got really busy, I couldn't reach you before. Were you able to find what you were looking for, or do you still need help with it?")]),
 ("Stage 2 · Didn't Respond (Day 0–2)","Every call here uses Opener 2",[
  ("Call · Opener 2",None,f"[Name]? This is just… [your name], from The Body Temple here in Athens. It looks like you put your information to {T(prob)}. I had a few minutes between clients to call you back… have you found what you were looking for, or did you want something specific?"),
  ("Day 0, 6–8 h later","Call again (Opener 2). No text.",None),
  ("Day 1 · text A2, then call",None,f"Hi [Name], good morning! This is just [your name] from The Body Temple, here in Athens. I know you really wanted to {T(prob)}. I'm sorry we couldn't connect. May I know if you were able to get that taken care of, or {T(d.get("a2end","are you still needing to care for yourself"))}?"),
  ("Day 2 · text A3",None,f"Hi [Name], just making sure that we are able to help best. {T(d['a3'])}"),
  ("Then","No answer → move to No Reply – 1 Week Follow Up.",None)]),
 ("Stage 3 · Responded but Needs Follow Up","Answer the same day",[
  ("Before every answer or follow-up","Read the whole conversation first. Answer what they last asked, about the service they want. Did we promise something (pictures, prices, a time)? Do it first.",None),
  ("They ask a direct question about the service","Answer it in ONE line (don't explain the whole service), then go back to what they want:",f"Yes, [answer their question]! Just to make sure I help you in the best way… {T(d.get('dz') or d['oq'])}"),
  ("\"How much is it?\"",None,(T(d["price"]) if d.get("price") else f"Yes, absolutely, I can share prices! We have a lot of different options, so just so I can help best… {T(d['pq'])}")),
  *([("If they still ask the price","Don't quote plan prices. Say:",PLANPRICE),("What we offer · after they tell you",None,T(d["offer"]))] if d.get("plan") else [("After they tell you","Share the options that fit (see the Call Guide menu), then always end with:","May I know which one will work better for you?")]),
  ("They ask the price of a one-price service (like dermaplaning)","Give the price right away, then ask (a service with different lengths or options, like lymphatic, uses the answer above):","It's [price]. And just so I can make sure it's the right one for you… may I know what's going on that made you want [service]?"),
  ("Booking",None,"Yes, of course! Let me check… We are a little booked, but I can definitely find a time for you. What would be the best day and time for you, just to see if we can match it with our availability?"),
  ("Confirm",None,"Perfect, your therapist will be [therapist] for [day] at [time]. To finalize your confirmation and reserve your therapist's time and room, we need to put a card on file or do a prepay link. May I know which one would be better for you?"),
  ("B1 · went quiet after our answer (day 1)",None,f"Hi [Name]! I still have [day] at [time] open for your {T(d.get("b1",svc2))}. Would you like me to hold it for you? 💛"),
  ("Same day · no answer to our text by the end of the day","Call them (Lalita, Jan 1).",None),
  ("Q1 · they asked (e.g. prices), we asked back, they went quiet · day 1","A check-in, not a new question:","Hey [Name], I get it, life gets busy. I want to make sure I help you. Did you receive my last text?"),
  ("Q2 · still quiet · day 2","Recommend ONE option that fits what they asked about, then an easy yes/no:","Hi [Name], it's [your name] from The Body Temple 💛 I don't want to assume anything… If it helps, most people who aren't sure start with our [the best first option for them, e.g. Reveal Custom Facial]: [what it does in one line, e.g. we look at your skin first and tailor it to exactly what it needs]. Would it be helpful if I send you the price for that one?"),
  ("B2 · prepay link not paid",None,f"Hi [Name], good [morning/afternoon]! We sent the link for your reservation on [day] at [time], and it looks like it hasn't gone through yet. Do you need any help, or do you still want to secure your time to {T(prob)}?"),
  ("B3 · time didn't work",None,f"Hi [Name], good morning! This is just [your name] from The Body Temple. I know you really wanted to {T(prob)}, and we couldn't make the time work. May I know if you were able to get it taken care of, or are you still looking?"),
  ("Then","Still quiet after day 2 → move to No Reply – 1 Week Follow Up.",None)]),
 ("Stage 4 · No Reply – 1 Week Follow Up","Day 3–7, one time",[
  ("Call · Opener 3",None,f"[Name]? This is just [your name] from The Body Temple here in Athens. I saw you wanted {T(svc)} a little while ago. I don't want to assume anything… have you found what you were looking for, or are you still looking for help to {T(prob)}?"),
  ("Never replied","Call only. No text this week.",None),
  ("F1-R · text, only if they replied before",None,"Hi [Name]! This is just [your name] from The Body Temple. I was thinking about what you told me about [their concern]. Now I don't want to assume anything… are you still looking for help with it? I can hold [day] at [time] for you."),
  ("Then","No answer → move to No Reply – 2 Weeks Follow Up.",None)]),
 ("Stage 5 · No Reply – 2 Weeks Follow Up","Day 8–14",[
  ("Day 8–10 · V1 tip",None,f"Hi [Name]! This is just [your name] from The Body Temple. I thought this might help you {T(prob)}: [tip or link]. Would you like me to find you a time this week?"),
  ("Day 12–14 · final voicemail",None,f"Hi [Name], just [your name] from The Body Temple again. I tried to reach you a few times about your {T(svc2)} and didn't hear back. My question is, how would you like to go from here? I'll be at the front for a little bit today."),
  ("Day 12–14 · F2 text",None,f"Hi [Name], I tried to reach you a few times about your {T(svc2)} but didn't hear back from you… How would you like to go from here? 💛"),
  ("Then","No answer → move to No Response – Nurture. The emails take over.",None)]),
 ("Stage 7 · No Response – Nurture · Revives","The card stays in Nurture (emails). Two revive texts max, timed from the last text we sent.",[
  ("Before you text","Read the whole conversation. If they asked something we never answered, answer that instead of the revive text.",None),
  ("Revive 1 · 1 month after the last text",None,f"Hi [Name], this is just [your name] from The Body Temple here in Athens. A while ago you reached out to us about {T(svc)}. I don't want to assume anything… have you found what you were looking for, or are you still looking for help to {T(prob)}?"),
  *([("Revive 1 · we couldn't fit them on the day they wanted",None,f"Hi [Name], this is [your name] from The Body Temple Spa here in Athens. I know you wanted {T(svc)}, and we couldn't fit you in on the day you wanted. I'm sorry about that! This week we're offering 10% off plus a free add-on ({T(d['fa'])}) with your {T(svc2)} if you'd like to try us out. You can use it if you schedule this week, even if your appointment is for another day. Would you like to give us a try?")] if d.get("fa") else [("Revive 1 · we couldn't fit them on the day they wanted","No 10% + free add-on offer for this service. Use Revive 1 above, and say you're sorry we couldn't fit them in.",None)]),
  *([("Revive 1 · they said they'd wait / not the right time",None,f"Hi [Name], this is [your name] from The Body Temple Spa here in Athens. A while ago you reached out to us about {T(svc)}, and you decided to wait. I totally understand! This week we're offering 10% off plus a free add-on ({T(d['fa'])}) with your {T(svc2)}, if you'd like to give us a try. You can use it if you schedule this week, even if your appointment is for another day. Would you like to give us a try?")] if d.get("fa") else [("Revive 1 · they said they'd wait / not the right time","No offer for this service. Use Revive 1 above.",None)]),
  ("Revive 2 · 3 months after Revive 1",None,f"Hi [Name], this is [your name] from The Body Temple Spa here in Athens. I know we haven't been able to connect. You reached out to us for {T(svc)}, and we haven't heard back from you. Are you still wanting help, or should I close your file now?"),
  ("Then","They reply → move to Responded but Needs Follow Up. They say close it, or no reply to Revive 2 within 24 hours → Lost & Can't Contact. After Revive 2: emails only.",None)]),
 ("Clients coming back","Been here before, haven't rebooked",[
  ("Text · 6 weeks after the first session (healing check)" if "photo" in d else ("Text · did one session, no plan" if d.get("plan") else "Text"),None,f"Hi [Name], good morning! This is just [your name] from The Body Temple, here in Athens. {T(d['back'])}"),
 ]+([("Text · finished the treatment plan","A check-in only, to start a conversation. No booking offer.",f"Hi [Name], good morning! This is just [your name] from The Body Temple, here in Athens. {T(d['backplan'])}")] if d.get("plan") else [])+[
 ]+([("When they send the picture","The [therapist] looks at it first, then reply:",T(d["photo"])),
     ("About a year and a half after the perfecting session · color refresh check",None,f"Hi [Name], good morning! This is just [your name] from The Body Temple, here in Athens. {T(d['refresh'])}"),
     ("When they send the picture","The [therapist] looks at it first, then reply:",T(d["refreshphoto"]))] if "photo" in d else [])+[
  ("When they reply","Make a recommendation based on what they tell you, then use the booking line.",None)])]
tabs="".join(f'<button data-s="{s[0]}">{s[1]["label"]}</button>' for s in SVC)
secs=""
for s in SVC:
    body=""
    for title,when,items in steps(s):
        rows="".join(f'<div class="it"><h4>{html.escape(n)}</h4>'+(f'<p class="tip">{html.escape(w)}</p>' if w else "")+(f'<div class="say">{t if "<b>" in t else html.escape(t)}</div>' if t else "")+"</div>" for n,w,t in items)
        body+=f'<section class="st"><h3>{html.escape(title)}</h3><p class="when">{html.escape(when)}</p>{rows}</section>'
    secs+=f'<article id="{s[0]}" data-svc="{s[0]}"><h2>{s[1]["label"]}: the full cycle</h2><div class="jump"><button class="arr" data-d="-1" aria-label="Previous stage">←</button>{"".join(f'<button class="chip" data-i="{i}">{html.escape(t.split(" · ")[-1])}</button>' for i,(t,w,it) in enumerate(steps(s)))}<button class="arr" data-d="1" aria-label="Next stage">→</button></div><div class="board">{body}</div></article>'
page=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"template.html")).read().replace("%TABS%",tabs).replace("%SECS%",secs)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"index.html"),"w").write(page)
