#!/bin/sh
# Builds objections/index.html: copies the SVC wording line from the Call Guide into template.html.
cd "$(dirname "$0")"
python3 - <<'PY'
src=open('../call-guide/index.html').read().splitlines()
svc=next(l for l in src if l.startswith('const SVC='))
t=open('template.html').read().replace('/*SVC*/',svc)
open('index.html','w').write(t)
PY
