/* ============================================================
   大富翁 v3.21（平衡）：加蓋級數放寬、連續落後的救濟、遙遙領先要讓地、世界末日更早更常來、天神惡魔看貧富出手
   數字用 test/sim62.py 模擬幾百局調出來的。關掉「翻身規則」時，救濟、讓地、末日前送房都不會發生
   ============================================================ */
MOD.RV = 48;
/* ---------- 能蓋幾級 ---------- 第 1 圈只能買地；第 2、3 圈最多 1 級；第 4 圈起 2 級；第 7、9 圈起 3、4 級。買地時和踩到自己的地都一樣 */
MOD.CAP = [[2, 1], [4, 2], [7, 3], [9, 4]];
MOD.upCap = MOD.ownCap = p => { const L = (p.laps || 0) + 1; let c = 0; MOD.CAP.forEach(([a, n]) => { if (L >= a) c = n; }); return c; };
MOD.capTx = p => { const g = MO.g, L = (p.laps || 0) + 1, e = MOD.CAP.find(x => x[0] > L); return !e || MOD.upCap(p) >= Math.min(4, MOD.ups(g)) || e[0] > g.o.lap ? '' : `第 ${e[0]} 圈起，一次最多蓋 ${e[1]} 級`; };
/* ---------- 道具「強制收購」：六五折（以前是原價） ---------- */
MOD.forceC = x => Math.round(MOD.value(x) * .65 / 50) * 50;

/* ---------- 遙遙落後：資產不到第一名的一半 ---------- */
MOD.BQ = {on: 1, n: 5, far: .5, give: 1 / 3, pay: .5, cash: .5, back: .25, dmFar: .5};
MOD.gapQ = g => { const L = MOD.rich(g).filter(q => !q.out), T = L[0], P = L[L.length - 1]; if (L.length < 2 || !g.o.catch || !MOD.BQ.on) return null; const a = MOD.worth(g, T), b = Math.max(0, MOD.worth(g, P)); return b < a * MOD.BQ.far ? {L, T, P, a, b} : null; };
/* 每次有人走完就記一次：從某人開始遙遙落後（或領先）那一刻起，每個人各擲了幾次。被關、住院、被抓走的那幾次不算；中間只要追上來就重新算 */
MOD.balTick = (g, key, on, p, moved, L) => { const B = g.bal = g.bal || {}; if (!on) { delete B[key]; return false; } const c = B[key] = B[key] || {}; if (moved) c[p.i] = (c[p.i] || 0) + 1; return L.every(x => (c[x.i] || 0) >= MOD.BQ.n); };
{ const tu = MO.turn; MO.turn = async p => { const g = MO.g, free = MOD.roam(p); await tu(p); if (!g || g !== MO.g || g.over) return; await MO.balance(p, free); }; }
MO.balance = async (p, moved) => { const g = MO.g, q = MOD.gapQ(g), L = g.P.filter(x => !x.out), T = q && q.T; let who = null; g.P.forEach(x => { const far = !!q && !x.out && x !== T && Math.max(0, MOD.worth(g, x)) < q.a * MOD.BQ.far; if (MOD.balTick(g, 'P' + x.i, far, p, moved, L) && (!who || MOD.worth(g, x) < MOD.worth(g, who))) who = x; }); let lead = false; g.P.forEach(x => { if (MOD.balTick(g, 'T' + x.i, x === T, p, moved, L)) lead = true; }); if (!q || g.endF) return;
  if (who) { g.P.forEach(x => { delete g.bal['P' + x.i]; }); await MO.relief({...q, P: who}); } if (lead) { delete g.bal['T' + T.i]; const r = MOD.gapQ(g); if (r && r.T === T) await MO.yield(r); } };
