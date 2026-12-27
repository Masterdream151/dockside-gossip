/* Online saves for the website version.
   Everyone is backed up as a guest with no login. An optional email login carries the same game to other phones.
   The save in the browser always comes first, and the game never waits for any of this. */
import config from "./firebase-config.js";

const EVERY = config.emulators?.every || 30000;                  // look for new progress this often
const { Game } = window, { SaveManager } = Game, KEY = Game.CONFIG.saveKey, SYNC = "dockside_sync_v1", SAID = "dockside_said";
const $ = id => document.getElementById(id);
/* what counts as progress. Energy, orders and daily tasks change on their own, so they don't */
const mark = s => JSON.stringify([s.stats, s.player, s.coins, s.gems, s.story.done, s.daily.claimed, s.storage.unlocked, s.mini]);
const about = s => `Level ${s.player.level}, ${s.coins.toLocaleString()} coins, ${s.stats.served} orders served`;
const WHY = {
  "auth/email-already-in-use": "That email already has a login. Tap Log in instead.",
  "auth/credential-already-in-use": "That email already has a login. Tap Log in instead.",
  "auth/invalid-credential": "That email and password don't match. Check them and try again.",
  "auth/wrong-password": "That email and password don't match. Check them and try again.",
  "auth/user-not-found": "That email and password don't match. Check them and try again.",
  "auth/invalid-email": "That doesn't look like an email address.",
  "auth/missing-email": "Type your email first.",
  "auth/missing-password": "Type a password too.",
  "auth/weak-password": "Use a password with at least 6 characters.",
  "auth/password-does-not-meet-requirements": "Use a longer password.",
  "auth/too-many-requests": "Too many tries. Wait a few minutes and try again.",
  "auth/network-request-failed": "No connection. Check your internet and try again.",
  unavailable: "Online saves can't be reached right now. Try again in a minute.",
};
const why = e => WHY[e.code] || `Something went wrong (${e.code || e.message}). Try again in a minute.`;

let cloud, me = null, fresh = Game.fresh, last = null, fails = 0, wait = 0, queue = Promise.resolve();
const base = () => { try { const b = JSON.parse(localStorage.getItem(SYNC)); return b?.uid === me?.uid ? b.mark : null; } catch { return null; } };
const synced = m => { last = m; try { localStorage.setItem(SYNC, JSON.stringify({ uid: me.uid, mark: m })); } catch { /* storage is blocked */ } };

/* swaps the whole game and restarts it. Saving is switched off first so the old game can't be written over the new one */
function swap(s, said) {
  SaveManager.save = () => {};
  if (s) localStorage.setItem(KEY, JSON.stringify(s)); else localStorage.removeItem(KEY);
  try { sessionStorage.setItem(SAID, said); } catch { /* no message then */ }
  location.reload(); return new Promise(() => {});                // nothing after this matters
}
async function push() { const m = mark(Game.state); await cloud.saveGame(me.uid, JSON.stringify(Game.state)); synced(m); }

/* compares this device with the online copy, and only asks when both have moved on */
async function check() {
  if (!me) { if (!Game.state.stats.merges) return; me = await cloud.guest(); }     // nobody gets an ID just for looking
  const raw = await cloud.loadGame(me.uid), far = raw && SaveManager.repair(JSON.parse(raw)), here = mark(Game.state), was = fresh ? null : base();
  if (!far) await push();
  else {
    const there = mark(far);
    if (there === here) synced(here);
    else if (was === there) await push();
    else if (was === here || (was === null && !Game.state.stats.merges)) { synced(there); await swap(far, "Your saved game is here!"); }
    else if (await ask(far) === "far") { synced(there); await swap(far, "Your saved game is here!"); }
    else await push();
  }
  fresh = false;
}
const sync = strict => queue = queue.catch(() => {}).then(async () => {
  if (!strict && Date.now() < wait) return;
  try { await check(); fails = wait = 0; SaveManager.note = me ? (me.email ? "Your game saves online to your login." : "Your game saves by itself on this device. Log in to keep it on other phones too.") : ""; }
  catch (e) {
    wait = Date.now() + Math.min(10 * 60000, EVERY * 2 ** ++fails);
    SaveManager.note = `Your game saves on this device. Online saving will try again later (${e.code || e.message}).`;
    console.warn("Online saving will try again later:", e.code || e.message);
    if (strict) throw e;
  }
  finally { draw(); }
});

