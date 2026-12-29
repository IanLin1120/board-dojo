/* ============================================================
   環遊地王 v3.14：
   1. 擲骰可以選「單」「雙」；選雙時兩顆一樣的機率變高，有些角色更高
   2. 連續兩次一樣之後，擲骰區顯示警示並震動（第三次會被關）
   3. 玩家資料卡多一格「狀態」
   4. 每次開新局，電腦的角色和交通工具自動隨機
   ============================================================ */
/* ---------- 單、雙 ---------- 目標用 -1（單）、-2（雙）表示，紀錄、線上、回放都走原本的路 */
/* 兩顆一樣會多走一次。v3.19：選雙時從 42% 降到 30%，也不再有天生容易擲出一樣的角色（他們平均多走 4～10%），改成經過起點的獎金 */
MOD.PAR = {c0: .4, c1: .32, d: .3, sk: 1.5};
MOD.DBL = {};
/* 兩顆一樣多幾成：角色＋座駕 */ MOD.dbB = p => MOD.DBL[p.id] || 0;
for (const k in MOD.DBL) if (MOD.SK[k]) MOD.SK[k][1] += `；擲出兩顆一樣的機率多 ${Math.round(MOD.DBL[k] * 100)}%`;
/* 選單、選雙成功的機率 */ MOD.parC = (p, acc) => MOD.PAR.c0 + MOD.PAR.c1 * acc;
/* 選雙、指針停得多準時，兩顆一樣的機率 */
MOD.dblP = (p, acc, par) => { const B = MOD.dbB(p), c = MOD.parC(p, acc); return par === -2 ? c * Math.min(.8, MOD.PAR.d + B * MOD.PAR.sk) + (1 - c) * (1 / 6 + B * 5 / 6) : par === -1 ? (1 - c) * (1 / 6) : 1 / 6 + B * 5 / 6; };
{ const rl = MOD.roll; MOD.roll = (g, p, aim, acc, R) => { const n = g.o.dice, B = n === 2 ? MOD.dbB(p) : 0, d = () => 1 + (R() * 6 | 0), two = v => [v, v];
    if (aim < 0 && p.fx && p.fx.cursed) return rl(g, p, 0, 0, R); if (!(aim < 0)) { const D = rl(g, p, aim, acc, R); if (B && D[0] !== D[1] && D[0] + D[1] !== aim && R() < B) return two(Math.max(1, Math.min(6, Math.round((D[0] + D[1]) / 2)))); return D; }
    const ok = R() < MOD.parC(p, acc), odd = aim === -1; if (n === 1) return [ok ? 1 + 2 * (R() * 3 | 0) + (odd ? 0 : 1) : d()]; if (!ok) { const D = [d(), d()]; return !odd && B && D[0] !== D[1] && R() < B ? two(D[0]) : D; }
    if (!odd && R() < Math.min(.8, MOD.PAR.d + B * MOD.PAR.sk)) return two(d()); const a = d(); let b; if (odd) b = 1 + 2 * (R() * 3 | 0) + (a % 2 ? 1 : 0); else { const L = [1, 2, 3, 4, 5, 6].filter(x => x !== a && (x + a) % 2 === 0); b = L[R() * L.length | 0]; } return [a, b]; };
  /* 電腦：已經連續兩次一樣就選單避開；容易擲出雙的角色比較常選雙 */ const am = MOD.aiAim; MOD.aiAim = (g, p, lv, R) => { if (g.o.dice === 2 && !(p.fx.remote || p.fx.turtle > 0)) { if (p.dk === 2 && R() < .3 + lv * .22) return -1; const q = p.dk === 2 ? 0 : MOD.dbB(p) ? .34 : .1; if (R() < q) return -2; } return am(g, p, lv, R); }; }
