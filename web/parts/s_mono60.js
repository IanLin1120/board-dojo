/* ============================================================
   環遊地王 v3.18（一）：地價、過路費、起點薪水、獎金重新訂
   ============================================================ */
/* ---------- 地價 ----------
   第 1 圈最便宜 $3,000、最貴 $8,000，照每塊地原本的排名平均分布；之後跟著物價每圈 +5% */
MOD.LAND = [3000, 8000];
{ const C = new WeakMap(); MOD.landR = g => { let r = C.get(g.T); if (!r) { const P = g.T.filter(x => x.price > 0).map(x => x.price); r = [Math.min(...P), Math.max(...P)]; C.set(g.T, r); } return r; }; }
MOD.land0 = (g, x) => { const [a, b] = MOD.landR(g), [lo, hi] = MOD.LAND; return Math.round((lo + (hi - lo) * (b > a ? (x.price - a) / (b - a) : .5)) / 100) * 100; };
MOD.buyPrice = (g, x, p) => { const v = MOD.r$(MOD.land0(g, x) * MOD.px(g)); return p && p.id === 'pri' ? Math.round(v * MOD.skP.pri / 50) * 50 : v; };
/* ---------- 蓋房子 ----------
   UC 是「原始地價」的倍數，一級比一級貴；高級的房子要後面幾圈才蓋得到，正好把後期的錢花掉 */
MOD.UC = [3.6, 5.2, 7.5, 10.5, 15];
MOD.ucSum = (g, x, a, b) => { let c = 0; for (let l = a; l < b; l++) c += x.price * MOD.UC[l]; return c; };
{ const nx = (g, l) => MOD.nx(g, l); MOD.bcost = (g, x, p) => { const n = nx(g, x.lv); let c = MOD.ucSum(g, x, x.lv, n); if (n - x.lv > 1) c *= .75; if (p && p.id === 'niu') c *= MOD.skP.niu; if (p && !MOD.fair(g) && MOD.lead(g, p)) c *= 1.3; return MOD.r$(c * MOD.px(g)); }; }
MOD.value = (x, g) => { g = g || MO.g; return MOD.r$((MOD.land0(g, x) + MOD.ucSum(g, x, 0, x.lv) * .85) * MOD.px(g)); };
/* ---------- 過路費 ----------
   各級的倍數；自己還在跑第 1 圈的人，踩到別人的地最多付地價的一半 */
MOD.RENT = [.13, .53, 1.25, 2.35, 3.6, 5.3]; MOD.TB = 4.5;
{ const rn = MOD.rent; MOD.rent = (g, x, payer) => { const r = rn(g, x, payer); if (!(r > 0)) return r; const first = payer ? (payer.laps || 0) < 1 : false; return first ? Math.min(r, Math.round(MOD.buyPrice(g, x) / 2 / 10) * 10) : r; }; }
/* ---------- 起點薪水 ----------
   跑完第 1 圈 $10,000，之後每圈多 $5,000，最多 $50,000；落後的人再多一點，剛好停在起點加倍，這些加起來一樣最多 $50,000 */
MOD.SAL = [10000, 5000, 50000];
MOD.salB = p => Math.min(MOD.SAL[2], MOD.SAL[0] + MOD.SAL[1] * Math.max(0, (p.laps || 1) - 1));
MOD.salary = (g, p, e) => { const b = MOD.salB(p); let v = b; if (e) v *= 2; if (p.fx && p.fx.bonus) v *= 2; if (!MOD.fair(g) && !MOD.lead(g, p)) v *= 1 + Math.min(.5, MOD.lagR(g, p) * .7); v = Math.min(MOD.SAL[2], v); /* 金爺的技能另外算 */ if (p.id === 'gin') v += Math.min(MOD.SKCAP, b * (MOD.skP.gin - 1)); return MOD.r$(v); };
/* ---------- 獎金 ----------
   第 1 圈最少 $4,000，每多一圈多一倍，最多 12 倍；大獎的底比較高，單筆還是最多 $50,000 */
MOD.RW = [4000, 12, 50000];
MOD.rwM = g => Math.min(MOD.RW[1], MOD.top(g) + 1);
MOD.rwB = v => MOD.RW[0] * (1 + Math.max(0, Math.min(1, (v - 1000) / 5000)));
MOD.win = (g, v) => Math.min(MOD.RW[2], MOD.r$(MOD.rwB(v) * MOD.rwM(g)));
MOD.potV = g => Math.max(MOD.win(g, 1000), Math.min(MOD.RW[2], g.pot));
/* 最後兩圈的補助 */ MOD.lateB = (g, p) => { if (!MOD.late(g)) return 0; const L = MOD.rich(g); if (L.length < 2 || L[0] === p) return 0; const gap = MOD.worth(g, L[0]) - MOD.worth(g, p); return gap > 2000 ? Math.min(MOD.win(g, 1000), Math.max(MOD.RW[0], MOD.r$(gap * .12))) : 0; };
/* 小遊戲：最後一名就是基本獎金，名次越前越高 */
MG.PB = [8000, 6500, 5000, 4000, 4000, 4000]; MG.PC = [50000, 48000, 44000, 40000, 40000, 40000];
/* 任務：最少 $15,000，圈數多了以後也不會比基本獎金少 */
{ const mv = MO.msV; MO.msV = (k, n) => Math.min(MOD.RW[2], Math.max(mv(k, n), MO.g ? MOD.RW[0] * MOD.rwM(MO.g) : 0)); }
MG.prize = (g, r) => Math.min(MG.PC[r] || 40000, Math.round((MG.PB[r] || 4000) * MOD.rwM(g) / 500) * 500);

/* ---------- 天罰：第一名正被關在監獄、醫院或外星基地時不會來 ---------- */
{ const wr = MO.wrath; MO.wrath = async (...a) => { const g = MO.g, L = g && MOD.rich(g).filter(q => !q.out); if (L && L[0] && !MOD.roam(L[0])) return; return wr(...a); }; }