/* ---- screens ---- */
document.head.insertAdjacentHTML("beforeend", `<style>
#dlgAccount form{display:grid;gap:10px}#dlgAccount [hidden]{display:none!important}
#dlgAccount label{display:grid;gap:4px;font:800 14px/1.2 var(--head)}
#dlgAccount input{font:600 17px/1.2 Nunito,system-ui,sans-serif;color:var(--ink);min-height:48px;width:100%;padding:0 14px;border:2px solid #d6a45e;border-radius:14px;background:#fff;-webkit-user-select:text;user-select:text}
#dlgAccount input:focus-visible{outline:3px solid #14598a;outline-offset:1px}
#dlgAccount p,#dlgKeep p{margin:0 0 10px}#acMsg{min-height:1.35em;font-weight:800}#acMsg.bad{color:#a8281a}
#dlgAccount .row{display:grid;grid-template-columns:1fr 1fr;gap:10px}#dlgAccount .link{min-height:44px;text-decoration:underline;font-weight:800;color:#14598a}
#acIn .row{margin-bottom:12px}#acSure{margin-top:4px}#acMsg2{min-height:0;font-weight:800;margin-bottom:10px}#acMsg2:empty{display:none}#acMsg2.bad{color:#a8281a}#dlgKeep h2{margin-bottom:10px}#dlgAccount small{display:block;margin-top:4px;font-size:13px;line-height:1.35}#acWho{overflow-wrap:anywhere}
#dlgKeep .pick{display:grid;gap:4px;width:100%;height:auto;padding:12px 16px 14px;margin-top:10px;text-align:left}#dlgKeep .pick span{font:600 15px/1.3 Nunito,system-ui,sans-serif}
</style>`);
document.body.insertAdjacentHTML("beforeend", `
<dialog id="dlgAccount" aria-labelledby="acH"><header><h2 id="acH">Log in</h2><button class="btn plain" id="acClose">Close</button></header>
  <form id="acForm" novalidate>
    <p id="acLead">Use an email and password to keep your game on any phone. It's optional: without one, your game still saves on this device.</p>
    <label>Email<input id="acEmail" type="email" name="email" autocomplete="username" inputmode="email" autocapitalize="none" spellcheck="false"></label>
    <label>Password<input id="acPass" type="password" name="password" autocomplete="current-password"></label>
    <div id="acMsg" role="status"></div>
    <div class="row"><button class="btn mint" id="acLogin">Log in</button><button class="btn" type="button" id="acNew">Sign up</button></div>
    <button class="link" type="button" id="acForgot">I forgot my password</button>
  </form>
  <div id="acIn" hidden><p>Logged in as <b id="acWho"></b>. Log in with the same email on another phone and your game will be there.</p><p id="acState"></p>
    <div class="row"><button class="btn plain" id="acOut">Log out</button><button class="btn plain" id="acDel">Delete login</button></div>
    <form id="acSure" hidden><p id="acSureText"></p><label id="acSureL">Your password<input id="acPass2" type="password" autocomplete="current-password"></label><div class="row"><button class="btn plain" type="button" id="acNo">Go back</button><button class="btn red" id="acYes"></button></div></form>
    <div id="acMsg2" role="status"></div></div>
  <small>Your email and save are kept with Google Firebase, only so you can log in. Deleting your login removes both.</small>
</dialog>
<dialog id="dlgKeep" aria-labelledby="keepH"><h2 id="keepH">Which game do you want to keep?</h2><p>This device and your online save are different. The one you don't pick will be replaced.</p>
  <button class="btn plain pick" id="keepHere">This device<span></span></button><button class="btn plain pick" id="keepFar">Online save<span></span></button></dialog>`);
$("resetAsk").insertAdjacentHTML("beforebegin", `<div class="line" id="acLine"><span id="acLabel">Play on other phones</span><button class="btn mint" id="acOpen">Log in</button></div>`);

