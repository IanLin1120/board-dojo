/* ============================================================
   環遊地王 v3.24（一）：命運的節奏
   1. 世界末日：第 3～4 圈第一次，之後每隔 2～4 圈一次。每次一定有房子倒。有人一直又窮又衰，怨氣越積越重，末日就越容易提早來
      傷害照第幾次慢慢變大：第一波只掉一點房子和現金，第四波起才是毀滅級；越有錢被打中的機率越高，遙遙落後的人幾乎沒事
   2. 個人天災也是越後面越重；有錢人被選中的機率高很多
   3. 好事壞事交錯：世界末日之後一定先等到天神；不會連續兩次壞事；神、魔、末日之間至少隔三輪
   ============================================================ */
MOD.RV = 52;
MOD.FO = {gap: 3, pend: 2, ev: .05, evB: .2, sm: .15, dz: 1.5, woe: .3};
MOD.foG = g => g.fo = g.fo || {tn: 0, l: '', t: -99, b: -99};   /* tn 全部人一共走了幾次；l 上一件大事 good／bad／doom；t 上一件大事的時間；b 上一次壞事（含個人天災）的時間 */
MOD.foN = g => Math.max(1, g.P.filter(p => !p.out).length);
MOD.foSet = (g, l) => { const F = MOD.foG(g); F.l = l; F.t = F.tn; if (l !== 'good') F.b = F.tn; (F.h = F.h || []).push([l, F.tn, MOD.top(g) + 1]); };
/* 下一次末日最早、最晚在第幾圈 */
MOD.dmWin = g => { const D = g.dm || {}, s = g.o.lap <= 10 ? 1 : 0; return D.at ? [D.at + 2, D.at + 4] : [3, 4 - s]; };
MOD.dmLast = g => g.o.lap - 2;
MOD.dmNear = g => { const now = MOD.top(g) + 1; return now <= MOD.dmLast(g) && now >= MOD.dmWin(g)[1]; };
/* 現在可不可以有神魔：good 小祝福、bad 惡魔或天罰、full 天神親自降臨 */
MOD.gdOk = (g, k) => { const F = MOD.foG(g), N = MOD.foN(g), dt = F.tn - F.t; k = k || (MOD.gdBad ? 'bad' : 'good'); if (F.l === 'doom') return k === 'full' && dt >= MOD.FO.pend * N; if (MOD.top(g) < MOD.GD0 || dt < MOD.FO.gap * N || k !== 'full' && g.dm && g.dm.due) return false; return k !== 'bad' || F.l !== 'bad' && !MOD.dmNear(g); };
/* 給一個人的小祝福：一成半由天神親自送，其他的是「貴人相助」，神才不會整天都在 */ MOD.gdTry = (g, k) => { k = k || (MOD.gdBad ? 'bad' : 'good'); if (!MOD.gdOk(g, k) || k === 'good' && MO.rnd() >= MOD.FO.sm) return false; MOD.foSet(g, k === 'bad' ? 'bad' : 'good'); return true; };
{ const wr = MO.wrath; MO.wrath = async function () { MOD.gdBad = 1; try { return await wr.apply(this, arguments); } finally { MOD.gdBad = 0; } }; }
{ const ds = MO.disaster; MO.disaster = async (k, T) => { const g = MO.g; if (k === 'god' || k === 'jinx') { const bad = k === 'jinx' && MOD.gdOk(g, 'bad'); if (!bad && !MOD.gdOk(g, 'full')) return; MOD.foSet(g, bad ? 'bad' : 'good'); return bad ? MO.jinx() : MO.god(); } if (T) T.woeH = (T.woeH || 0) + 1; return ds(k, T); }; }

