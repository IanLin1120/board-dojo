/* ============================================================
   大富翁 v3.16（二）：花錢更快、獎金規則、末日更狠
   ============================================================ */
/* 物價：地價、升級費、過路費都是每圈 +5%（以第 1 圈為準往上加），最多漲到 IXM。
   起始資金調成 $50,000 以後地價一直沒有跟著調，所以三種的底價也一起調高 */
MOD.IX = .05; MOD.IXM = 1; MOD.PB = 5; MOD.BB = 6; MOD.TB = 4.5; MOD.DM = [.7, .5];
MOD.r$ = v => { const u = v >= 100000 ? 1000 : v >= 30000 ? 500 : v >= 6000 ? 100 : 50; return Math.round(v / u) * u; };
MOD.px = g => 1 + Math.min(MOD.IXM, MOD.IX * MOD.top(g || MO.g));
MOD.tix = g => MOD.TB * MOD.px(g);
{ const v0 = MOD.value; MOD.value = (x, g) => { return MOD.r$(v0(x) * MOD.PB * MOD.px(g)); };
  const bp = MOD.buyPrice; MOD.buyPrice = (g, x, p) => MOD.r$(bp(g, x, p) * MOD.PB * MOD.px(g)); const bc = MOD.bcost; MOD.bcost = (g, x, p) => MOD.r$(bc(g, x, p) * MOD.BB * MOD.px(g)); }
/* 所有獎勵：第一次至少 $5,000，圈數越多給越多，最多 $50,000 */
MOD.WIN = [5000, 50000, 600];
MOD.win = (g, v) => Math.max(MOD.WIN[0] + MOD.top(g) * MOD.WIN[2], Math.min(MOD.WIN[1], MOD.r$(v * MOD.esc(g))));
{ const w0 = MOD.win; MOD.win = (g, v) => Math.min(MOD.WIN[1], w0(g, v)); const sl = MOD.salary; MOD.salary = (g, p, e) => Math.max(MOD.WIN[0] + MOD.top(g) * MOD.WIN[2], Math.min(MOD.WIN[1], sl(g, p, e))); }
MOD.potV = g => Math.max(MOD.win(g, 1000), Math.min(MOD.WIN[1], g.pot));
/* ---------- 一次升好幾級 ---------- */
/* 往上蓋 n 級總共多少錢；上限是買得起的級數 */
MOD.upN = (g, x, p, n) => { const y = {...x}; let c = 0, k = 0; while (k < n && y.lv < 5) { c += MOD.bcost(g, y, p); y.lv = MOD.nx(g, y.lv); k++; } return {c, k, lv: y.lv}; };
MOD.upMax = (g, x, p, m) => { let b = null; for (let n = 1; n <= (m || 5); n++) { const r = MOD.upN(g, x, p, n); if (r.k < n || r.c > (m == null ? p.cash : p.cash)) break; b = r; } return b; };
MO.upN = async (p, x, n) => { const g = MO.g, r = MOD.upN(g, x, p, n); if (!r.k) return; if (r.k > 1) { const a = MOD.upN(g, x, p, r.k - 1); await MO.pay(p, a.c, null); if (p.out || x.own !== p.i) return; MO.invest(p, a.c); x.lv = a.lv; for (let i = 0; i < a.k; i++) MO.msAdd(p, 'build'); } await MO.up(p, x); };
/* 選單：升 1 級、升 2 級、一次蓋到最高 */
MO.upOpt = (p, x, pre, base) => { const g = MO.g, O = [], seen = new Set(); for (const n of [1, 2, 5]) { const r = n === 5 ? (() => { let b = null; for (let k = 1; k <= 5; k++) { const q = MOD.upN(g, x, p, k); if (q.k < k || q.c + (base || 0) > p.cash) break; b = q; } return b; })() : MOD.upN(g, x, p, n); if (!r || n < 5 && r.k < n || r.c + (base || 0) > p.cash || seen.has(r.lv)) continue; seen.add(r.lv); O.push([pre + r.k, r]); } return O; };
/* 電腦一次蓋幾級：留下安全的現金，其他都拿去蓋 */
MOD.aiUpN = (g, p, x, lv, R, base) => { const keep = Math.max(MOD.keep(g, p, lv), MOD.risk(g, p) * (lv > 2 ? .75 : lv > 1 ? .6 : .4)); let n = 0; for (let k = 1; k <= 5; k++) { const r = MOD.upN(g, x, p, k); if (r.k < k || p.cash - r.c - (base || 0) < keep) break; n = k; } return lv < 2 && n > 1 && R() < .5 ? 1 : n; };
MO.upTxt = (g, x, r) => `${MOD.LVN[x.lv]} → <b>${MOD.LVN[r.lv]}</b>`;
{ const pp = MO.prop; MO.prop = async (p, x) => { const g = MO.g, me = MO.hum(p), lv = p.i === 0 ? 3 : g.o.lv, R = MO.rnd;
    if (x.own < 0) { const c = MOD.buyPrice(g, x, p); if (p.cash < c) return pp(p, x); let a = 'no'; if (me) { const O = MO.upOpt(p, x, 'b', c); a = await MO.choose('🏠 要買這塊地嗎？', `${MO.thead(x)}<div class="moRl">各級過路費（現在的行情）</div>${MO.tinfo(x)}<div class="moPy">地價 <b>$${n$(c)}</b>${p.id === 'pri' ? `（公主 ${Math.round(MOD.skP.pri * 100) / 10} 折）` : ''}<span>你的現金 $${n$(p.cash)}</span></div>${MOD.capTx(p) ? `<div class="moCap">${MOD.capTx(p)}</div>` : ''}`, [['buy', `只買地（$${n$(c)}）`, 'pri'], ...O.map(([k, r]) => [k, `買地＋${MOD.LVN[r.lv]}（$${n$(c + r.c)}）`]), ['no', '不買']]); } else if (MOD.aiBuy(g, p, x, lv, R)) { const n = Math.min(MOD.upCap(p), MOD.aiUpN(g, p, x, lv, R, c)); a = n ? 'b' + n : 'buy'; }
      if (a === 'no' || a == null) { MO.log(p.i, `${MO.cn(p.i)}沒買${x.n}`); return; } await MO.pay(p, c, null); MO.invest(p, c); if (p.out) return; x.own = p.i; if (p.id === 'pri') MO.skFx(p); MO.log(p.i, `${MO.cn(p.i)}買下${x.n}（$${n$(c)}）`); MO.say(p.i, 'nice'); await MO.build(x, 'buy'); if (MOD.full(g, x)) { MO.banner(`🌈 ${esc(MO.cn(p.i))}拿下整組顏色！過路費加倍`, 2300); MO.log(p.i, `${MO.cn(p.i)}拿下整組地`); } const n = /^b\d$/.test(a) ? +a[1] : 0; if (n) await MO.upN(p, x, n); return; }
    if (x.own === p.i) { if (x.lv >= 5) return pp(p, x); const cp = MOD.ownCap(p); if (!cp) { if (me) toast('第 1 圈只能買地，第 2 圈起可以升級', 2600); return; } const c = MOD.bcost(g, x, p); if (p.cash < c) return; let n = 0; if (me) { const O = MO.upOpt(p, x, 'u', 0, cp), a = await MO.choose('🏗️ 要升級嗎？', `${MO.thead(x)}${MO.tinfo(x)}<div class="moPy">現在是<b>${MOD.LVN[x.lv]}</b>${p.id === 'niu' ? `（鐵牛 ${Math.round(MOD.skP.niu * 100) / 10} 折）` : ''}${cp > 1 ? `，最多升 ${cp} 級` : ''}<span>你的現金 $${n$(p.cash)}</span></div>`, [...O.map(([k, r], j) => [k, `升到${MOD.LVN[r.lv]}（$${n$(r.c)}）`, j === O.length - 1 ? 'pri' : '']), ['no', '先不要']]); n = /^u\d$/.test(a || '') ? +a[1] : 0; } else if (MOD.aiUp(g, p, x, lv, R)) n = Math.min(cp, MOD.aiUpN(g, p, x, lv, R) || 1); if (n) await MO.upN(p, x, n); return; }
    /* 收購成功後：第 4 圈起可以順便升級一次 */ const o0 = x.own; await pp(p, x); if (x.own !== p.i || o0 === p.i || p.out || g.over || x.lv >= 5 || p.laps < MOD.TKUP) { if (me && x.own === p.i && o0 !== p.i && p.laps < MOD.TKUP && !g.tkh) { g.tkh = 1; toast('前三圈收購的地不能馬上升級，第 4 圈起就可以', 2800); } return; } const c = MOD.bcost(g, x, p); if (p.cash < c) return; const to = MOD.nx(g, x.lv), a = me ? await MO.choose('🏗️ 順便升級嗎？', `${MO.thead(x)}${MO.tinfo(x)}<div class="moPy">剛收購的${esc(x.n)}可以馬上升級一次：${MOD.LVN[x.lv]} → <b>${MOD.LVN[to]}</b><span>你的現金 $${n$(p.cash)}</span></div>`, [['up', `升到${MOD.LVN[to]}（$${n$(c)}）`, 'pri'], ['no', '先不要']]) : p.cash - c > Math.max(MOD.keep(g, p, lv), MOD.risk(g, p) * .6) ? 'up' : 'no'; if (a === 'up') await MO.up(p, x); }; }
