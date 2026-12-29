/* ============================================================
   環遊地王 v3.19：
   1. 防護罩用掉之後可以收購那塊地，第一圈也行（s_mono10 的 useShield）
   2. 領先太多圈的人會被警察攔下來，關兩回合；出來補發薪水和道具
   3. 不再有「天生比較容易兩顆一樣」的角色，每個人走的速度差不多
   ============================================================ */
/* 用防護罩的這一步，第一圈也能收購；離開那一格就恢復原本的規則 */
{ const t1 = MOD.tk1; MOD.tk1 = p => !p.shT && t1(p); const pp = MO.prop; MO.prop = async (p, x) => { try { return await pp(p, x); } finally { delete p.shT; } }; }
/* ---------- 圈數差 ----------
   g0：比其他人平均多幾圈就會被注意；p0、p1：機率（多領先一圈多加多少）；mx：最高機率；cd：被關過後，要再走幾圈才會再被攔
   pay：出來時補發幾成薪水（關兩回合大約少走六成圈） */
MOD.SPD = {g0: 1, p0: .25, p1: .35, mx: .8, cd: .7, two: .8, pay: .6};
MOD.prog = (g, p) => p.laps + p.pos / g.T.length;
MOD.lapGap = (g, p) => { const A = g.P.filter(q => !q.out && q !== p); return A.length ? MOD.prog(g, p) - A.reduce((s, q) => s + MOD.prog(g, q), 0) / A.length : 0; };
MOD.spdP = (g, p) => { const d = MOD.lapGap(g, p), C = MOD.SPD; return d < C.g0 || g.endF || !MOD.roam(p) || p.spL != null && MOD.prog(g, p) - p.spL < C.cd ? 0 : Math.min(C.mx, C.p0 + C.p1 * (d - C.g0)); };
MOD.cmpV = p => MOD.r$(MOD.salB({laps: Math.max(1, p.laps)}) * MOD.SPD.pay);
/* 進監獄時領先太多就關兩回合；不管是被攔下來、踩到警察局、還是連續三次一樣 */
MOD.lockN = (g, p, k) => k === 'jail' && MOD.lapGap(g, p) >= MOD.SPD.two ? 2 : 1;
/* 出獄時補發 */
MO.jailCmp = async p => { const g = MO.g; delete p.cmp; const v = MOD.cmpV(p); let I = null; if (p.items.length < 3) { I = MOD.IT[MO.rnd() * MOD.IT.length | 0]; p.items.push(I.id); } MO.banner(`🎁 ${esc(MO.cn(p.i))}關了兩回合，補發 <b>$${n$(v)}</b>${I ? `<br>還有一張「${I.i} ${I.n}」` : ''}`, 2400); await MO.earn(p, v, '出獄補發薪水'); if (I) MO.log(p.i, `${MO.cn(p.i)}出獄，拿到道具${I.n}`); MO.draw(); await MO.w(700); };
/* 走完這一步才檢查，和踩到警察局一樣 */
{ const tu = MO.turn; MO.turn = async p => { const s0 = p.skip > 0 || !!p.cell; await tu(p); const g = MO.g; if (!g || g.over || s0 || p.out) return; const c = MOD.spdP(g, p); if (!(c > 0) || MO.rnd() >= c) return;
    g.spN = (g.spN || 0) + 1; MO.focus(p.i); Sfx.play('check'); thud(70); MO.banner(`🚨 ${esc(MO.cn(p.i))}超前別人 ${MOD.lapGap(g, p).toFixed(1)} 圈，被警察攔下來！`, 2300); MO.log(p.i, `${MO.cn(p.i)}超前太多，被警察攔下來`); await MO.w(1200); /* v3.29：這種時候免罪卡不能用，留在手上 */ p.noPd = 1; try { await MO.lock(p, 'jail'); } finally { delete p.noPd; } p.spL = MOD.prog(g, p); MO.draw(); }; }
