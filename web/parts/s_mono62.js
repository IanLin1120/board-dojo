/* ============================================================
   大富翁 v3.20：飛機、救護車、警車、飛碟也用跟車視角。
   鏡頭跟在後面，畫面上方永遠是前進的方向，地圖跟著轉（和火車、高鐵一樣）
   ============================================================ */
/* 開一個跟拍鏡頭：每一格呼叫 step(位置, 前進方向)。方向慢慢轉過去，位置緊跟著 */
MO.chase = o => { o = {r: 2.7, el: .5, ah: .9, up: .35, turn: 4.2, ...(o || {})}; const Z = MO.Z, wrap = x => ((x + Math.PI) % 6.2832 + 6.2832) % 6.2832 - Math.PI; let yaw = Z && isFinite(Z.yaw) && Z.yaw != null ? Z.yaw : null, last = performance.now(), my = null;
  return { step(p, hd, r) { const now = performance.now(), dt = Math.min(.08, Math.max(0, (now - last) / 1000)); last = now; if (hd != null) { if (yaw == null) yaw = hd; yaw += wrap(hd - yaw) * (1 - Math.exp(-dt * o.turn)); } if (!MO.Z || MO.sv || typeof IM !== 'undefined' && IM.on || yaw == null) return; const v = new THREE.Vector3(p.x + Math.sin(yaw) * o.ah, p.y + o.up, p.z + Math.cos(yaw) * o.ah);
      if (!my || MO.cs !== my) { MO.shot(v, r || o.r, 900, {el: o.el, yaw, q: 1.2}); my = MO.cs; if (my) my.chase = 1; } if (my) { my.v.copy(v); my.yaw = yaw; my.t = now + 700; my.q = Math.min(4.2, my.q + dt * 5); MO.Z.yaw = yaw; } },
    end(ms) { if (my && MO.cs === my) my.t = performance.now() + (ms == null ? 320 : ms); } }; };
/* ---------- 飛機 ---------- */
MO.airGo = async (p, from, to) => { const Z = MO.Z, d = Z.D[p.i], V = MO.veh3('air'), t0 = MO.tile(from), t1 = MO.tile(to), y0 = MO.gy(from), y1 = MO.gy(to), P0 = new THREE.Vector3(t0.x, 0, t0.z), P1 = new THREE.Vector3(t1.x, 0, t1.z), D = P1.clone().sub(P0), dist = D.length(), hd = dist > .05 ? Math.atan2(D.x, D.z) : MO.yawOf(p.i), H = 1.7 + dist * .05, ms = Math.max(1900, Math.min(4200, 1900 + dist * 95) * (MO.rdS || 1)), cam = MO.chase({r: 2.9, el: .46});
  const at = q => { const e = q < .5 ? 2 * q * q : 1 - 2 * (1 - q) * (1 - q), v = P0.clone().addScaledVector(D, e); v.y = y0 + .62 + (y1 - y0) * e + Math.sin(e * Math.PI) ** .8 * H; return v; }, put = (q, dt) => { const a = at(q), b = at(Math.min(1, q + .012)), c = at(Math.max(0, q - .012)), hz = Math.max(.02, Math.hypot(b.x - c.x, b.z - c.z)); V.position.copy(a); V.rotation.set(-Math.max(-.55, Math.min(.55, Math.atan2(b.y - c.y, hz))) * .8, hd, Math.sin(q * Math.PI * 2) * .1, 'YXZ'); V.userData.prop.rotation.z += .75 * MO.fs; };
  const look = () => { V.updateMatrixWorld(true); const v = V.localToWorld(V.userData.seat.clone()); d.G.position.x = v.x; d.G.position.z = v.z; d.y0 = v.y; d.dy = 0; d.G.rotation.y = hd; };
  Z.s.add(V); put(0); Sfx.play('deal'); thud(30); d.ride = 1; MO.fx(d.G.position.x, .6, d.G.position.z, MOD.ICON.air || '✨', 6, {sp: .6, up: .8, s: .3}); let lt = 0;
  try { /* 先把地圖轉到前進方向，再起飛 */ await MO.anim(700, () => { put(0); look(); cam.step(V.position, hd); });
    await MO.anim(ms, q => { put(q); look(); cam.step(V.position, hd); if (q - lt > .03) { lt = q; const a = V.position; [-1, 1].forEach(s => MO.fxA(a.x + Math.cos(hd) * s * .95 - Math.sin(hd) * .3, a.y - .1, a.z - Math.sin(hd) * s * .95 - Math.cos(hd) * .3, '☁️', 1, {sp: .04, up: 0, s: .22, life: .9})); } });
    await MO.anim(240, () => { put(1); look(); cam.step(V.position, hd); }); }
  finally { Z.s.remove(V); cam.end(); d.ride = 0; const [x1, z1] = MO.spot(p.i, to); d.G.position.x = x1; d.G.position.z = z1; d.y0 = y1; d.dy = 0; MO.fx(x1, .5, z1, '✨', 8, {sp: .8, up: 1, s: .26}); MO.focus(p.i); } };
{ const r0 = MO.rideFx; MO.rideFx = async function (p, from, to, k) { const Z = MO.Z; if (k !== 'air' || !Z || !Z.D[p.i]) return r0.apply(this, arguments); /* 任務「搭車」照算 */ MO.msAdd(p, 'ride'); return MO.airGo(p, from, to); }; }
/* 道具「機票」也坐真的飛機過去 */
{ const jp = MO.jump; MO.jump = async (pi, to, s, from, ...r) => { const Z = MO.Z, p = MO.g && MO.g.P[pi]; if (s === '✈️' && from != null && from !== to && p && !p.cell && Z && Z.D[pi] && MO.fxOn()) { const sl = MO.slotsAt(to, pi); for (const i in sl) if (+i !== pi) MO.glideTo(+i, MO.L.P[to], sl[i], 380); await MO.airGo(p, from, to); MO.relay(); return; } return jp(pi, to, s, from, ...r); }; }