/* 救濟：拿到第一名總資產的三分之一。一半由第一名付（最多付掉他一半的現金），不夠的由銀行補 */
MO.relief = async ({T, P, a}) => { const g = MO.g, Q = MOD.BQ, r = v => Math.round(v / 100) * 100, v = r(a * Q.give), h = Math.max(0, Math.min(r(v * Q.pay), Math.floor(T.cash * Q.cash / 10) * 10)); if (v <= 0) return; g.bal.a = (g.bal.a || 0) + 1; T.cash -= h; P.cash += v; MO.flash('#ffe9a8'); Sfx.play('combo'); thud(60); if (MO.Z) MO.focus(P.i); MO.banner(`🤝 濟貧！${esc(MO.cn(P.i))}連續 ${Q.n} 回合遙遙落後<br>拿到第一名資產的三分之一 <b>$${n$(v)}</b>${h ? `<br><small>${esc(MO.cn(T.i))}出 $${n$(h)}，其他由銀行出</small>` : ''}`, 3400); MO.float(P.i, `+$${n$(v)}`, 'up'); if (h) { MO.float(T.i, `-$${n$(h)}`, 'dn'); if (MO.Z) MO.coins(T.i, P.i, h); } FX.burst('coin', 90); MO.log(P.i, `🤝 濟貧：${MO.cn(P.i)}得到 $${n$(v)}（${MO.cn(T.i)}付 $${n$(h)}）`); MO.say(P.i, 'laugh'); MO.say(T.i, 'sad'); MO.draw(); await MO.w(2200); };
/* 讓地：連續領先太多的人，把最貴的一塊地送給最後一名，自己拿一點補償 */
MO.yield = async ({T, P}) => { const g = MO.g, x = g.T.filter(y => y.t === 'prop' && y.own === T.i).sort((y, z) => MOD.value(z) - MOD.value(y))[0]; if (!x || g.T.filter(y => y.own === T.i).length < 2) return; g.bal.b = (g.bal.b || 0) + 1; const v = Math.round(MOD.value(x) * MOD.BQ.back / 100) * 100; x.own = P.i; T.cash += v; MO.flash('#d9f0c8'); Sfx.play('chi'); thud(50); if (MO.Z) { const c = MO.tpos(x.i); MO.pk3 = {t: performance.now() + 3000, v: c}; } MO.banner(`🎁 讓地！${esc(MO.cn(T.i))}連續 ${MOD.BQ.n} 回合遙遙領先<br>把最貴的<b>${esc(x.n)}</b>（${MOD.LVN[x.lv]}）送給${esc(MO.cn(P.i))}<br><small>自己拿到補償 $${n$(v)}</small>`, 3600); MO.float(T.i, `+$${n$(v)}`, 'up'); MO.log(T.i, `🎁 讓地：${MO.cn(T.i)}把${x.n}送給${MO.cn(P.i)}，拿到補償 $${n$(v)}`); await MO.build(x, 'take'); MO.say(P.i, 'joy'); MO.say(T.i, 'sad'); MO.draw(); await MO.w(2200); };

