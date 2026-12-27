#!/bin/sh
# Renders every sprite into art/renders. Slow: it is path traced on the CPU.
cd "$(dirname "$0")" || exit 1
python3 chars.py pilar dez tam ines rufus yuki bram zadie finch lolo pudge marlo radio
for f in items items4 items5 items6 items7; do python3 $f.py; done
python3 scene.py net backdrop
for z in bar sign loft deck tables garden; do python3 scene.py $z-drift $z-tile $z-neon $z-worn; done