function draw() {
  const who = me?.email || "";
  $("acLabel").textContent = who ? `Logged in as ${who}` : "Play on other phones"; $("acLabel").style.overflowWrap = "anywhere"; $("acOpen").textContent = who ? "Account" : "Log in";
  $("acH").textContent = who ? "Your login" : "Log in"; $("acForm").hidden = !!who; $("acIn").hidden = !who; $("acWho").textContent = who;
  $("acState").textContent = fails ? SaveManager.note : "Your game is saved online.";
  if (SaveManager.note && SaveManager.ok) $("saveNote").textContent = SaveManager.note;
}
const say = (t, bad) => { for (const id of ["acMsg", "acMsg2"]) { $(id).textContent = t; $(id).className = bad ? "bad" : ""; } };
let working = false;
async function run(text, job) {                                    // one thing at a time, with its result shown
  if (working) return; working = true; say(text);
  try { await job(); } catch (e) { say(why(e), true); }
  working = false; draw();
}
function ask(far) {
  $("keepHere").lastElementChild.textContent = about(Game.state); $("keepFar").lastElementChild.textContent = about(far);
  $("dlgKeep").showModal();
  return new Promise(done => { const pick = v => () => { $("dlgKeep").close(); done(v); }; $("keepHere").onclick = pick("here"); $("keepFar").onclick = pick("far"); });
}
$("dlgKeep").addEventListener("cancel", e => e.preventDefault());
const closeSure = () => { $("acSure").hidden = true; $("acPass2").value = ""; };
$("acOpen").onclick = () => { say(""); closeSure(); draw(); $("dlgSettings").close(); $("dlgAccount").showModal(); };
$("acClose").onclick = () => { $("acPass").value = ""; closeSure(); $("dlgAccount").close(); };

const typed = () => [$("acEmail").value.trim(), $("acPass").value];
async function enter(how, done) {
  const [email, pass] = typed();
  if (!email) throw { code: "auth/missing-email" }; if (!pass) throw { code: "auth/missing-password" };
  await queue.catch(() => {});                                     // let a save in progress finish as the old player
  me = await cloud[how](email, pass); $("acPass").value = ""; draw();
  try { await sync(true); say(done); } catch (e) { say(`You're logged in, but ${why(e).replace(/^./, c => c.toLowerCase())}`, true); }
}
$("acForm").onsubmit = e => { e.preventDefault(); run("Logging in…", () => enter("logIn", "You're logged in.")); };
$("acNew").onclick = () => run("Making your login…", () => enter("signUp", "All set. Your game is saved to this login."));
$("acForgot").onclick = () => run("Sending…", async () => { const [email] = typed(); if (!email) throw { code: "auth/missing-email" }; await cloud.resetPassword(email); say("If that email has a login, a reset link is on its way. Check your spam folder too."); });

let sure = "";
const confirmThis = (kind, text, yes) => () => { sure = kind; say(""); $("acSureText").textContent = text; $("acSureL").hidden = kind !== "del"; $("acYes").textContent = yes; $("acSure").hidden = false; };
$("acOut").onclick = confirmThis("out", "Your game gets saved online first. Then this device starts a new game until you log in again.", "Log out");
$("acDel").onclick = confirmThis("del", "This erases your login and online save for good. The game on this device stays.", "Delete");
$("acNo").onclick = closeSure;
$("acSure").onsubmit = e => {
  e.preventDefault();
  if (sure === "out") run("Saving first…", async () => { await sync(true); await cloud.logOut(); localStorage.removeItem(SYNC); await swap(null, "Logged out. Log in any time to get your game back."); });
  else run("Deleting…", async () => {
    const pass = $("acPass2").value; if (!pass) throw { code: "auth/missing-password" };
    await queue.catch(() => {}); await cloud.deleteAccount(pass); me = null; localStorage.removeItem(SYNC); last = null; closeSure(); say("Your login and online save are gone. This device keeps its game.");
  });
};

async function start() {
  try { const t = sessionStorage.getItem(SAID); if (t) { sessionStorage.removeItem(SAID); Game.toast(t, 2600); } } catch { /* fine */ }
  cloud = await import("./firebase.bundle.js?v=2"); me = await cloud.ready(); draw(); sync();
  const changed = () => mark(Game.state) !== last;
  setInterval(() => changed() && !working && sync(), EVERY);
  document.addEventListener("visibilitychange", () => { if (!working && (!document.hidden || changed())) sync(); });   // coming back looks for play on another phone
}
if (!(config.apiKey && config.projectId && config.appId)) $("acLine").hidden = true;
else start().catch(e => { $("acLine").hidden = true; console.warn("Online saving is off:", e.code || e.message); });
