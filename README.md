# Dockside Gossip

A merge-2 puzzle game for phones, in a single HTML file. Drag two matching items together, fill orders for the locals, and fix up a floating teahouse.

The name, cast, story, item chains, board layout and artwork were made for this game.

## Play

Open `index.html` in a browser. There is nothing to build or install. The fonts come from Google Fonts, so the first load looks best online. Progress saves in the browser on that device.

## What's in it

- 7 × 9 board with netted items and canvas covers to clear
- Six generators, with upgrades from spare parts
- Customer orders that grow with your level
- Teahouse story: eight chores over three days, in three styles
- 30-day login calendar, store, two events, daily tasks and a card album

## How the locked board works

- **Netted item:** drop an exact match on it.
- **Canvas cover:** merge on a tile right beside it. That shows the netted item underneath.

The starting board is the `LAYOUT` table in `index.html`, one string per row.

## Balance

The numbers sit in `CONFIG`, near the top of the script. `sim/` holds a bot that plays the real rules at high speed, so a change can be checked before anyone plays it:

```
python3 sim/run.py index.html 28 6 0.5
```

The arguments are the file, days, number of runs, and how careless the player is (0 to 1).

## Tests

Needs Python 3 and Chrome or Chromium.

```
pip install playwright
npm install
npm test
```

`npm install` only fetches the two fonts, so tests run offline. Set `CHROME=/path/to/chrome` if yours is somewhere unusual.

## Art

Sprites are modelled and rendered in Blender from the scripts in `art/`, then finished in `finish.py` and embedded in `index.html`. The renders are in `art/renders`. To render again you need `pip install bpy opencv-python pillow numpy` and `gs.ttf`, a copy of Grandstander from Google Fonts, in `art/`.

## Saves

The save key is `tattletide_save_v1`. Changing it wipes everyone's progress. `SaveManager.repair` upgrades saves from older versions, and `tests/saves` has one from each.