MO.pipI = (L, c) => `<svg class="pip ${c || ''}" viewBox="0 0 24 24"><rect x="2" y="2" width="20" height="20" rx="5.500"/>${({1: [[12, 12]], 2: [[8, 8], [16, 16]], 3: [[7.500, 7.500], [12, 12], [16.500, 16.500]], 4: [[8, 8], [16, 8], [8, 16], [16, 16]]}[L] || []).map(([x, y]) => `<circle cx="${x}" cy="${y}" r="${L === 1 ? 2.700 : 2.100}"/>`).join('')}</svg>`;
MO.parBox = (P, q, n) => { const g = q.st === 'gauge' ? 'disabled' : '', b = (v, t, ic, s) => `<button data-aim="${v}" class="${q.aim === v ? 'on' : ''}${v === -1 && P.dk === 2 && n === 2 ? ' tip' : ''}" ${g} aria-pressed="${q.aim === v}"><i>${ic}</i><span><b>${t}</b><small>${s}</small></span></button>`; return `<div class="moPar">${b(-1, '單', n === 1 ? MO.pipI(3) : MO.pipI(1) + MO.pipI(2), n === 1 ? '1 3 5' : '奇數點')}${b(-2, '雙', n === 1 ? MO.pipI(4) : MO.pipI(4) + MO.pipI(4), n === 1 ? '2 4 6' : '容易一樣')}</div>`; };
MO.parHint = (P, q) => { const n = q.nd || MO.g.o.dice, pc = v => Math.round(v * 100) + '%'; if (n === 1) return `<span class="hN">選<b>${q.aim === -1 ? '單' : '雙'}</b>，指針越準越容易擲中</span><span class="hP">🎯${pc((1 + MOD.parC(P, 1)) / 2)}</span>`; return q.aim === -1 ? `<span class="hN">比較容易擲出<b>單</b></span><em class="mk">仍有 ${pc(MOD.dblP(P, 1, -1))}～${pc(MOD.dblP(P, 0, -1))} 會兩顆一樣</em>` : `<span class="hN">比較容易擲出<b>雙</b></span><em class="ok">兩顆一樣 ${pc(MOD.dblP(P, 0, -2))}～${pc(MOD.dblP(P, 1, -2))}</em>`; };
MO.parBan = (aim, D) => { const s = D.reduce((a, b) => a + b, 0), hit = (s % 2 === 1) === (aim === -1); if (D.length === 2 && D[0] === D[1]) { MO.banner(`✨ 兩顆都是 ${D[0]}！`, 1300); return; } MO.banner(hit ? `🎯 擲出 ${s}，是${aim === -1 ? '單' : '雙'}！` : `擲出 ${s}，沒有擲中${aim === -1 ? '單' : '雙'}`, 1200); };
/* ---------- 連續兩次一樣的警示 ---------- */
MO.dkBox = (P, n) => { const k = P.dk | 0; if (!k || n !== 2 && k < 2) return ''; const d = `<u>${[0, 1, 2].map(i => `<i class="${i < k ? 'on' : ''}"></i>`).join('')}</u>`; return k === 1 ? `<div class="moDk"><span>${d}<b>一次一樣，再擲一次</b></span><small>連續三次會被關</small></div>` : `<div class="moDk hot" role="alert"><span>${d}<b>已經連續兩次一樣！</b></span><small><q>再一樣就被關，</q>選「單」機會較低</small></div>`; };
{ const ar = MO.autoRoll; MO.autoRoll = q => { const r = ar(q), p = q && q.p; if (p && p.i === MO.mine() && !MO.afk && !MO.rp && !MN.ff && p.dk && q.nd !== 1) { if (p.dk === 2) { [[0, 260], [420, 260], [840, 420]].forEach(([t, ms]) => setTimeout(() => { if (MO.rq === q) thud(ms); }, t)); try { if (S.sound !== false) [0, .22, .44].forEach(t => Sfx.n(880, t, .16, 'square', .045, 660)); } catch (e) {} } else thud(60); } return r; }; }