MOD.TKUP = 3;
/* ---------- 經過起點：一次幫好幾塊地加蓋 ---------- */
MOD.BDN = 3;
MO.buildDay = async p => { const g = MO.g, me = MO.hum(p), lv = p.i === 0 ? 3 : g.o.lv; if (p.out || g.over || p.laps >= g.o.lap) return; const can = () => g.T.filter(x => x.t === 'prop' && x.own === p.i && x.lv < 5 && MOD.bcost(g, x, p) <= p.cash), gain = x => (MOD.rent(g, {...x, lv: MOD.nx(g, x.lv)}) - MOD.rent(g, x)) / Math.max(1, MOD.bcost(g, x, p)); if (!can().length) return; /* 一次能蓋幾塊也照圈數開放 */ const BN = Math.min(MOD.BDN, Math.max(1, MOD.upCap(p))); if (me) { const a = await MO.choose('🏗️ 回到起點，要加蓋嗎？', `可以選自己的地加蓋，最多 ${BN} 次，照現在的行情付錢。<br><small>你的現金 $${n$(p.cash)}，有 ${can().length} 塊地可以加蓋。</small>`, [['go', '選地加蓋', 'pri'], ['no', '先不要']]); if (a !== 'go') return; }
  for (let k = 0; k < BN; k++) { const L = can(); if (!L.length || p.out) return; let i = null; if (me) i = await MO.pickTile(`🏗️ 加蓋第 ${k + 1} 塊（最多 ${BN} 塊）`, L.map(x => x.i), '夠了'); else { L.sort((a, b) => gain(b) - gain(a)); const x = L[0]; if (p.cash - MOD.bcost(g, x, p) > Math.max(MOD.keep(g, p, lv) * 1.5, MOD.risk(g, p) * (lv > 2 ? 1 : .8))) i = x.i; } if (i == null) return; await MO.up(p, g.T[i]); } };
/* 先加蓋再算閒錢稅，蓋房子的錢就算這一圈的投資 */ { const hd = MO.hoard; MO.hoard = async p => { await MO.buildDay(p); return hd(p); }; }
