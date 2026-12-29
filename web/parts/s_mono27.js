/* ============================================================
   環遊地王 v3.10（一）：平順的環狀路線。每張地圖一種圓潤的形狀，格子沿著曲線等距排開，
   房子一律在外側，相鄰的地不會貼在一起
   ============================================================ */
/* 每張地圖的輪廓（凸多邊形，順時針，從右下角開始；最後會磨圓） */
MO.SHV = {
  tw: [[7.4, 8.2], [3.4, 8.4], [.2, 5.4], [1.6, 1.8], [5.8, 0], [9.8, 1.4], [10.2, 5]],
  tpe: [[8.4, 8], [1.8, 8], [0, 3.6], [5.1, 0], [10.2, 3.6]],
  jp: [[8.8, 6.8], [5, 8.4], [1, 8], [0, 4.8], [2.8, 1.4], [7.2, 0], [10.4, 1], [10.6, 4.2]],
  kr: [[8.6, 8], [1.4, 8], [0, 4.6], [1.6, .3], [7.2, 0], [10.2, 3.2]],
  cn: [[8.4, 8], [2.4, 8], [0, 4.2], [2.2, 0], [8.2, 0], [10.8, 3.8]],
  eu: [[8.8, 7.4], [5.2, 8.3], [1.6, 7.4], [0, 4.1], [1.6, .9], [5.2, 0], [8.8, .9], [10.4, 4.1]],
  us: [[10.6, 7.6], [0, 7.6], [0, 0], [10.6, 0]],
  sea: [[9.6, 6.4], [6, 8.4], [1.6, 7.6], [0, 4.2], [1.4, 1.2], [5, 0], [9, 1], [10.8, 3.6]],
  world: [[9, 7.2], [5.4, 8], [1.8, 7.2], [0, 4], [1.8, .8], [5.4, 0], [9, .8], [10.8, 4]],
  af: [[6.8, 8.6], [3.6, 8.6], [.8, 5.2], [0, 1.8], [2.8, 0], [8.2, 0], [10.4, 2.2], [9.6, 5.4]],
  au: [[9.2, 8], [1.6, 7.6], [0, 3.2], [3, .2], [7.6, 0], [10.6, 4.4]],
  vc: [[8.2, 8], [2.4, 8], [0, 5.6], [0, 2.4], [2.4, 0], [8.2, 0], [10.6, 2.4], [10.6, 5.6]]
};
MO.SP = 2.46;   /* 相鄰兩格中心的距離（以前 2.2） */
MO.PD = 1.8;    /* 房子的地離格子中心多遠（以前 1.6） */
MO.curve = (N, mk) => { let V = (MO.SHV[mk] || MO.SHV.eu).map(p => p.slice()); for (let k = 0; k < 5; k++) { const W = []; V.forEach((p, i) => { const q = V[(i + 1) % V.length], c = k ? .25 : .3; W.push([p[0] + (q[0] - p[0]) * c, p[1] + (q[1] - p[1]) * c], [p[0] + (q[0] - p[0]) * (1 - c), p[1] + (q[1] - p[1]) * (1 - c)]); }); V = W; }
  const len = [0]; for (let i = 1; i <= V.length; i++) { const a = V[i - 1], b = V[i % V.length]; len[i] = len[i - 1] + Math.hypot(b[0] - a[0], b[1] - a[1]); } const T = len[V.length], k = N * MO.SP / T; let j = 0; const P = [];
  for (let i = 0; i < N; i++) { const s = i * T / N; while (len[j + 1] < s) j++; const a = V[j], b = V[(j + 1) % V.length], t = (s - len[j]) / (len[j + 1] - len[j] || 1); P.push([(a[0] + (b[0] - a[0]) * t) * k, (a[1] + (b[1] - a[1]) * t) * k]); } return {P, V: V.map(p => [p[0] * k, p[1] * k])}; };
