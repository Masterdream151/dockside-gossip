/* plays the real rules like a sensible person: several sessions a day, serves, merges, taps what the nearest order needs */
window.runBot = (days, perDay = 6, seed = 1, sloppy = 0) => {
  let s = seed * 7919 + 17; Math.random = () => (s = (s * 48271) % 2147483647) / 2147483647;
  const G = window.Game, S = () => G.state, B = () => S().board, item = c => c.item?.kind === 'item';
  const log = { sessions: [], orders: [], level: [], dead: 0, deadAt: [], sold: 0, skips: 0 }; let spent = 0, born = {}, sess;
  const start = window.__now, act = n => { window.__now += n * 1100; sess.acts += n; };
  const free = () => B().filter(c => c.state === 'empty').length;
  const need = () => { const n = {}; for (const o of S().orders) for (const w of o.items) n[w.chain + w.tier] = (n[w.chain + w.tier] || 0) + 1; return n; };
  const lvLog = {}; const mark = () => { const L = S().player.level; if (!lvLog[L]) lvLog[L] = +((window.__now - start) / 864e5).toFixed(2); };
  const serveAll = () => { let any = false; for (const o of [...S().orders]) if (!G.Orders.match(o).includes(-1)) { const e = spent - (born[o.id]?.e ?? 0), L = S().player.level, r = G.Orders.serve(o.id); if (r) { log.orders.push({ L, units: o.items.reduce((n, w) => n + 2 ** (w.tier - 1), 0), top: Math.max(...o.items.map(w => w.tier)), coins: o.coins, age: (window.__now - (born[o.id]?.t ?? start)) / 36e5, n: o.items.length, auto: !!o.auto }); act(2); any = true; G.Orders.fill(); note(); mark(); } } return any; };
  const note = () => { for (const o of S().orders) born[o.id] ||= { t: window.__now, e: spent }; };
  const mergeAll = () => {
    let any = false, go = true;
    while (go) {
      go = false; const n = need(), by = {};
      B().forEach((c, i) => { if (!item(c) || c.state === 'empty' || c.state === 'sealed') return; const k = c.item.chain + c.item.tier; (by[k] ||= { f: [], l: [] })[c.state === 'occupied' ? 'f' : 'l'].push(i); });
      for (const k in by) {
        const { f, l } = by[k]; if (!f.length) continue; const from = f[0];
        if (l.length && G.canMerge(from, l[0]) && !(f.length <= (n[k] || 0) && free() > 6)) { G.dropRule(from, l[0]); act(1); go = any = true; break; }
        if (f.length >= 2 + Math.min(1, n[k] || 0) * (free() > 5 ? 1 : (n[k] || 0)) || (f.length >= 2 && !n[k])) {
          /* merge beside sealed tiles when there is a choice */
          const near = i => [i - 1, i + 1, i - 7, i + 7].filter(j => j >= 0 && j < 63 && (Math.abs(j - i) === 7 || Math.floor(j / 7) === Math.floor(i / 7)) && B()[j].state === 'sealed').length;
          const seal = B().findIndex((c, i) => c.state === 'empty' && near(i)); let a = f[0], b = f[1];
          if (!near(b) && seal >= 0 && G.canMerge(a, b)) { G.dropRule(b, seal); act(1); b = seal; }
          if (G.canMerge(a, b)) { G.dropRule(a, b); act(1); go = any = true; break; }
        }
      }
    }
    return any;
  };
  const tools = () => { B().forEach((c, i) => { if (!item(c) || c.state !== 'occupied') return;
      if (c.item.chain === 'storm' && (S().energy < 55 || free() < 6)) { S().energy += G.ITEMS.storm.gives[c.item.tier - 1]; B()[i] = { state: 'empty', item: null }; act(1); }
      else if (c.item.chain === 'parts' || c.item.chain === 'tool') { const t = B().findIndex((x, j) => G.canUse(i, j) && (c.item.chain === 'parts' || (c.item.tier === 3 && x.state === 'locked_dusty'))); if (t >= 0) { G.dropRule(i, t); act(1); } } }); };
  const makeRoom = () => {
    const n = need(), c = B().map((c, i) => ({ c, i })).filter(({ c }) => c.state === 'occupied' && item(c) && !n[c.item.chain + c.item.tier]);
    const slot = S().storage.slots.findIndex((x, k) => !x && k < S().storage.unlocked);
    const wants = {}; for (const o of S().orders) for (const w of o.items) wants[w.chain] = Math.max(wants[w.chain] || 0, w.tier);
    const keep = x => { const it = x.c.item; return (wants[it.chain] || 0) > it.tier ? 1 : 0; };
    c.sort((a, b) => keep(a) - keep(b) || a.c.item.tier - b.c.item.tier || (S().board.filter(x => x.item?.chain === a.c.item.chain && x.item?.tier === a.c.item.tier).length) - 0);
    if (!c.length) return false; const v = c[0];
    if (slot >= 0 && v.c.item.tier > 2) S().storage.slots[slot] = v.c.item; else { S().coins += G.CONFIG.sell[v.c.item.tier - 1]; log.sold++; }
    B()[v.i] = { state: 'empty', item: null }; act(2); return true;
  };
  const fromCrate = () => { if (free() > 14) S().storage.slots.forEach((x, k) => { if (x && free() > 12) { G.Storage.take(k); act(1); } }); };
  const chainCost = (ch, t) => { let have = 0; for (const c of B()) if (item(c) && c.state === 'occupied' && c.item.chain === ch && c.item.tier <= t) have += 2 ** (c.item.tier - 1); return Math.max(0, 2 ** (t - 1) - have); };
  const session = () => {
    sess = { acts: 0, start: window.__now, lv: S().player.level, e0: S().energy, served: log.orders.length }; let guard = 0, idle = 0, why = 'energy';
    if (G.Shop.ready()) { S().shop.giftAt = G.clock() + 864e5; S().energy += 25; const f = G.giveItem(G.mkItem('tea', 2)); }
    if (G.Calendar.ready()) { const D = S().daily; if (D.claimed >= 30) D.claimed = 0; const w = G.LOGIN[D.claimed++]; D.last = Math.floor(G.clock() / 864e5); S().coins += w.coins || 0; S().gems += w.gems || 0; (w.items || []).forEach(([c, t]) => G.giveItem(G.mkItem(c, t))); }
    while (guard++ < 5000) {
      G.syncEnergy(); while (S().mail.length && free() > 0) { const it = S().mail.shift(); G.giveItem(it); }
      const g = Object.keys(G.GENERATORS).find(k => G.GENERATORS[k].unlock <= S().player.level && !G.owned(k)); if (g && free()) B()[G.nearestEmpty(60)] = { state: 'occupied', item: { uid: 'g' + g, kind: 'generator', gen: g } };
      note(); mark(); if (serveAll()) continue; tools(); if (mergeAll()) continue; fromCrate();
      for (let c; (c = G.Story.next()) && S().coins >= c.cost;) { S().story.queue = []; S().story.day = c.day; if (!G.Story.buy(c.id)) break; S().story.queue = []; log.story = [c.id, +((window.__now - start) / 864e5).toFixed(2)]; }
      if (free() === 0) { if (!makeRoom()) { log.dead++; log.deadAt.push([S().player.level, +((window.__now - start) / 864e5).toFixed(1)]); why = 'stuck'; break; } continue; }
      /* what the cheapest order still needs */
      const gens = {}; B().forEach((c, i) => { if (c.item?.kind === 'generator' && c.state === 'occupied') gens[G.GENERATORS[c.item.gen].chain] = i; });
      const plan = S().orders.filter(o => !o.auto || 1).map(o => ({ o, cost: o.items.reduce((n, w) => n + (B().some(c => c.state === 'occupied' && c.item.chain === w.chain && c.item.tier === w.tier) ? 0 : chainCost(w.chain, w.tier)), 0) })).sort((a, b) => a.cost - b.cost);
      let fired = false;
      if (sloppy && Math.random() < sloppy) { const g = Object.values(gens), r = G.fireRule(g[Math.floor(Math.random() * g.length)]); if (r.ok) { spent += r.cost; act(1); continue; } }
      for (const { o } of plan) { for (const w of o.items) { if (B().some(c => c.state === 'occupied' && c.item?.chain === w.chain && c.item?.tier === w.tier)) continue; const i = gens[w.chain]; if (i == null || (free() < 4 && plan.indexOf(plan.find(p => p.o === o)) > 0)) continue; const e = S().energy, r = G.fireRule(i); if (r.ok) { spent += e - S().energy; act(1); fired = true; break; } } if (fired) break; }
      if (!fired) for (const ch in gens) { if (ch !== 'honey' && S().energy < 1) continue; if (free() < 8) break; const e = S().energy, r = G.fireRule(gens[ch]); if (r.ok) { spent += e - S().energy; act(1); fired = true; break; } }
      if (!fired) { const cd = Math.min(...Object.values(gens).map(i => G.coolLeft(B()[i].item.gen)).filter(x => x > 0)); if (S().energy >= 1 && cd < 95000 && idle < 25) { idle++; window.__now += cd + 200; continue; } if (S().energy < 1) why = 'energy'; else if (free() < 8 && makeRoom()) continue; else why = 'waiting'; break; }
    }
    log.sessions.push({ d: +((sess.start - start) / 864e5).toFixed(2), lv: S().player.level, min: +((window.__now - sess.start) / 6e4).toFixed(1), served: log.orders.length - sess.served, why, free: free(), locked: B().filter(c => c.state === 'locked_dusty' || c.state === 'sealed').length });
  };
  G.Orders.fill(); const gap = 15 * 36e5 / perDay;
  for (let d = 0; d < days; d++) { const day0 = start + d * 864e5; for (let k = 0; k < perDay; k++) { window.__now = Math.max(window.__now, day0 + k * gap); session(); } }
  log.board = B().map(c => c.item ? (c.item.chain ? c.item.chain + c.item.tier : c.item.gen || '?') + (c.state === 'occupied' ? '' : '*') : '.'); log.crate = S().storage.slots.map(x => x && x.chain + x.tier); log.lv = lvLog; log.spent = spent; log.end = { level: S().player.level, coins: S().coins, gems: S().gems, chores: S().story.done.length, orders: S().orders.map(o => o.items.map(w => w.chain + w.tier).join('+')) }; return log;
};
