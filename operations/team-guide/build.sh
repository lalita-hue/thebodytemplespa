#!/bin/sh
# Copies the two pages into the combined Team guide. Run after changing either page, then republish index.html, call-guide.html, scripts.html, objections.html.
cd "$(dirname "$0")"
cp ../call-guide/index.html call-guide.html
cp ../scripts-by-service/index.html scripts.html
../objections/build.sh && cp ../objections/index.html objections.html
python3 single.py