MO.padFix = () => {};
MO.lay = g => { const M = MMAP[g.o.map] || MMAP.tw, N = g.T.length, {P: P0, V: V0} = MO.curve(N, g.o.map); let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9; V0.forEach(([x, z]) => { x0 = Math.min(x0, x); x1 = Math.max(x1, x); z0 = Math.min(z0, z); z1 = Math.max(z1, z); }); const cx = (x0 + x1) / 2, cz = (z0 + z1) / 2, mv = p => [p[0] - cx, p[1] - cz], P = P0.map(mv), V = V0.map(mv), hx = (x1 - x0) / 2, hz = (z1 - z0) / 2;
  /* 每一格的行進方向（R）和外側方向（B） */ const R = P.map((p, i) => { const a = P[(i - 1 + N) % N], b = P[(i + 1) % N]; return Math.atan2(b[0] - a[0], b[1] - a[1]); }), B = P.map((p, i) => { const n = [Math.cos(R[i]), -Math.sin(R[i])]; return MO.pip(V, p[0] + n[0] * .5, p[1] + n[1] * .5) ? [-n[0], -n[1]] : n; });
  const L = MO.L = {U: MO.SP, P, V, B, R, M, flat: 1, mode: P.map(() => 'walk'), pk: [], out: [], Y: P.map(() => .9), BY: P.map(() => .9), b: [-hx - 3.4, hx + 3.4, -hz - 3.4, hz + 3.4], ctr: [0, 0]}; L.span = Math.max(L.b[1] - L.b[0], L.b[3] - L.b[2]) - 3; L.ins = (x, z) => MO.pip(V, x, z); L.sd = (x, z) => L.ins(x, z) ? 1 : -1; L.on = (x, z) => x > L.b[0] + .4 && x < L.b[1] - .4 && z > L.b[2] + .4 && z < L.b[3] - .4; L.H = L.H0 = () => .9;
  /* 監獄、醫院：在各自門口的正內側，離路面有固定距離；兩棟太近就往旁邊挪 */ const clr = (x, z) => Math.min(...P.map(q => Math.hypot(q[0] - x, q[1] - z))), put = (i, o) => { let bs = -1e9, bp = [0, 0]; for (let x = L.b[0]; x < L.b[1]; x += .2) for (let z = L.b[2]; z < L.b[3]; z += .2) { if (!L.ins(x, z)) continue; const dj = Math.hypot(x - P[i][0], z - P[i][1]), c = clr(x, z), sc = Math.min(0, c - 2.45) * 3 - Math.abs(dj - 2.7) - (o ? Math.max(0, 3.4 - Math.hypot(x - o[0], z - o[1])) * 3 : 0) + (-(x - P[i][0]) * B[i][0] - (z - P[i][1]) * B[i][1]) * .12; if (sc > bs) { bs = sc; bp = [x, z]; } } return bp; };
  const j = g.T.findIndex(x => x.t === 'jx'), h = g.T.findIndex(x => x.t === 'hx'); L.jx = j; L.hx = h; L.J = j >= 0 ? put(j) : [0, 0]; L.Jr = j >= 0 ? Math.atan2(P[j][0] - L.J[0], P[j][1] - L.J[1]) : 0; L.Q = h >= 0 ? put(h, j >= 0 ? L.J : null) : null; if (L.Q) L.Qr = Math.atan2(P[h][0] - L.Q[0], P[h][1] - L.Q[1]);
  /* 中央廣場 */ let best = [0, 0], bd = -1; for (let x = L.b[0]; x < L.b[1]; x += .3) for (let z = L.b[2]; z < L.b[3]; z += .3) { if (!L.ins(x, z)) continue; const dd = Math.min(clr(x, z) - 1.2, j >= 0 ? Math.hypot(L.J[0] - x, L.J[1] - z) - 1.5 : 9, L.Q ? Math.hypot(L.Q[0] - x, L.Q[1] - z) - 1.5 : 9) - Math.hypot(x, z) * .06; if (dd > bd) { bd = dd; best = [x, z]; } } L.pz = best; L.pr = Math.max(.9, Math.min(3, bd - .25)); return L; };
MO.tpos = i => { const L = MO.L, [x, z] = L.P[i], [bx, bz] = L.B[i]; return new THREE.Vector3(x + bx * MO.PD, 1.0, z + bz * MO.PD); };
/* 格子上的字：沿著路線的方向擺，再依鏡頭每 90 度轉一次，站上去的那一格永遠是正的 */
MO.tgR = (i, yaw) => { const r = (MO.L.R || [])[i] || 0, q = Math.PI / 2; return r + Math.round((yaw + Math.PI - r) / q) * q; };
/* ---------- 夜晚：人物和座駕用自己的暖色補光（紅、綠、藍各加多少） ---------- */
MO.FL = [2.2, 1.6, .8];
T3.fillM = m => { const C = T3.fmC || (T3.fmC = new Map()); if (C.has(m)) return C.get(m); const c = m.clone(); if (m.userData.gn) { c.onBeforeCompile = s => { m.onBeforeCompile(s); T3.fillS(s); }; c.customProgramCacheKey = () => 'nitefill'; } else { c.onBeforeCompile = s => T3.fillS(s); c.customProgramCacheKey = () => 'fill'; } C.set(m, c); return c; };
{ const vs = MO.vset; MO.vset = (...a) => { const r = vs(...a), Z = MO.Z; (Z && Z.V || []).forEach(V => V && V.traverse(o => { if (o.isMesh && o.material && o.material.isMeshStandardMaterial && !o.material.userData.fm) { o.material = T3.fillM(o.material); o.material.userData.fm = 1; } })); return r; }; }