/* ---------- 飛碟：抓到人之後不是飛走再出現，而是一路載到研究中心（出來時也一路載回去） ---------- */
MO.ufoTick = U => { U.userData.l.forEach((l, j) => { l.material.emissiveIntensity = .35 + .65 * Math.max(0, Math.sin(performance.now() / 143 - j * .9)); }); };
/* 還停在半空中的那一台（載著第 i 位）收掉 */
MO.ufoDrop = i => { const h = MO.ufoH; if (!h || i != null && h.i !== i) return; MO.ufoH = null; h.Z.s.remove(h.U); const d = h.Z.D[h.i]; if (d) { d.ride = 0; d.kz = 1; d.dy = 0; } };
MO.ufoIn = async (U, p, y0, tick) => { const a = Math.random() * 6.283; U.position.y = -90; MO.Z.s.add(U); await MO.anim(1000, q => { const e = 1 - (1 - q) ** 3; U.position.set(p[0] + (1 - e) * 6 * Math.cos(a), y0 + 3.05 + (1 - e) * 2.8, p[1] + (1 - e) * 6 * Math.sin(a)); U.rotation.set(0, U.rotation.y + .012 * MO.fs, (1 - e) * -.35); tick(); }); };
MO.ufoSp = (p, y0, up, n) => { const R = MO.R1; MO.em(n, () => { const a = R(0, 6.283), r = Math.sqrt(Math.random()) * .48; return {p: [p[0] + Math.cos(a) * r, y0 + (up ? .05 : 2), p[1] + Math.sin(a) * r], v: [0, (up ? 1 : -1) * R(.9, 1.7), 0], d: R(0, 1.2), l: R(.8, 1.3), s0: .02, s1: .012, c0: '#d6f5e4', a: .7}; }, {dot: 1.2}); };
/* 吸上去，坐好，停在半空中等著出發 */
MO.ufoGrab = async (i, p, y0) => { const Z = MO.Z, d = Z.D[i], U = MO.ufo2(), A = U.userData.b.material.uniforms.uA, K = MO.fitK(d, .36, .33), tick = () => MO.ufoTick(U); let ok = 0;
  try { await MO.ufoIn(U, p, y0, tick); Sfx.play('kong'); MO.ufoSp(p, y0, true, 40); await MO.anim(420, q => { A.value = q * .62; tick(); }); d.ride = 1; d.G.visible = true; MO.fx(p[0], y0 + .2, p[1], '✨', 6, {sp: .5, up: .5, s: .24});
    await MO.anim(1200, q => { MO.ufoLift(U, d, p, y0, q, K); d.G.rotation.y += .13 * MO.fs * (1 - q); U.position.y = y0 + 3.05 + Math.sin(performance.now() / 500) * .03; tick(); }); d.G.visible = false; await MO.anim(240, q => { A.value = .62 * (1 - q); tick(); }); d.G.visible = true; const r0 = U.rotation.y; d.G.rotation.y = r0; await MO.anim(420, q => { MO.ufoSit(U, d, K * MO.ss(0, .5, q)); tick(); }); MO.ufoH = {U, i, Z, K}; ok = 1; }
  finally { if (!ok) { Z.s.remove(U); d.ride = 0; d.kz = 1; d.dy = 0; d.y0 = y0; d.G.position.x = p[0]; d.G.position.z = p[1]; } } };