/* ---------- 個人天災：前 3 次比較輕，第 8 次起加重。道具「呼叫天災」照原本的力道 ---------- */
MOD.DZL = [{q: [1, 1], w: 1, m: 1, c: .45, t: '威力較小'}, {q: [2, 1], w: 1, m: 2, c: .8, t: ''}, {q: [3, 1], w: 2, m: 3, c: 1.15, t: '威力加強'}];
MO.dzLv = () => { const g = MO.g, n = MO.dzOn && g && g.dz ? g.dz.c || 1 : 5; return MOD.DZL[n <= 3 ? 0 : n <= 7 ? 1 : 2]; };
MOD.dzOk = g => { const F = MOD.foG(g), N = MOD.foN(g); return F.l !== 'doom' && F.tn - F.b >= MOD.FO.dz * N && F.tn - F.t >= N; };
{ const ck = MO.dzCheck; MO.dzCheck = async function () { const g = MO.g; if (!g || g.over || !g.dz) return; if (!MOD.dzOk(g)) { g.dz.n++; return; } MO.dzOn = 1; try { return await ck.apply(this, arguments); } finally { MO.dzOn = 0; } }; }
/* 挑人：資產越多越容易被選中；遙遙落後的人幾乎不會 */
MO.dzWho = (g, k) => { let A = g.P.filter(p => !p.out); if (/^(ufo|crash)$/.test(k || '')) A = A.filter(p => MOD.roam(p)); if (!A.length) return null; const fresh = A.filter(p => !g.dz.hit.includes(p.i)), L = fresh.length ? fresh : A, avg = L.reduce((s, p) => s + Math.max(0, MOD.worth(g, p)), 0) / L.length || 1, q = MOD.gapQ(g), W = L.map(p => (.3 + Math.pow(Math.max(0, MOD.worth(g, p)) / avg, 1.7)) * (q && p === q.P ? .2 : 1)); let r = MO.rnd() * W.reduce((a, b) => a + b, 0); for (let i = 0; i < L.length; i++) { r -= W[i]; if (r <= 0) return L[i]; } return L[L.length - 1]; };

/* ---------- 怨氣：看連續幾回合又窮又衰 ----------
   資產低於平均，而且這一回合又遇到壞事（被關、住院、付大筆過路費、天災），或已經窮到只剩平均的四成五，就算「很衰」。
   連續 1、2、3、4 回合 → 30%、45%、60%、80%。60% 起每回合都可能爆發，80% 馬上爆發，引來世界末日。沒那麼衰就退一級，翻身（資產回到平均以上）歸零 */
MOD.WOE = {st: [0, .3, .45, .6, .8, 1], low: .8, bad: .45, may: .6, go: .8, p: .35, lap: 2};
MOD.woeTick = (g, p) => { const A = g.P.filter(q => !q.out), W = MOD.WOE; if (p.out || A.length < 2) { p.wk = p.woe = 0; return; } const avg = A.reduce((s, q) => s + Math.max(0, MOD.worth(g, q)), 0) / A.length || 1, r = Math.max(0, MOD.worth(g, p)) / avg, ev = (p.woeH || 0) > 0 || p.skip > 0 || !!p.cell; p.woeH = 0; const bad = r < W.bad || r < W.low && ev; p.wk = bad ? Math.min(W.st.length - 1, (p.wk || 0) + 1) : r >= 1 ? 0 : Math.max(0, (p.wk || 0) - 1); p.woe = W.st[p.wk]; };
/* 怨氣爆發：剛走完的這個人。開局頭兩圈和最後兩圈不會 */
MOD.woeGo = (g, p) => { const W = MOD.WOE, v = p.woe || 0; if (p.out || v < W.may || g.endF || MOD.top(g) < W.lap || MOD.top(g) + 1 > MOD.dmLast(g)) return false; return v >= W.go || MO.rnd() < W.p; };
MOD.curse = g => { const p = g.P.filter(q => !q.out).sort((a, b) => (b.woe || 0) - (a.woe || 0))[0]; return {p, v: p && p.woe || 0}; };
{ const py = MO.pay; MO.pay = async (p, a, to, why) => { const c0 = p.cash, v = await py(p, a, to, why); if (to && to !== 'pot' && v > 0 && v > Math.max(1, c0) * .2) p.woeH = (p.woeH || 0) + 1; return v; }; }

