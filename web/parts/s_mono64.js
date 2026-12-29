/* ============================================================
   環遊地王：定位鍵切換「從背後看」和「從正面看」。
   走路、飛過去的時候一律從背後看；原本是正面的，走完先轉回正面，再換下一位
   ============================================================ */
Object.assign(MO, {fr: 0, vA: null, vN: 0, vMv: 0});
/* 視角有沒有被手指移開（拖走、轉過、調過高低、看全圖） */
MO.vOff = () => MO.view === 'a' || !!MO.man || Math.abs(MO.ry || 0) > .06 || Math.abs(MO.tl || 0) > .03;
/* 鏡頭繞著角色多轉的角度：vA 是轉動中或移動中指定的角度，其他時候照「正面／背後＋手指轉的角度」 */
MO.vOf = () => (MO.fr ? Math.PI : 0) + (MO.ry || 0);
MO.vWr = a => ((a + Math.PI) % 6.2832 + 6.2832) % 6.2832 - Math.PI;
{ const cm = MO.cam; MO.cam = function (k) { if (MO.view === 'a' || MO.man || MO.sv || MO.vA == null && !MO.fr) return cm.call(this, k); const r = MO.ry, t = MO.tl; let a = MO.vA == null ? MO.vOf() : MO.vA; /* 往後退時鏡頭也要提早轉彎，看著下一格的方向 */ if (MO.vMv === 2 && MO.g && MO.L) { const p = MO.g.P[MO.fp], P = MO.L.P, n = P.length, y = i => { const u = P[(i + n) % n], v = P[(i + 1 + n) % n]; return Math.atan2(v[0] - u[0], v[1] - u[1]); }; if (p && !p.cell) a += MO.vWr(y(p.pos - 1) - y(p.pos)); } MO.ry = a; /* 越轉到正面，鏡頭越低，才看得到臉 */ MO.tl = (t || 0) - .12 * Math.abs(MO.vWr(a)) / Math.PI; try { return cm.call(this, k); } finally { MO.ry = r; MO.tl = t; } }; }
/* 用固定的時間平順地繞過去；中途又要轉別的方向，就從現在的角度接著轉 */
MO.vTurn = async (a, b, ms) => { const n = ++MO.vN, d = MO.vWr(b - a); MO.vA = a; await MO.anim(ms, q => { if (MO.vN !== n) return; MO.vA = a + d * q * q * (3 - 2 * q); if (MO.Z) MO.Z.fast = performance.now(); }); if (MO.vN === n) MO.vA = b; return MO.vN === n; };
/* 同一格有好幾個人時，你站在最靠近鏡頭的位置：正面看也一樣 */
{ const ys = MO.yawS; MO.yawS = () => { const Z = MO.Z; return ys() + (MO.fr && Z && Z.yaw != null && MO.view !== 'a' && !MO.man && MO.fp != null ? Math.PI : 0); }; }
/* 走之前先轉到背後，走完再轉回原本的角度。b：0 往前走，π 往後退 */
MO.behind = async (p, b, run) => { const Z = MO.Z; if (!Z || MO.vMv) return run(); if (!MO.tch && MO.view !== 'a' && !MO.sv && !MO.hd) { MO.man = null; MO.mY = null; MO.btns(); } const see = MO.fxOn() && !MO.sv && !(typeof IM !== 'undefined' && IM.on) && MO.view !== 'a' && !MO.man, far = () => Math.abs(MO.vWr(MO.vOf() - b)) > .25; MO.vMv = 1;
  try { const a = MO.vA == null ? MO.vOf() : MO.vA; if (see && far()) { MO.focus(p.i); await MO.vTurn(a, b, 400); } MO.vN++; MO.vA = b; if (b) MO.vMv = 2; const r = await run(); MO.vMv = 1; if (see && far() && !p.out && MO.el && MO.Z === Z && MO.view !== 'a' && !MO.man) await MO.vTurn(b, MO.vOf(), 430); return r; } finally { MO.vMv = 0; MO.vN++; MO.vA = null; } };
{ const mv = MO.move; MO.move = (p, s) => s ? MO.behind(p, s < 0 ? Math.PI : 0, () => mv(p, s)) : mv(p, s); const jp = MO.jump; MO.jump = (pi, ...r) => { const p = MO.g && MO.g.P[pi]; return p ? MO.behind(p, 0, () => jp(pi, ...r)) : jp(pi, ...r); }; const rf = MO.rideFx; MO.rideFx = (p, ...r) => MO.behind(p, 0, () => rf.call(MO, p, ...r)); }
/* 定位鍵：視角被移開就先回到背後；已經在背後就換到正面，再按一下回到背後 */
MO.IC.me3f = MO.IC.me3.replace('<circle cx="12" cy="12" r="2.4"/><path', '<path d="M9.700 10.600v.5M14.300 10.600v.5M9.500 13.500a3.100 3.100 0 0 0 5 0"/><path').replace('<g class="f" stroke="none"><circle cx="12" cy="12" r="2.4"/></g>', '<g class="f" stroke="none"><circle cx="12" cy="12" r="7"/></g>');
{ const bt = MO.btns; MO.btns = () => { bt(); const b = MO.el && $('[data-m=me3]', MO.el), f = MO.fr ? '1' : '0'; if (!b) return; if (MO.fr) b.classList.add('on'); if (b.dataset.fr !== f && MO.el.dataset.ic) { b.dataset.fr = f; b.innerHTML = MO.fr ? MO.IC.me3f : MO.IC.me3; b.setAttribute('aria-label', MO.fr ? '目前從正面看，按一下從背後看' : '目前從背後看，按一下從正面看'); } }; }
{ const ck = MO.click; MO.click = e => { const m = e.target.closest('[data-m]'); if (!m || m.dataset.m !== 'me3' || MO.sv) return ck(e); const a = MO.vA == null ? MO.vOf() : MO.vA, all = MO.view === 'a' || !!MO.man; MO.fr = MO.vOff() || MO.fr ? 0 : 1; const r = ck(e); MO.btns(); MO.relay(); /* 正在走路就先不轉，走完會自己轉過去 */ if (!MO.vMv && !all) MO.vTurn(a, MO.vOf(), 620).then(ok => { if (ok && !MO.vMv) MO.vA = null; }).catch(() => {}); return r; }; }
{ const mt = MO.mount; MO.mount = async g => { Object.assign(MO, {fr: 0, vA: null, vMv: 0}); MO.vN++; return mt(g); }; }