/* ---------- 玩家狀態 ---------- [圖示, 名稱, 說明, 剩多久, 好壞] */
MO.stL = p => { const g = MO.g, f = p.fx || {}, L = [], t = n => `剩 ${n} 回合`, at = {hosp: ['🏥', '住院中', '這回合休息，還要付醫藥費'], ufo: ['🛸', '在外星人研究中心', '被抓走研究，暫時不能行動'], lab: ['🛸', '在外星人研究中心', '被抓走研究，暫時不能行動']}[p.at] || ['🚔', '坐牢中', p.cmp ? `出來補發 $${n$(MOD.cmpV(p))} 和一張道具` : '暫時不能擲骰'];
  if (p.out) return [['💀', '破產', '已經出局', '', -1]]; if (p.skip > 0) L.push([...at, t(p.skip), -1]); if (f.turtle > 0) L.push(['🐢', '烏龜', '每次只能走 1 格', t(f.turtle), -1]); if (f.freeze > 0) L.push(['🧊', '地產冷凍', '自己的地收不到過路費', t(f.freeze), -1]); if (f.poor > 0) L.push(['👻', '窮神附身', '付錢多 30%，收錢少一半', t(f.poor), -1]); if (f.cursed) L.push(['🌑', '被詛咒', '下次擲骰一定踩到別人的地', '下次', -1]); if (p.hd) L.push(['💤', '閒錢警告', `現金太多沒投資，下次課 ${Math.round(MOD.HD.r[Math.min(3, p.hd)] * 100)}%`, '下次起點', -1]); if (p.loan) L.push(['🏦', '銀行貸款', `借了 $${n$(p.loan)}，結算時從資產扣掉`, '', -1]);
  if (f.fortune > 0) L.push(['🧧', '財神附身', '自己的地過路費多 50%', t(f.fortune), 1]); if (p.shield > 0) L.push(['🛡️', '防護罩', '免付一次過路費，還能收購那塊地（第一圈也行）', '1 次', 1]); if (MO.insOn && MO.insOn(p)) L.push(['☂️', '房屋保險', '房子整棟毀掉時賠六成', `剩 ${Math.max(1, p.ins.to - p.laps)} 圈`, 1]); if (f.bonus) L.push(['💵', '加薪', '下次經過起點領兩倍', '下次起點', 1]); if (p.fly) L.push(['✈️', '可以搭飛機', '下回合飛到任何一格', '下回合', 1]); if (f.remote) L.push(['🎮', '遙控骰子', '這次擲骰直接指定點數', '這次', 1]); if (f.dbl) L.push(['✖️', '加倍骰', '這次走兩倍的格數', '這次', 1]); if (f.shoe) L.push(['👟', '跳躍鞋', '這次多走 3 格', '這次', 1]); if (MOD.rvOn && MOD.rvOn(p)) L.push(['✨', '東山再起', `過路費每次只付 $${n$(MOD.RVV.lo)}～$${n$(MOD.RVV.hi)}，收購打七折`, '這一圈', 1]); return L; };
MO.stBox = p => { const L = MO.stL(p); return `<div class="iS"><div class="iSh"><b>狀態</b><small>${L.length ? `${L.length} 項` : ''}</small></div>${L.length ? `<ul>${L.map(([i, n, d, t, k]) => `<li class="${k > 0 ? 'gd' : 'bd'}"><i>${i}</i><span><b>${n}</b><small>${d}</small></span>${t ? `<em>${t}</em>` : ''}</li>`).join('')}</ul>` : '<p>狀態正常，沒有任何效果</p>'}</div>`; };

/* ---------- 開新局：電腦的角色和交通工具自動隨機 ---------- */
/* 專屬座駕：這些角色優先坐自己的 */
MOD.VOWN = {wu: 'cloud', ala: 'carpet'};
MO.crewRoll = all => { const c = MO.crew(), old = new Set(c), a = MO.shuf(CAST.map(x => x.id)), fresh = a.filter(x => !old.has(x)).concat(a.filter(x => old.has(x))), n = []; if (!all) n.push(c[0]); for (const x of fresh) { if (n.length >= 4) break; if (!n.includes(x)) n.push(x); } S.moO = {...(S.moO || {}), cs: n}; if (all && MO.setO) { const V = MOD.VEH.filter(v => !v[3]).map(v => v[0]); MO.setO.veh = MOD.VOWN[n[0]] || V[Math.random() * V.length | 0]; MO.setO.vw = n[0]; } saveS(); return n; };
/* 換成孫悟空就自動配筋斗雲；換回別人就還原成原本選的 */
MO.vehOwn = B => { const o = MO.setO; if (!o) return; const w = MOD.VOWN[MO.crew()[0]]; o.vw = MO.crew()[0]; if (w) { if (!Object.values(MOD.VOWN).includes(o.veh)) o.v0 = o.veh; o.veh = w; } else if (o.v0 && Object.values(MOD.VOWN).includes(o.veh)) { o.veh = o.v0; delete o.v0; } else if (MOD.VEH.some(v => v[0] === o.veh && v[3])) o.veh = 'car'; MO.vehUp(B); };
MO.vehUp = B => { const o = MO.setO, v = B && $('.moVeh', B); if (!o || !v) return; v.outerHTML = MO.vehPick(o.veh); const q = $('.moQk [data-q=veh] small', B); if (q) q.textContent = (MOD.vn(o.veh) || [])[2] || ''; };
{ const mk = MOD.make; MOD.make = (o, ids, R) => { const g = mk(o, ids, R), N = MOD.VEH.filter(v => !v[3]).map(v => v[0]); g.P.forEach((p, i) => { const w = MOD.VOWN[p.id], x = MOD.VEH.find(v => v[0] === p.veh); if (i && w) p.veh = w; else if (x && x[3] && x[3] !== p.id) p.veh = N[R() * N.length | 0]; }); return g; }; }