/* 載著人飛到 at 的正上方：鏡頭跟在後面，機身往前進方向傾 */
MO.ufoFly = async (h, at, y0, cam) => { const Z = MO.Z, d = Z.D[h.i], U = h.U, a = U.position.clone(), b = new THREE.Vector3(at[0], y0 + 3.05, at[1]), D = b.clone().sub(a).setY(0), dist = D.length(), hd = dist > .3 ? Math.atan2(D.x, D.z) : U.rotation.y, H = .5 + dist * .035, wr = x => ((x + Math.PI) % 6.2832 + 6.2832) % 6.2832 - Math.PI, r0 = U.rotation.y, dr = wr(hd - r0), sit = () => { MO.ufoSit(U, d, h.K); d.G.rotation.y = U.rotation.y; };
  await MO.anim(650, q => { const e = MO.ss(0, 1, q); U.rotation.set(0, r0 + dr * e, 0, 'YXZ'); MO.ufoTick(U); sit(); cam.step(U.position, hd); }); if (dist < .3) return hd; let lt = 0; const ms = Math.max(1700, Math.min(4200, 1500 + dist * 110)) * (MO.rdS || 1);
  await MO.anim(ms, q => { const e = q < .5 ? 2 * q * q : 1 - 2 * (1 - q) * (1 - q), sp = 1 - Math.abs(q * 2 - 1); U.position.copy(a).lerp(b, e); U.position.y += Math.sin(e * Math.PI) * H; U.rotation.set((q < .5 ? 1 : -1) * .26 * Math.sin(sp * Math.PI / 2 * 2) * .7 + .12 * sp, hd, Math.sin(q * 9) * .06, 'YXZ'); MO.ufoTick(U); sit(); cam.step(U.position, hd); if (q - lt > .045) { lt = q; const c = U.position; MO.fxA(c.x - Math.sin(hd) * .7, c.y - .1, c.z - Math.cos(hd) * .7, '✨', 1, {sp: .1, up: -.1, s: .22, life: .8}); } });
  U.rotation.set(0, hd, 0, 'YXZ'); return hd; };
MO.dvUfo = async T => { const Z = MO.Z, d = Z && Z.D[T.i]; if (!d) return; MO.ufoDrop(); MO.focus(T.i, true); await MO.ufoGrab(T.i, [d.G.position.x, d.G.position.z], d.y0); };
MO.beamMan = async (T, at, down) => { const Z = MO.Z, d = Z && Z.D[T.i]; if (!d) return; const y0 = 1.0; if (MO.ufoH && (MO.ufoH.i !== T.i || MO.ufoH.Z !== Z || !down)) MO.ufoDrop(); if (!down) { d.G.position.x = at[0]; d.G.position.z = at[1]; MO.focus(T.i); return MO.ufoGrab(T.i, at, y0); }
  const cam = MO.chase({r: 3.1, el: .42, up: -.55, ah: .7}); let h = MO.ufoH, U = h && h.U, K = h && h.K, hd = null;
  try { if (h) hd = await MO.ufoFly(h, at, y0, cam); else { U = MO.ufo2(); K = MO.fitK(d, .36, .33); d.G.position.x = at[0]; d.G.position.z = at[1]; d.ride = 1; MO.focus(T.i); await MO.ufoIn(U, at, y0, () => { MO.ufoTick(U); MO.ufoSit(U, d, K); d.G.rotation.y = U.rotation.y; }); }
    const A = U.userData.b.material.uniforms.uA, C = {x: at[0], y: y0 + 1.75, z: at[1]}, tick = () => { MO.ufoTick(U); if (hd != null) cam.step(C, hd, 3.3); }; MO.ufoSp(at, y0, false, 30); await MO.anim(260, q => { A.value = q * .6; MO.ufoSit(U, d, K * (1 - q)); tick(); });
    await MO.anim(1000, q => { MO.ufoLift(U, d, at, y0, 1 - q, K); d.G.rotation.y += .12 * MO.fs * (1 - q); tick(); }); await MO.anim(220, q => { A.value = .6 * (1 - q); tick(); }); d.ride = 0; const p0 = U.position.clone(), fx = hd == null ? .85 : Math.sin(hd), fz = hd == null ? -.5 : Math.cos(hd);
    await MO.anim(620, q => { const e = q * q; U.position.set(p0.x + fx * e * 9, p0.y + e * 7, p0.z + fz * e * 9); U.rotation.x = -e * .4; tick(); }); }
  finally { MO.ufoH = null; Z.s.remove(U); cam.end(); d.ride = 0; d.kz = 1; d.dy = 0; d.y0 = y0; d.G.position.x = at[0]; d.G.position.z = at[1]; } };
/* 動畫關掉、中途離開或換一局：半空中的飛碟一定要收掉 */
{ const li = MO.labIn; MO.labIn = async T => { try { return await li(T); } finally { MO.ufoDrop(T.i); } }; const lo = MO.labOut; MO.labOut = async p => { try { return await lo(p); } finally { MO.ufoDrop(p.i); } }; const cl = MO.close; MO.close = function () { MO.ufoDrop(); return cl.apply(this, arguments); }; }
