# Dockside Gossip

A merge-2 puzzle game for phones, that runs in the browser. Drag two matching items together, fill orders for the locals, and fix up a floating teahouse.

The name, cast, story, item chains, board layout and artwork were made for this game.

## Play

Open `index.html` in a browser. There is nothing to build or install. The fonts come from Google Fonts, so the first load looks best online. Progress saves in the browser on that device.

## What's in it

- 7 × 9 board with netted items and canvas covers to clear
- Six generators, with upgrades from spare parts
- Customer orders that grow with your level
- Teahouse story: eight chores over three days, in three styles
- 30-day login calendar, store, daily tasks and a card album
- Six mini-games, with up to five running at once

## How the locked board works

- **Netted item:** drop an exact match on it.
- **Canvas cover:** merge on a tile right beside it. That shows the netted item underneath.

The starting board is the `LAYOUT` table in `index.html`, one string per row.

## Mini-games

Each one is a line in `EVENT_IDS` and `Events.list`, with its own object for the rules and its save under `state.mini`.

Up to five run at once (`CONFIG.eventsOn`), and players choose which in the Events menu. A resting game keeps its progress and earns nothing.

- [x] **Rumor Bingo:** energy earns horns. Overhear three rumors, stamp one.
- [x] **Pudge's Stroll:** orders earn dice. Roll two, walk one.
- [x] **Lantern Night:** orders light the way to three chests.
- [x] **Old Tam's Big One:** high merges reel in a catch.
- [x] **Bram's Night Signals:** merges earn oil. Work out which lamps a ship is showing, and in what order.
- [x] **The Dead Letter Room:** energy turns up keys. Open parcels and follow the numbers to the lost letters.
- [ ] Matching battle
- [ ] Digging board that scrolls down
- [ ] Map to explore and clear
- [ ] Breaking stones to find hidden things
- [ ] Race against the locals
- [ ] Knockout run with timed rounds
- [ ] Prize wheel
- [ ] Surprise delivery that drops items you need

## Balance

The numbers sit in `CONFIG`, near the top of the script. `sim/` holds a bot that plays the real rules at high speed, so a change can be checked before anyone plays it:

```
python3 sim/run.py index.html 28 6 0.5
```

The arguments are the file, days, number of runs, and how careless the player is (0 to 1).

## Online saves and login

This works on the website version only.

- **Guests:** after the first merge, a player is signed in to Firebase anonymously and backed up. There is no login screen. A guest belongs to one browser.
- **Email login:** optional, under Settings. Signing up keeps the same player and save. Logging in on another phone brings the game over.
- **Two phones:** the newer game wins by itself. If both have moved on since they last matched, the player picks which to keep.

The save in the browser always comes first, so the game works offline or if Firebase is down.

| File | What it holds |
|---|---|
| `firebase-config.js` | The project's public web config. Blank turns all of this off |
| `firebase/firebase.js` | Sign-in, login and the online save |
| `firebase/firestore.rules` | Security rules. Publish changes in the Firebase console |
| `firebase.bundle.js` | Generated from `firebase/firebase.js` plus the Firebase SDK, with `npm run build:firebase` |
| `cloud.js` | When to save, when to bring a game over, and the login screens |

In the Firebase console, Authentication needs **Anonymous** and **Email/Password** turned on, and Firestore needs a database with the rules above. Never commit a service account key.

After changing `cloud.js` or the bundle, raise the `?v=` number where each is loaded, so phones don't mix old and new files.

`tests/cloud` checks all of this without touching the real project, using Firebase's login emulator and a stand-in database that applies the same rules. See the top of `check.py`.

## Tests

Needs Python 3 and Chrome or Chromium.

```
pip install playwright
npm install
npm test
```

`npm install` fetches the fonts and Firebase tools, and then the tests run offline. Set `CHROME=/path/to/chrome` if yours is somewhere unusual.

## Art

Sprites are modelled and rendered in Blender from the scripts in `art/`, then finished in `finish.py` and packed into `pics.js`. That file is separate because phones skip the link preview for pages over 1 MB. Run `python3 tools/pack.py` after changing a picture, or `python3 tools/pack.py out.html` for the whole game in one file. The renders are in `art/renders`. To render again you need `pip install bpy opencv-python pillow numpy` and `gs.ttf`, a copy of Grandstander from Google Fonts, in `art/`.

The link preview and icons come from `python3 art/share.py`.

## Saves

The save key is `tattletide_save_v1`. Changing it wipes everyone's progress. `SaveManager.repair` upgrades saves from older versions, and `tests/saves` has one from each.