/* ---------- 世界末日什麼時候來 ---------- */
MOD.dmPlan = g => { const D = g.dm = g.dm || {n: 0}; if (D.v) return; D.v = 2; D.at = D.n ? MOD.top(g) + 1 : 0; D.ck = 0; D.due = 0; delete D.L; };
/* 這一圈會不會來：沒有人特別慘的時候偏晚，怨氣越重越早；到了最後一圈一定來 */
MOD.dmP = (g, now) => { const [lo, hi] = MOD.dmWin(g), c = MOD.curse(g).v; return now < lo ? 0 : now >= hi ? 1 : g.dm.at ? Math.min(.92, .12 + .16 * (now - lo) + .62 * c) : Math.min(.9, .28 + .6 * c); };
MOD.dmGo = (g, top) => { if (MO.dmF) { MO.dmF = 0; return true; } const D = g.dm, now = top + 1, F = MOD.foG(g), N = MOD.foN(g); if (now > MOD.dmLast(g) || g.endF) { D.due = 0; return false; } if (!D.due) { if (D.ck === now || now < MOD.dmWin(g)[0]) return false; D.ck = now; if (MO.rnd() >= MOD.dmP(g, now)) return false; const c = MOD.curse(g); D.due = 1; D.who = c.v >= MOD.FO.woe ? c.p.i : -1; }
  /* 最晚的那一圈：再等一輪就一定來，不管剛剛發生過什麼 */ if (now >= MOD.dmWin(g)[1]) { if (D.et == null || D.el !== D.at) { D.et = F.tn; D.el = D.at; } if (now > MOD.dmWin(g)[1] || F.tn - D.et >= Math.ceil(N / 2)) return true; }
  /* 剛發生過壞事、天神才剛來過：再等一下 */ const end = now >= MOD.dmWin(g)[1]; if (F.l === 'bad' || F.l === 'doom' || F.tn - F.t < (end ? 1 : 2) * N || F.tn - F.b < (end ? .5 : 1) * N) return false; return MO.rnd() < (end ? .5 : .3); };

/* ---------- 走完一次之後：記時間、算怨氣、看天神和惡魔要不要來 ---------- */
{ const tu = MO.turn; MO.turn = async p => { const g0 = MO.g; if (g0) MOD.foG(g0).tn++; await tu(p); const g = MO.g; if (!g || g !== g0 || g.over) return; MOD.woeTick(g, p); if (MOD.woeGo(g, p)) { MOD.dmPlan(g); g.dm.who = p.i; g.dm.due = 0; await MO.doom(); return; } await MO.foTurn(); }; }
MO.foTurn = async () => { const g = MO.g, F = MOD.foG(g), N = MOD.foN(g), dt = F.tn - F.t, r = MO.rnd(), z = MO.rnd(); if (g.endF || N < 2 || F.b === F.tn || F.t === F.tn) return;
  if (F.l === 'doom') { if (dt >= MOD.FO.pend * N && (r < .4 || dt >= (MOD.FO.pend + 1.5) * N)) await MO.disaster('god'); return; }
  if (F.l === 'bad') { if (dt >= MOD.FO.gap * N && (r < .2 || dt >= MOD.FO.gap * 1.8 * N)) await MO.disaster('god'); return; }
  /* 末日快到了，或已經決定要來：先不要出現別的 */ if (g.dm && g.dm.due || !MOD.gdOk(g, 'full')) return; const bad = MOD.gdOk(g, 'bad'); if (r >= (bad ? MOD.FO.evB : MOD.FO.ev)) return; await MO.disaster(bad && z < .8 ? 'jinx' : 'god'); };

/* ---------- 世界末日：一次比一次嚴重 ----------
   c：現金少多少 [有錢的人, 其他人, 遙遙領先, 遙遙落後]；h：每棟房子被打中的機率和掉幾級（順序一樣）；lm：地標會不會受影響 */