/* ---------- 世界末日：第 4 圈起，每 3 圈一次，第一次最慢第 6 圈 ---------- 10 圈以內的短局從第 3 圈起 */
MOD.dm0 = g => g.o.lap > 10 ? 4 : 3; MOD.DMS = 3;
MOD.dmPlan = g => { if (g.dm && g.dm.L) return; const last = g.o.lap - 2, L = [], cur = MOD.top(g) + 1, S = MOD.DMS; let prev = -9; for (let a = MOD.dm0(g); a <= last; a += S) { const lo = Math.max(a, prev + 2), hi = Math.min(a + S - 1, last); if (lo > hi) continue; const v = lo + (MO.rnd() * (hi - lo + 1) | 0); L.push(v); prev = v; } g.dm = {n: g.dm && g.dm.n || 0, L: L.filter(v => v >= cur)}; };
/* 到了那一圈就來，不再擲一次骰子決定要不要延後 */
MOD.dmGo = (g, top) => { const D = g.dm, now = top + 1; if (!D || !D.L.length) return MO.dmF ? (MO.dmF = 0, true) : false; if (now < D.L[0]) return false; if (now === D.L[0] && now < g.o.lap - 2 && MO.rnd() > .5) return false; while (D.L.length && D.L[0] <= now) D.L.shift(); return true; };
/* 現金損失：遙遙領先 8 成、資產在平均以上 7 成、其他人 5 成、遙遙落後 2 成 */
MOD.DM = [.7, .5]; MOD.DMX = [.8, .2];
MO.doom = MO.insWrap(async () => { const g = MO.g, A = g.P.filter(p => !p.out); if (A.length < 2) return; g.dm = g.dm || {}; g.dm.n = (g.dm.n || 0) + 1; MO.evOn = 1; const k0 = ['wave', 'lava', 'comet', 'twist'][MO.rnd() * 4 | 0], k = MO.doomK || k0, [ic, nm, why] = MO.DOOM[k], q = MOD.gapQ(g), D = MOD.DMX;
  MO.banner(`${ic} 世界末日！${nm} ${ic}`, 3200); MO.log(-1, `${ic} 世界末日：${nm}，${why}`); MO.draw(); await MO.w(500);
  /* 遙遙落後的人先拿第一名一棟房子（地標除外），而且末日後至少留得住兩棟 */ let gift = null; if (q) { gift = g.T.filter(x => x.t === 'prop' && x.own === q.T.i && x.lv > 0 && x.lv < 5 && !(x.angel > 0)).sort((x, y) => MOD.value(y) - MOD.value(x))[0] || null; if (gift) { g.bal = g.bal || {}; g.bal.d = (g.bal.d || 0) + 1; gift.own = q.P.i; MO.banner(`🏠 末日來臨前，${esc(MO.cn(q.P.i))}先拿到${esc(MO.cn(q.T.i))}的<b>${esc(gift.n)}</b>（${MOD.LVN[gift.lv]}）`, 3000); MO.log(q.P.i, `🏠 末日前：${MO.cn(q.P.i)}拿到${MO.cn(q.T.i)}的${gift.n}`); if (MO.Z) MO.pk3 = {t: performance.now() + 2200, v: MO.tpos(gift.i)}; await MO.build(gift, 'take'); MO.draw(); await MO.w(1900); } }
  /* 先把結果算好（用同一組亂數，線上和回放都一樣），再播動畫 */ const W = A.map(p => MOD.worth(g, p)), avg = W.reduce((a, b) => a + b, 0) / W.length, keep = new Set(), cut = A.map((p, j) => q && p === q.P ? D[1] : q && p === q.T ? D[0] : W[j] >= avg ? MOD.DM[0] : MOD.DM[1]);
  A.forEach(p => { const own = g.T.filter(x => x.t === 'prop' && x.own === p.i && x.lv > 0), r = MO.rnd(), n = Math.min(own.length, q && p === q.P ? 2 : q && p === q.T ? 1 : r < .5 ? 2 : 1); if (q && p === q.P) { /* 留最值錢的 */ own.sort((x, y) => (y === gift) - (x === gift) || MOD.value(y) - MOD.value(x)).slice(0, n).forEach(x => keep.add(x.i)); return; } for (let j = 0; j < n; j++) { const C = own.filter(x => !keep.has(x.i)); keep.add(C[MO.rnd() * C.length | 0].i); } });
  const chg = A.map((p, j) => -Math.round(Math.max(0, p.cash) * cut[j] / 10) * 10); await MO.doomFx(k);
  const down = g.T.filter(x => x.t === 'prop' && x.own >= 0 && x.lv > 0 && !keep.has(x.i)); down.forEach(x => { x.lv = 0; x.gold = x.fest = 0; }); await Promise.all(down.map((x, j) => new Promise(r => setTimeout(r, j * 60)).then(() => MO.build(x, 'down')))); thud(40);
  A.forEach((p, j) => { p.cash += chg[j]; MO.log(p.i, `${MO.cn(p.i)}的現金少了 $${n$(-chg[j])}（${Math.round(cut[j] * 100)}%）`); MO.float(p.i, `-$${n$(-chg[j])}`, 'dn'); });
  MO.draw(); MO.banner(`🏚️ 大部分房子都毀了（每人留下 1～2 棟）<br>💸 越有錢，現金損失越多：${q ? `${esc(MO.cn(q.T.i))}少 ${D[0] * 100}%、${esc(MO.cn(q.P.i))}只少 ${D[1] * 100}%` : `有錢的人 ${MOD.DM[0] * 100}%，其他人 ${MOD.DM[1] * 100}%`}`, 3600); Sfx.play(chg[0] < 0 ? 'lose' : 'coin'); await MO.w(3000);
  MO.evOn = 0; MO.view = 'f'; if (MO.focus) MO.focus(g.turn); MO.draw(); });

/* ---------- 天神降臨：越窮拿越多。遙遙落後的人拿大獎＋兩張道具；遙遙領先的人只有一點點 ---------- */
MO.god = async () => { const g = MO.g, A = g.P.filter(p => !p.out); if (!A.length) return; const q = MOD.gapQ(g); MO.vib('god'); MO.flash('#ffe68a'); Sfx.play('combo'); const D = await MO.descend(true); MO.banner(`${D.ic} ${D.nm}降臨！祝福所有人`, 2800); thud(40); await MO.w(900);
  const Z = MO.Z; if (Z) A.forEach(p => { const d = Z.D[p.i]; if (!d) return; const v = d.G.position; for (let j = 0; j < 4; j++) setTimeout(() => MO.fxA(v.x, v.y + 3, v.z, j % 2 ? '🪙' : '✨', 3, {sp: .6, up: -1.2, s: .4, life: 1.2}), j * 180); });
  const R = A.slice().sort((a, b) => MOD.worth(g, a) - MOD.worth(g, b)); for (let k = 0; k < R.length; k++) { const p = R[k], poor = q && p === q.P, rich = q && p === q.T, mm = .6 + (R.length - 1 - k) / Math.max(1, R.length - 1) * 2.4, v = rich ? Math.round(MOD.WIN[0] * .4 / 100) * 100 : poor ? Math.max(MOD.win(g, 1200 * mm), Math.min(80000, Math.round((q.a - q.b) * .15 / 100) * 100)) : MOD.win(g, 1200 * mm); await MO.earn(p, v, k === 0 ? `受到${D.nm}特別眷顧` : `受到${D.nm}祝福`); const r = MO.rnd(); for (let j = poor ? 2 : rich ? 0 : k < 2 || r < .3 ? 1 : 0; j > 0 && p.items.length < 3; j--) { const I = MOD.IT[MO.rnd() * MOD.IT.length | 0]; p.items.push(I.id); MO.banner(`🎁 ${D.nm}送給${esc(MO.cn(p.i))}「${I.i} ${I.n}」`, 1600); MO.log(p.i, `${MO.cn(p.i)}得到${D.nm}的道具${I.n}`); MO.draw(); await MO.w(500); } }
  MO.banner(`${D.ic} ${D.nm}離開了`, 1400); await D.go(); };
