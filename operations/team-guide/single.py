# Builds BTS-Team-Guide.html: one self-contained file (both pages inside), for hosting outside Claude (e.g. GHL).
import html,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def clean(t):
    t=re.sub(r'<meta name="claude:[^>]*>\n?','',t)
    t=re.sub(r'<script type="module">const h=self\.claude\?\.hot.*?</script>\n?','',t,flags=re.S)
    return t
a=clean(open('call-guide.html').read()); b=clean(open('scripts.html').read()); c=clean(open('objections.html').read())
s=open('index.html').read()
s=s.replace('src="call-guide.html"','srcdoc="'+html.escape(a,quote=True)+'"').replace('src="scripts.html"','srcdoc="'+html.escape(b,quote=True)+'"').replace('src="objections.html"','srcdoc="'+html.escape(c,quote=True)+'"')
open('BTS-Team-Guide.html','w').write(s)
print(len(s)//1024,'KB')
