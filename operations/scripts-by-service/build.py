import html
SVC=[("massage","Massage","a massage","massage","relax or relieve some pain","relaxation, stress relief, or pain relief","How has your body been feeling since then?","relaxation or pain relief"),
("lymph","Lymphatic","a lymphatic drainage massage","lymphatic drainage massage","get help with fluid retention, bloating and inflammation","fluid retention, bloating, or inflammation","How has your body been feeling since then?","fluid retention, bloating, or inflammation"),
("postop","Post-op lymphatic","post-op lymphatic drainage","post-op lymphatic drainage","heal and recover after your surgery, and prevent fibrosis","healing, swelling, or preventing fibrosis","How has your body been feeling since then?","healing and recovery after surgery"),
("facial","Facials","a facial","facial","get clear, glowing, rejuvenated skin","clearer skin, more glow, or rejuvenation","How is your skin doing since then?","clearer, glowing skin"),
("wax","Waxing","a wax","last wax","get smooth, hair-free skin","face, body, or bikini/Brazilian","I wanted to check in… how is your skin doing? Any ingrown hairs, irritation, or hair that has grown back that we can help with?","smooth, hair-free skin"),
("lash","Lash & brow","lash and brow services","lash and brow services","frame and accentuate your eyes, so you feel more beautiful and confident","lashes, brows, or both","How have your lashes and brows been feeling since then?","lashes, brows, or both"),
("pmu","Permanent makeup","permanent makeup","permanent makeup","save time and wake up with your brows and lips already done","brows, lips, or both","How have your brows and lips been feeling since then?","brows, lips, or both"),
("body","Body contouring","body contouring","body contouring","reduce localized fat","stomach, arms, or legs","How has your body been feeling since then?","reducing localized fat")]
def steps(s):
    k,label,svc,svc2,prob,opts,pq,want=s
    T=lambda t:"<b>"+html.escape(t)+"</b>"
    return [
 ("Stage 1 · New Lead","Day 0, right away",[
  ("Auto text","Goes out by itself when they put their info. Wait 1–2 minutes for a reply.",None),
  ("Call · Opener 1",None,f"Hi [Name], this is just [your name] from The Body Temple Spa. I saw you put your information to possibly receive {T(svc)}. May I know how I can help make your day better today? Are you wanting something for {T(want)}?"),
  ("Voicemail",None,f"Hi [Name], this is [your name] from The Body Temple in Athens. I just saw your request for {T(svc)} and wanted to reach you right away. I'll be at the front for a little bit, so you can call or text me back at this number."),
  ("No text now","Give them some time. Move the card to Didn't Respond (Day 0–2).",None)]),
 ("Night lead","Came in when nobody was on shift: call first thing when we open (Opener 2)",[
  ("Text A1 · if no answer",None,f"Good [morning/afternoon] [Name], I saw you put your information to {T(prob)}. I called! I'm sorry we got really busy, I couldn't reach you before. Were you able to find what you were looking for, or do you still need help with it?")]),
 ("Stage 2 · Didn't Respond (Day 0–2)","Every call here uses Opener 2",[
  ("Call · Opener 2",None,f"[Name]? This is just… [your name], from The Body Temple here in Athens. It looks like you put your information to {T(prob)}. I had a few minutes between clients to call you back… have you found what you were looking for, or did you want something specific?"),
  ("Day 0, 6–8 h later","Call again (Opener 2). No text.",None),
  ("Day 1 · text A2, then call",None,f"Hi [Name], good morning! This is just [your name] from The Body Temple, here in Athens. I know you really wanted to {T(prob)}. I'm sorry we couldn't connect. May I know if you were able to get that taken care of, or are you still needing to care for yourself?"),
  ("Day 2 · text A3",None,f"Hi [Name], just making sure that we are able to help best. Are you still looking for {T(svc)} to help with {T(want)}?"),
  ("Then","No answer → move to No Reply – 1 Week Follow Up.",None)]),
 ("Stage 3 · Responded but Needs Follow Up","Answer the same day",[
  ("\"How much is it?\"",None,f"Yes, absolutely, I can share prices! We have a lot of different options, so just so I can help best… is there something specific you're dealing with? {T(opts[0].upper()+opts[1:])}?"),
  ("After they tell you","Share the options that fit (see the Call Guide menu), then always end with:","May I know which one will work better for you?"),
  ("Booking",None,"Yes, of course! Let me check… We are a little booked, but I can definitely find a time for you. What would be the best day and time for you, just to see if we can match it with our availability?"),
  ("Confirm",None,"Perfect, your therapist will be [therapist] for [day] at [time]. To finalize your confirmation and reserve your therapist's time and room, we need to put a card on file or do a prepay link. May I know which one would be better for you?"),
  ("B1 · went quiet after our answer (day 1)",None,f"Hi [Name]! I still have [day] at [time] open for your {T(svc2)}. Would you like me to hold it for you? 💛"),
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
 ("Clients coming back","Been here before, haven't rebooked",[
  ("Text",None,f"Hi [Name], good morning! This is just [your name] from The Body Temple, here in Athens. It's been a little while since your {T(svc2)} with [therapist]. {T(pq)}"),
  ("When they reply","Make a recommendation based on what they tell you, then use the booking line.",None)])]
tabs="".join(f'<button data-s="{s[0]}">{s[1]}</button>' for s in SVC)
secs=""
for s in SVC:
    body=""
    for title,when,items in steps(s):
        rows="".join(f'<div class="it"><h4>{html.escape(n)}</h4>'+(f'<p class="tip">{html.escape(w)}</p>' if w else "")+(f'<div class="say">{t if "<b>" in t else html.escape(t)}</div>' if t else "")+"</div>" for n,w,t in items)
        body+=f'<section class="st"><h3>{html.escape(title)}</h3><p class="when">{html.escape(when)}</p>{rows}</section>'
    secs+=f'<article id="{s[0]}" data-svc="{s[0]}"><h2>{s[1]}: the full cycle</h2>{body}</article>'
page=open("template.html").read().replace("%TABS%",tabs).replace("%SECS%",secs)
open("index.html","w").write(page)
