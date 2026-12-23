#!/bin/sh
# Copies the two pages into the combined Team guide. Run after changing either page, then republish index.html, call-guide.html, scripts.html.
cd "$(dirname "$0")"
cp ../call-guide/index.html call-guide.html
cp ../scripts-by-service/index.html scripts.html
python3 single.py
