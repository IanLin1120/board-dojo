/* ============================================================
   環遊地王 v3.17（一）：加蓋級數照圈數開放、鏡頭馬上跟到下一位、火車高鐵的跟車視角
   ============================================================ */
/* ---------- 買地時可以一起蓋幾級 ----------
   第 1、2 圈只能買地；第 3、5、7、9 圈起依序開放 1、2、3、4 級（最高還是地標） */
MOD.upCap = p => Math.max(0, Math.min(4, Math.floor((p.laps || 0) / 2)));
/* 踩到自己的地：第 1 圈還不能升級，第 2 圈起至少 1 級，之後跟買地一樣 */
MOD.ownCap = p => (p.laps || 0) < 1 ? 0 : Math.max(1, MOD.upCap(p));
MOD.capTx = p => { const g = MO.g, c = MOD.upCap(p); return c >= Math.min(4, MOD.ups(g)) || c * 2 + 3 > g.o.lap ? '' : `第 ${c * 2 + 3} 圈起，買地可以同時蓋 ${c + 1} 級`; };
MO.upOpt = (p, x, pre, base, cap) => { const g = MO.g, O = [], m = cap == null ? MOD.upCap(p) : cap; for (let n = 1; n <= m; n++) { const r = MOD.upN(g, x, p, n); if (r.k < n || r.c + (base || 0) > p.cash) break; O.push([pre + n, r]); } return O; };

/* ---------- 換人時鏡頭馬上跟上 ----------
   以前鏡頭用同一種速度慢慢飄過去，從監獄、醫院、外星基地回到棋盤要一秒多，
   下一位骰子都擲完了才看到人；災害的特寫鏡頭也可能還沒放掉 */
MO.camR = now => { const c = MO.cq; if (!c || now > c.t) return 3; return 3 + 7 * Math.min(1, (now - c.t0) / 160); };
MO.catchUp = async i => { const Z = MO.Z, d = Z && Z.D[i]; if (!d || MO.sv || IM.on || document.hidden) return; MO.cs = null; MO.pk3 = null; MO.focus(i); if (MO.view === 'a' || MO.man) return; const far = () => Math.hypot(Z.tgt.x - d.G.position.x, Z.tgt.z - d.G.position.z), D = far(); if (D < 2.4) return; const t = performance.now(); MO.cq = {t0: t, t: t + 900}; await new Promise(res => Z.tw.push({t0: t, d: Math.min(560, 330 + D * 11), f() {}, res})); };
{ const tu = MO.turn; MO.turn = async p => { const g = MO.g; if (g && !g.over && !p.out) await MO.catchUp(p.i); if (MO.g !== g) throw MO.STOP; return tu(p); }; }