MOD.DML = [{t: '第一波', st: 1, c: [.25, .08, .35, 0], h: [[.65, 1], [.35, 1], [.8, 1], [0, 0]], lm: 0, mn: .25}, {t: '第二波', st: 2, c: [.48, .18, .6, .04], h: [[.82, 2], [.48, 1], [.92, 2], [.12, 1]], lm: 0, mn: .4}, {t: '第三波', st: 3, c: [.58, .24, .7, .06], h: [[.72, 2], [.46, 2], [.85, 3], [.2, 1]], lm: 1, mn: .5}, {t: '毀滅級', st: 4, c: [.75, .3, .85, .1], h: [[.95, 9], [.58, 3], [1, 9], [.3, 1]], lm: 1, mn: .65}];
MOD.dmL = g => MOD.DML[Math.min(MOD.DML.length, Math.max(1, g.dm && g.dm.n || 1)) - 1];
MO.doomWho = async p => { const g = MO.g, nm = esc(MO.cn(p.i)); if (MO.Z) { MO.focus(p.i); const v = MO.Z.D[p.i].G.position; for (let j = 0; j < 5; j++) setTimeout(() => { if (MO.Z && MO.el) MO.fx(v.x, .5 + j * .12, v.z, j % 2 ? '💀' : '🌑', 5, {sp: .7, up: 1.1, s: .3, life: 1.3}); }, j * 260); } MO.flash('#2a0f3a'); Sfx.play('lose'); MO.vib('jinx'); MO.banner(`🌑 ${nm}一直又窮又衰，怨氣爆發了！<br>忍不住下了詛咒…<b>世界末日要來了</b>`, 3200); MO.log(p.i, `🌑 ${MO.cn(p.i)}的怨氣爆發，下了詛咒，引來世界末日`); MO.draw(); await MO.w(600); MO.say(p.i, 'mad'); await MO.w(2300); };
MO.doom = MO.insWrap(async () => { const g = MO.g, A = g.P.filter(p => !p.out); if (A.length < 2) return; MOD.dmPlan(g); const D = g.dm; D.n = (D.n || 0) + 1; const E = MOD.dmL(g), cz = D.who >= 0 && g.P[D.who] && !g.P[D.who].out ? g.P[D.who] : null; if (cz) await MO.doomWho(cz);
  MO.evOn = 1; const k0 = MOD.DMK[MO.rnd() * MOD.DMK.length | 0], k = MO.doomK || k0, [ic, nm, why] = MO.DOOM[k], q = MOD.gapQ(g), pw = '★'.repeat(E.st) + '☆'.repeat(4 - E.st);
  MO.banner(`${ic} 世界末日！${nm} ${ic}<br><small>第 ${D.n} 次　${E.t}　威力 ${pw}</small>`, 3200); MO.log(-1, `${ic} 第 ${D.n} 次世界末日：${nm}（${E.t}），${why}`); MO.draw(); await MO.w(500);
  /* v3.29：送房子改成末日過後一起分配（s_mono74）；這裡只留給關掉的時候用 */ let gift = null; if (q && !(MOD.EQ && MOD.EQ.on)) { gift = g.T.filter(x => x.t === 'prop' && x.own === q.T.i && x.lv > 0 && x.lv < 5 && !(x.angel > 0)).sort((x, y) => MOD.value(y) - MOD.value(x))[0] || null; if (gift) { g.bal = g.bal || {}; g.bal.d = (g.bal.d || 0) + 1; gift.own = q.P.i; MO.banner(`🏠 末日來臨前，${esc(MO.cn(q.P.i))}先拿到${esc(MO.cn(q.T.i))}的<b>${esc(gift.n)}</b>（${MOD.LVN[gift.lv]}）`, 3000); MO.log(q.P.i, `🏠 末日前：${MO.cn(q.P.i)}拿到${MO.cn(q.T.i)}的${gift.n}`); if (MO.Z) MO.pk3 = {t: performance.now() + 2200, v: MO.tpos(gift.i)}; await MO.build(gift, 'take'); MO.draw(); await MO.w(1900); } }
  /* 先把結果算好（用同一組亂數，線上和回放都一樣），再播動畫 */ const W = A.map(p => MOD.worth(g, p)), avg = W.reduce((a, b) => a + b, 0) / W.length, ty = A.map((p, j) => q && p === q.P ? 3 : q && p === q.T ? 2 : W[j] >= avg ? 0 : 1), hit = [];
  A.forEach((p, j) => { const [pr, lv] = E.h[ty[j]], own = g.T.filter(x => x.t === 'prop' && x.own === p.i && x.lv > 0), H = own.filter(x => { const r = MO.rnd(); return x !== gift && !(x.angel > 0) && (x.lv < 5 || E.lm) && r < pr; });
    /* 不管多慘，有房子的人至少留得住一棟（越窮留越多） */ const keep = Math.min(own.length, [1, 2, 1, 3][ty[j]]), flat = H.filter(x => x.lv - lv <= 0); let safe = own.length - flat.length; flat.sort((x, y) => MOD.value(y) - MOD.value(x)); const sv = new Set(); for (const x of flat) { if (safe >= keep) break; sv.add(x.i); safe++; } H.forEach(x => { if (!sv.has(x.i)) hit.push([x, Math.max(0, x.lv - lv)]); }); });
  /* 一定有房子遭殃：受損的比例不能低於 mn，而且至少有一棟整棟倒塌。不夠就從最有錢的人、最貴的房子開始補 */ { const ok = x => x.t === 'prop' && x.own >= 0 && x.lv > 0 && x !== gift && !(x.angel > 0) && (x.lv < 5 || E.lm), a0 = g.T.filter(ok), all = a0.length ? a0 : g.T.filter(x => x.t === 'prop' && x.own >= 0 && x.lv > 0 && !(x.angel > 0)), H = new Set(hit.map(([x]) => x.i)), rk = MOD.rich(g).filter(p => !p.out), left = i => g.T.filter(x => x.t === 'prop' && x.own === i && x.lv > 0).length - hit.filter(([x, to]) => x.own === i && !to).length, need = Math.ceil(all.length * E.mn);
    for (const p of rk) for (const x of all.filter(x => x.own === p.i).sort((a, b) => MOD.value(b) - MOD.value(a))) { if (hit.length >= need) break; if (H.has(x.i) || q && p === q.P) continue; const to = Math.max(0, x.lv - Math.min(3, E.h[0][1])); if (!to && left(p.i) < 2) continue; hit.push([x, to]); H.add(x.i); }
    if (all.length && !hit.some(([, to]) => !to)) { const o = rk.find(p => all.some(x => x.own === p.i) && left(p.i) > 1) || rk.find(p => all.some(x => x.own === p.i)), x = o && all.filter(x => x.own === o.i).sort((a, b) => a.lv - b.lv || MOD.value(b) - MOD.value(a))[0]; if (x) { const h = hit.find(z => z[0] === x); if (h) h[1] = 0; else hit.push([x, 0]); } } }
  const chg = A.map((p, j) => -Math.round(Math.max(0, p.cash) * E.c[ty[j]] / 10) * 10); await MO.doomFx(k);
  hit.forEach(([x, to]) => { x.lv = to; if (!to) x.gold = x.fest = 0; }); await Promise.all(hit.map(([x], j) => new Promise(r => setTimeout(r, j * 60)).then(() => MO.build(x, 'down')))); thud(40);
  A.forEach((p, j) => { if (!chg[j]) { MO.log(p.i, `🍀 ${MO.cn(p.i)}的現金沒有損失`); return; } p.cash += chg[j]; MO.log(p.i, `${MO.cn(p.i)}的現金少了 $${n$(-chg[j])}（${Math.round(E.c[ty[j]] * 100)}%）`); MO.float(p.i, `-$${n$(-chg[j])}`, 'dn'); });
  MO.log(-1, `${ic} 末日結果：${hit.length} 棟房子受損，${hit.filter(z => !z[1]).length} 棟整棟倒塌`);
  const pc = v => Math.round(v * 100) + '%', cnt = i => hit.filter(([x]) => x.own === i).length, worst = A.slice().sort((x, y) => cnt(y.i) - cnt(x.i))[0]; MO.draw();
  MO.banner(`🏚️ ${hit.length ? `${hit.length} 棟房子受損，其中 ${hit.filter(z => !z[1]).length} 棟整棟倒塌<br>${esc(MO.cn(worst.i))}最慘（${cnt(worst.i)} 棟）` : '還沒有人蓋房子，逃過一劫'}<br>💸 越有錢，現金損失越多：${q ? `${esc(MO.cn(q.T.i))}少 ${pc(E.c[2])}、${esc(MO.cn(q.P.i))}${E.c[3] ? `只少 ${pc(E.c[3])}` : '沒事'}` : `有錢的人 ${pc(E.c[0])}，其他人 ${pc(E.c[1])}`}`, 3600); Sfx.play('lose'); await MO.w(3000);
  D.at = MOD.top(g) + 1; D.ck = 0; D.due = 0; D.who = -1; MOD.foSet(g, 'doom'); /* 詛咒發洩完了：每個人的怨氣都從頭算 */ g.P.forEach(p => { p.wk = p.woe = 0; });
  MO.evOn = 0; MO.view = 'f'; if (MO.focus) MO.focus(g.turn); MO.draw(); });

/* ---------- 玩家狀態多一項「怨氣」 ---------- */
{ const st = MO.stL; MO.stL = p => { const L = st(p); if (!p.out && p.wk > 0) L.push(['🌑', '怨氣累積', `連續 ${p.wk} 回合又窮又衰。60% 起可能引來世界末日，80% 馬上爆發`, Math.round(p.woe * 100) + '%', -1]); return L; }; }
/* 剛復活的那一圈：過路費夾在 $5,000～$20,000（放在所有加成的最後面，漲價、連地都不會再往上加） */
{ const rn = MOD.rent; MOD.rent = (g, x, payer) => { const r = rn(g, x, payer); return payer && r > 0 && MOD.rvOn(payer) ? Math.max(MOD.RVV.lo, Math.min(MOD.RVV.hi, r)) : r; }; }