/* ---------- 惡魔降臨：不碰遙遙落後的人；遙遙領先的人，地標或三棟以上的房子直接變空地 ---------- */
MO.jinx = MO.insWrap(async () => { const g = MO.g, A = g.P.filter(p => !p.out); if (!A.length) return; const q = MOD.gapQ(g); MO.vib('jinx'); MO.flash('#3a1450'); Sfx.play('lose'); MO.shake(700, .25); const D = await MO.descend(false); MO.banner(`${D.ic} ${D.nm}降臨！大家要倒楣了…`, 2600); await MO.w(900); const Z = MO.Z, R = A.slice().sort((a, b) => MOD.worth(g, b) - MOD.worth(g, a));
  for (let k = 0; k < R.length; k++) { const p = R[k], top = q && p === q.T, rich = 1 - k / Math.max(1, R.length - 1), r0 = MO.rnd(), r = MO.rnd(); if (q && p === q.P) { MO.banner(`🍀 ${D.nm}放過了${esc(MO.cn(p.i))}`, 1500); MO.log(p.i, `${D.nm}放過了${MO.cn(p.i)}`); await MO.w(700); continue; } if (!top && r0 > .35 + .55 * rich) continue; if (await MO.charm(p, D.nm)) continue; const d = Z && Z.D[p.i]; if (d) MO.fxA(d.G.position.x, d.G.position.y + .8, d.G.position.z, '💀', 4, {sp: .5, up: .8, s: .35}); thud(40);
    const x = top ? g.T.filter(y => y.t === 'prop' && y.own === p.i && y.lv >= 3 && !(y.angel > 0)).sort((y, z) => MOD.value(z) - MOD.value(y))[0] : null; if (x && r < .7) { const lv0 = x.lv; x.lv = 0; x.gold = x.fest = 0; if (Z) MO.pk3 = {t: performance.now() + 2600, v: MO.tpos(x.i)}; MO.banner(`${D.ic} ${D.nm}讓${esc(MO.cn(p.i))}的<b>${esc(x.n)}</b>倒閉了<br>${MOD.LVN[lv0]} → <b>空地</b>`, 3000); MO.log(p.i, `${D.nm}：${MO.cn(p.i)}的${x.n}從${MOD.LVN[lv0]}變成空地`); MO.say(p.i, 'cry'); await MO.build(x, 'down'); await MO.w(900); continue; }
    if (r < .4) { const v = Math.max(300, Math.round(p.cash * (.08 + .1 * rich) / 10) * 10); MO.banner(`${D.ic} ${esc(MO.cn(p.i))}被${D.nm}纏上，掉了 $${n$(v)}`, 1800); await MO.pay(p, v, null, `被${D.nm}纏上`); }
    else if (r < .6) { MO.banner(`${D.ic} ${esc(MO.cn(p.i))}被${D.nm}推進監獄！`, 1800); await MO.w(600); await MO.lock(p, 'jail'); }
    else if (r < .78) { MO.banner(`${D.ic} ${esc(MO.cn(p.i))}被${D.nm}絆倒撞到車，送醫院`, 1800); await MO.w(600); await MO.lock(p, 'hosp'); }
    else { p.fx.cursed = 1; MO.banner(`${D.ic} ${esc(MO.cn(p.i))}被${D.nm}詛咒：下次一定會踩到別人的地`, 2000); MO.log(p.i, `${MO.cn(p.i)}被${D.nm}詛咒`); await MO.w(900); } }
  MO.banner(`${D.ic} ${D.nm}離開了`, 1400); await D.go(); MO.draw(); });