/* ---------- 火車、高鐵：鏡頭在車尾後上方，車頭永遠朝畫面前方 ---------- */
MO.RAIL = {hsr: {v: 8.2, a: .16, b: .24, lo: 2600, hi: 8200}, rail: {v: 5.6, a: .16, b: .22, lo: 2600, hi: 7000}};
{ const r0 = MO.rideFx; MO.rideFx = async function (p, from, to, k) { const K = MO.RAIL[k], Z = MO.Z; if (!K || !Z) return r0.apply(this, arguments); if (MO.railGo) return MO.railGo(p, from, to, k);
  /* 任務「搭車」照算 */ MO.msAdd(p, 'ride'); const g = MO.g, N = g.T.length, d = Z.D[p.i], V = MO.veh3(k), hs = k === 'hsr', gap = 1.32, steps = ((to - from) % N + N) % N || N, gy = i => MO.gy ? MO.gy(i) : .9, mod = i => (i % N + N) % N, ctr = i => { const t = MO.tile(mod(i)); return new THREE.Vector3(t.x, gy(mod(i)) + .08, t.z); };
  /* 路線：前後各多接幾格，車廂才有路可以排；用圓滑的曲線過彎，車子才不會一格一格折 */
  const P = []; for (let i = -3; i <= steps + 2; i++) P.push(ctr(from + i)); const C = new THREE.CatmullRomCurve3(P, false, 'centripetal'), M = P.length * 14, S = [0], Q = [C.getPoint(0)]; for (let i = 1; i <= M; i++) { const v = C.getPoint(i / M); S.push(S[i - 1] + v.distanceTo(Q[i - 1])); Q.push(v); }
  const at = s => { s = Math.max(0, Math.min(S[M], s)); let a = 0, b = M; while (b - a > 1) { const m = (a + b) >> 1; if (S[m] <= s) a = m; else b = m; } return Q[a].clone().lerp(Q[b], (s - S[a]) / Math.max(1e-6, S[b] - S[a])); }, sOf = j => S[Math.round(j / (P.length - 1) * M)], s0 = sOf(3), s1 = sOf(3 + steps), tot = s1 - s0;
  /* 起步加速、中間等速、進站減速 */ const {a, b} = K, A = 1 - a / 2 - b / 2, ez = q => (q < a ? q * q / (2 * a) : q > 1 - b ? A - (1 - q) * (1 - q) / (2 * b) : q - a / 2) / A, /* 遊戲速度調快時，車子最多只快到四分之三的時間，免得看不清楚 */ ms = Math.max(K.lo, Math.min(K.hi, tot / K.v / A * 1000)) * Math.max(1, .75 / Math.max(.05, MO.sp())), cars = V.userData.cars, wrap = x => ((x + Math.PI) % 6.2832 + 6.2832) % 6.2832 - Math.PI;
  const hd = s => { const u = at(s - .5), w = at(s + 1.1); return Math.atan2(w.x - u.x, w.z - u.z); }, put = s => cars.forEach((c, j) => { const u = at(s - j * gap - .3), w = at(s - j * gap + .3), v = at(s - j * gap); c.position.copy(v); c.rotation.set(-Math.atan2(w.y - u.y, Math.hypot(w.x - u.x, w.z - u.z)), Math.atan2(w.x - u.x, w.z - u.z), 0, 'YXZ'); });
  /* 擋在路上的人跳起來讓車子過 */ const others = g.P.filter(q => q.i !== p.i && !q.out && !q.cell && Z.D[q.i]).map(q => ({d: Z.D[q.i], h: 0})), hop = dt => others.forEach(o => { const v = o.d.G.position; let m = 9; cars.forEach((c, j) => { m = Math.min(m, Math.hypot(c.position.x - v.x, c.position.z - v.z) - (j ? 0 : .55)); }); const t = m < 1.25 ? 1.3 : 0; if (!t && !o.h) return; o.h += (t - o.h) * Math.min(1, dt * (t ? 13 : 7)); if (!t && o.h < .015) o.h = 0; o.d.dy = o.h; });
  /* 晚上車窗亮燈、車身微微發亮，才看得清楚 */ const nm = new Map(); if (T3.nu.value > .05) V.traverse(o => { if (!o.isMesh || !o.material.isMeshStandardMaterial) return; let c = nm.get(o.material); if (!c) { c = o.material.clone(); const w = c.color.getHexString() === '26364d'; c.emissive = new THREE.Color(w ? '#ffd27a' : '#' + c.color.getHexString()); c.emissiveIntensity = w ? 1.1 : .3; nm.set(o.material, c); } o.material = c; });
  Z.s.add(V); put(s0); Sfx.play('deal'); thud(30); if (d) { d.ride = 1; MO.fx(d.G.position.x, .6, d.G.position.z, MOD.ICON[k] || '✨', 6, {sp: .6, up: .8, s: .3}); }
  const look = () => { if (!d) return; const o = cars[0]; o.updateMatrixWorld(true); const v = o.localToWorld(o.userData.seat.clone()); d.G.position.x = v.x; d.G.position.z = v.z; d.y0 = v.y; d.dy = 0; d.G.rotation.y = o.rotation.y; };
  /* 鏡頭：方向慢慢跟著車頭轉，位置緊跟著車 */ let yaw = Z.yaw == null ? hd(s0) : Z.yaw, last = performance.now(), lt = 0; yaw += 0; const cam = s => { const now = performance.now(), dt = Math.min(.08, Math.max(0, (now - last) / 1000)); last = now; yaw += wrap(hd(s + 1.2) - yaw) * (1 - Math.exp(-dt * 4.2)); if (!MO.sv && !IM.on) { const h = cars[0].position, v = new THREE.Vector3(h.x + Math.sin(yaw) * .9, h.y + .35, h.z + Math.cos(yaw) * .9); if (!MO.cs || !MO.cs.rail) { MO.shot(v, MO.RAILR || 2.5, 900, {el: .5, yaw, q: 1.2}); if (MO.cs) MO.cs.rail = 1; } if (MO.cs) { MO.cs.v.copy(v); MO.cs.yaw = yaw; MO.cs.t = now + 700; MO.cs.q = Math.min(4.2, MO.cs.q + dt * 5); Z.yaw = yaw; } } return dt; };
  try { /* 先轉到車頭朝前再開 */ await MO.anim(620, () => { put(s0); look(); hop(cam(s0)); });
    await MO.anim(ms, q => { const s = s0 + ez(q) * tot; put(s); const h = cars[0].position; cars.forEach((c, j) => { c.position.y += Math.sin(q * ms / 1000 * 24 + j) * (hs ? .006 : .012); }); look(); hop(cam(s)); if (q - lt > (hs ? .03 : .045)) { lt = q; if (hs) MO.fxA(cars[2].position.x, h.y + .3, cars[2].position.z, '💨', 1, {sp: .25, up: .05, s: .3, life: .4}); else { const r = cars[0].rotation.y; MO.fxA(h.x + Math.sin(r) * .62, h.y + 1.0, h.z + Math.cos(r) * .62, '💨', 1, {sp: .12, up: .75, s: .3, life: .8}); } } if (Math.random() < (hs ? .1 : .06)) thud(5); });
    await MO.anim(260, () => { put(s1); look(); hop(cam(s1)); }); }
  finally { Z.s.remove(V); nm.forEach(c => c.dispose()); others.forEach(o => { o.d.dy = 0; }); if (MO.cs && MO.cs.rail) MO.cs.t = performance.now() + 320; if (d) { d.ride = 0; const [x1, z1] = MO.spot(p.i, to); d.G.position.x = x1; d.G.position.z = z1; d.y0 = gy(to); d.dy = 0; d.G.rotation.y = hd(s1); MO.fx(x1, .5, z1, '✨', 8, {sp: .8, up: 1, s: .26}); } MO.focus(p.i); } }; }

/* ---------- 天神和惡魔：第 3 圈起才出現，每一圈先抽這一圈會來幾次（可能 0 次），最多兩次 ---------- */
MOD.GD0 = 2; MOD.GDP = [.4, .4];
MOD.gdOk = g => { const t = MOD.top(g); if (t < MOD.GD0) return false; if (!g.gd || g.gd.t !== t || g.gd.m == null) { const r = MO.rnd(); g.gd = {t, n: 0, m: r < MOD.GDP[0] ? 0 : r < MOD.GDP[0] + MOD.GDP[1] ? 1 : MOD.GDMAX}; } return g.gd.n < g.gd.m; };
