/* ============ 通用搜尋（西洋棋、象棋共用）：疊代加深＋PVS＋置換表＋空步裁剪＋靜態搜尋 ============ */
const MATE = 30000;
function mkRand(seed) { let s = seed >>> 0 || 1; return () => { s ^= s << 13; s ^= s >>> 17; s ^= s << 5; return (s >>> 0) / 4294967296; }; }
/* 洗牌用的亂數：直接向手機系統拿加密等級的亂數（和產生金鑰同一種），不從固定種子推算，所以排列無法預測、也不會重複 */
const trueR = (() => { const C = globalThis.crypto; if (!C || !C.getRandomValues) return Math.random; const B = new Uint32Array(512); let i = 512; return () => { if (i > 510) { C.getRandomValues(B); i = 0; } const a = B[i++] >>> 5, b = B[i++] >>> 6; return (a * 67108864 + b) / 9007199254740992; }; })();
function makeSearch(G) {
  const SZ = 1 << 18, kH = new Int32Array(SZ), kM = new Int32Array(SZ), kS = new Int16Array(SZ), kD = new Int8Array(SZ), kF = new Uint8Array(SZ);
  const hist = new Int32Array(1 << 14), killers = new Int32Array(256), P = G.P; let nodes = 0, stopAt = 0, stopped = false, maxN = 0, excl = null, ban = null;
  const buf = []; for (let i = 0; i < 128; i++) buf.push({m: [], s: []});
  const tick = () => { if ((++nodes & 1023) === 0 && (Date.now() > stopAt || nodes > maxN)) stopped = true; };
  function order(L, tt, ply) { const m = L.m, s = L.s; s.length = m.length; for (let i = 0; i < m.length; i++) { const x = m[i], c = G.b[(x >> 7) & 127];
      s[i] = x === tt ? 1e9 : c ? 1e7 + Math.abs(G.val[Math.abs(c)]) * 16 - Math.abs(G.val[Math.abs(G.b[x & 127])]) : (x >> 14) & 7 ? 9e6 : killers[ply * 2] === x ? 8e6 : killers[ply * 2 + 1] === x ? 7e6 : hist[x & 16383]; } }
  function pick(L, i) { const m = L.m, s = L.s; let b = i; for (let j = i + 1; j < m.length; j++) if (s[j] > s[b]) b = j; if (b !== i) { let t = m[i]; m[i] = m[b]; m[b] = t; t = s[i]; s[i] = s[b]; s[b] = t; } return m[i]; }
  function qs(a, be, ply, qd) { tick(); if (stopped) return 0; const chk = G.inCheck(P.stm); let best = -MATE + ply;
    if (!chk || qd > 6) { best = G.evalStm(); if (best >= be) return best; if (best > a) a = best; } if (ply > 90 || qd > 12) return G.evalStm();
    const L = buf[ply]; L.m.length = 0; G.gen(L.m, !(chk && qd <= 6)); order(L, 0, ply); let n = 0;
    for (let i = 0; i < L.m.length; i++) { const m = pick(L, i); if (!chk && best + Math.abs(G.val[Math.abs(G.b[(m >> 7) & 127])]) + 220 < a && !((m >> 14) & 7)) continue;
      if (!G.make(m)) continue; n++; const v = -qs(-be, -a, ply + 1, qd + 1); G.unmake(); if (stopped) return 0; if (v > best) { best = v; if (v > a) { a = v; if (a >= be) break; } } }
    return best; }
  function ab(d, a, be, ply, nul) { if (ply && G.rep) { const r = G.rep(ply); if (r !== null) return r; } const chk = G.inCheck(P.stm); if (chk && ply < 40) d++; if (d <= 0) return qs(a, be, ply, 0); tick(); if (stopped) return 0; if (ply > 90) return G.evalStm();
    const a0 = a, ix = P.h1 & (SZ - 1); let tt = 0; if (kH[ix] === P.h2 && kF[ix]) { tt = kM[ix]; if (ply && kD[ix] >= d) { let s = kS[ix]; if (s > 29000) s -= ply; else if (s < -29000) s += ply; const f = kF[ix]; if (f === 1 || f === 2 && s >= be || f === 3 && s <= a) return s; } }
    if (nul && !chk && d >= 3 && ply && be - a === 1 && G.nullOk() && G.evalStm() >= be) { G.makeNull(); const v = -ab(d - 3 - (d > 6 ? 1 : 0), -be, -be + 1, ply + 1, false); G.unmakeNull(); if (stopped) return 0; if (v >= be && v < 29000) return v; }
    const L = buf[ply]; L.m.length = 0; G.gen(L.m, false); order(L, tt, ply); let best = -MATE + ply, bm = 0, n = 0;
    for (let i = 0; i < L.m.length; i++) { const m = pick(L, i), q = !G.b[(m >> 7) & 127] && !((m >> 14) & 7); if (!ply && excl && excl.includes(m)) continue; if (!G.make(m)) continue; n++; let v;
      if (n === 1) v = -ab(d - 1, -be, -a, ply + 1, true);
      else { let r = 0; if (q && d >= 3 && n > 3 && !chk) r = (n > 10 ? 2 : 1) + (d > 7 ? 1 : 0); v = -ab(d - 1 - r, -a - 1, -a, ply + 1, true); if (v > a && r) v = -ab(d - 1, -a - 1, -a, ply + 1, true); if (v > a && v < be) v = -ab(d - 1, -be, -a, ply + 1, true); }
      G.unmake(); if (stopped) return 0;
      if (v > best) { best = v; bm = m; if (v > a) { a = v; if (a >= be) { if (q) { if (killers[ply * 2] !== m) { killers[ply * 2 + 1] = killers[ply * 2]; killers[ply * 2] = m; } hist[m & 16383] += d * d; if (hist[m & 16383] > 6e6) for (let k = 0; k < 16384; k++) hist[k] >>= 1; } break; } } } }
    if (!n) return ply || !excl ? (chk ? -MATE + ply : G.stale(ply)) : -MATE * 2;
    if (!(excl && !ply)) { let s = best; if (s > 29000) s += ply; else if (s < -29000) s -= ply; kH[ix] = P.h2; kM[ix] = bm; kS[ix] = s; kD[ix] = d; kF[ix] = best >= be ? 2 : best > a0 ? 1 : 3; }
    rootBest = ply ? rootBest : bm; return best; }
  let rootBest = 0;
  /* 主變化：沿著置換表往下走 */
  function pvOf(m0, max) { const out = [m0]; let k = 0; if (!G.make(m0)) return out; k++; const seen = new Set([P.h1 + ':' + P.h2]);
    while (k < max) { const ix = P.h1 & (SZ - 1); if (kH[ix] !== P.h2 || !kF[ix] || !kM[ix]) break; const L = []; G.gen(L, false); if (!L.includes(kM[ix]) || !G.make(kM[ix])) break; const key = P.h1 + ':' + P.h2; if (seen.has(key)) { G.unmake(); break; } seen.add(key); out.push(G.last()); k++; }
    while (k--) G.unmake(); return out; }
  /* opt: {ms, depth, multi, nodes}；回傳 [{m, s, d, pv}]，由好到壞 */
  return function search(opt) { /* ban：這一步不能走的（重複走） */ ban = opt.ban && opt.ban.length ? opt.ban : null; nodes = 0; stopped = false; maxN = opt.nodes || 1e12; stopAt = Date.now() + (opt.ms || 1000); hist.fill(0); killers.fill(0); if (opt.fresh) kF.fill(0); let res = []; const legal = []; G.gen(legal, false); const ok = legal.filter(m => { if (ban && ban.includes(m) || !G.make(m)) return false; G.unmake(); return true; });
    if (!ok.length) return []; const multi = Math.min(opt.multi || 1, ok.length);
    for (let d = 1; d <= (opt.depth || 40); d++) { const cur = []; excl = ban;
      for (let k = 0; k < multi; k++) { excl = k ? cur.map(x => x.m).concat(ban || []) : ban; rootBest = 0; const s = ab(d, -MATE * 2, MATE * 2, 0, false); if (stopped) break; if (!rootBest) break; cur.push({m: rootBest, s, d, pv: null}); cur[cur.length - 1].pv = pvOf(rootBest, 14); }
      if (stopped && cur.length < multi) { if (!res.length && cur.length) res = cur; break; } cur.sort((x, y) => y.s - x.s); res = cur; if (multi === 1 && Math.abs(cur[0].s) > MATE - d && !opt.full) break; if (multi === 1 && ok.length === 1 && d > 4) break; if (cur.every(x => Math.abs(x.s) > 29000 && MATE - Math.abs(x.s) <= d)) break; }
    excl = null; if (!res.length) res = [{m: ok[0], s: 0, d: 0, pv: [ok[0]]}]; res.nodes = nodes; return res; };
}
