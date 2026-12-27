/* Online backup for the website version. The save in the browser always comes first, and the game never waits for this. */
import config from "./firebase-config.js";

const EVERY = config.emulators?.every || 30000;        // look for new progress this often
const { Game } = window, { SaveManager } = Game;
/* what counts as progress; energy refills on its own, so it doesn't */
const mark = s => JSON.stringify({ ...s, energy: 0, lastEnergyTimestamp: 0 });

async function start() {
  const cloud = await import("./firebase.bundle.js");
  let uid = await cloud.currentPlayer(), sent = "", busy = false, fails = 0, wait = 0;

  /* this browser knows the player but has lost the save: bring it back */
  if (uid && Game.fresh) {
    const raw = await cloud.loadGame(uid), old = raw && SaveManager.repair(JSON.parse(raw));
    if (old && old.stats.merges > Game.state.stats.merges) {
      SaveManager.save = () => {};                     // so the empty game can't be written over it on the way out
      localStorage.setItem(Game.CONFIG.saveKey, JSON.stringify(old));
      return location.reload();
    }
  }
  async function backUp() {
    if (busy || Date.now() < wait || (!uid && !Game.state.stats.merges)) return;   // nobody gets an ID just for looking
    const now = mark(Game.state); if (now === sent) return;
    busy = true;
    try {
      uid ||= await cloud.signIn();
      await cloud.saveGame(uid, JSON.stringify(Game.state));
      sent = now; fails = 0;
      SaveManager.note = "Your game saves on this device, with a private online backup. No name or email is stored.";
    } catch (e) {
      wait = Date.now() + Math.min(10 * 60000, EVERY * 2 ** ++fails); SaveManager.note = `Your game saves on this device. Online backup will try again later (${e.code || e.message}).`;
      console.warn("Online backup will try again later:", e.code || e.message);
    }
    busy = false;
  }
  setInterval(backUp, EVERY); backUp();
  document.addEventListener("visibilitychange", () => document.hidden && backUp());
}
if (config.apiKey && config.projectId && config.appId) start().catch(e => console.warn("Online backup is off:", e.code || e.message));
