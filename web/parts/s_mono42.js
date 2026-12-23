/* ============================================================
   大富翁 v3.11：每張地圖的特色小遊戲接到棋盤上、特色任務
   1. 停在特色格：還在場上的人同時玩同一關，分數越高拿越多，最高分再加一筆
   2. 任務：每個人的任務和獎金都一樣，做完就領；三個全部完成再加一筆大獎
   ============================================================ */
MO.evTx = () => { const k = MO.g.o.map, [n] = MOD.EVN(k); return `停在這格，還在場上的人一起玩「${n}」，題目都一樣。${MG.tip[k] || ''}。分數越高拿越多，最高分再多一筆。`; };
{ const pk = MOD.peek; MOD.peek = (g, p, v) => { const R = pk(g, p, v); if (R.x && R.x.t === 'ev') R.st = 'ev'; return R; }; MO.HTX.ev = ['ok', '全員小遊戲']; }

/* ---------- 大家同時做的選擇：每個真人一筆，依座位順序記錄；自己先玩，再等別人 ---------- */
MO.decAll = async (P, local, auto) => { const g = MO.g, i0 = g.dec.length, V = P.map(() => undefined), F = MN.ff, net = MN.on && g.net; if (!P.length) return V;
  if (MO.rp) { for (let k = 0; k < P.length; k++) { V[k] = MO.rp.d[i0 + k]; if (V[k] === undefined) { MO.rpDone(); throw MO.STOP; } } }
  else if (F && i0 < F.length) { P.forEach((q, k) => { V[k] = F[i0 + k]; }); if (i0 + P.length >= F.length) { MN.ff = null; toast('✅ 已經追上了', 2000); MN.send({t: 'mb'}); } }
  const rest = P.map((q, k) => k).filter(k => V[k] === undefined);
  if (rest.length && !net) for (const k of rest) V[k] = MO.afk ? await auto(P[k]) : await local(P[k]);
  else if (rest.length) { MN.mv = {}; const set = (k, v) => { const w = MN.Q[i0 + k]; if (w !== undefined) { V[k] = w; delete MN.Q[i0 + k]; } else { V[k] = v; MN.put(i0 + k, v); } MN.mv[i0 + k] = V[k]; }, mine = k => MN.own(P[k].i) === myUid();
    const me = rest.filter(k => mine(k) && P[k].i === MO.mine()); for (const k of rest) if (mine(k) && !me.includes(k)) set(k, await auto(P[k])); for (const k of me) set(k, MO.afk ? await auto(P[k]) : await MN.timed(() => local(P[k]), auto)); for (const k of rest) if (V[k] === undefined) V[k] = await MN.get(i0 + k, P[k], () => auto(P[k])); }
  P.forEach((q, k) => { if (V[k] == null) V[k] = 0; g.dec.push(V[k]); }); return V; };

/* ---------- 特色格 ---------- */
MO.evPlay = async (p, day) => { const g = MO.g, k = g.o.map, [nm, ic] = MOD.EVN(k), L = g.P.filter(q => !q.out), tk = g.tk || 0;
  if (!day && g.evt != null && tk - g.evt < L.length) { MO.banner(`${ic} ${nm}正在換場，先送${esc(MO.cn(p.i))}一份紀念品`, 1600); return MO.earn(p, MOD.amt(g, 400), `收到${nm}的紀念品`); }
  g.evt = tk; g.evl = Math.max(...g.P.map(q => q.laps)); const sd = MO.rnd() * 2147483647 | 0, lv = Math.max(1, Math.min(3, g.o.lv || 2)), ai = L.map(() => { const r = MO.rnd() + MO.rnd() + MO.rnd() - 1.5; return Math.round(Math.max(8, Math.min(98, [44, 57, 68][lv - 1] + r * 26))); });
  Sfx.play('combo'); thud(24); MO.banner(day ? `${ic} 特色活動時間：${nm}！大家一起玩，分數越高拿越多` : `${ic} ${nm}開始！大家一起玩，分數越高拿越多`, 2200); MO.log(day ? -1 : p.i, day ? `${ic} 特色活動：${nm}，大家一起玩` : `${ic} ${MO.cn(p.i)}走到${nm}，大家一起玩`); await MO.w(1500);
  const hs = L.filter(q => g.hs ? g.hs[q.i] : q.i === 0), V = await MO.decAll(hs, () => MG.run(k, sd), async () => 40 + Math.round(Math.random() * 35)); if (!MO.el || MO.g !== g) return;
  const R = L.map((q, j) => { const h = hs.indexOf(q); return {q, s: Math.max(0, Math.min(100, Math.round(h >= 0 ? +V[h] || 0 : ai[j])))}; }), top = Math.max(...R.map(r => r.s)); R.forEach(r => { r.w = top > 0 && r.s === top; r.v = MOD.amt(g, 600 + r.s * 14) + (r.w ? MOD.amt(g, 800) : 0); });
  await MO.evBoard(nm, ic, R); if (!MO.el || MO.g !== g) return;
  R.forEach(r => { r.q.cash += r.v; MO.float(r.q.i, `+$${n$(r.v)}`, 'up'); MO.log(r.q.i, `${ic} ${MO.cn(r.q.i)}在${nm}拿到 ${r.s} 分，+$${n$(r.v)}`); if (r.s >= 50) MO.msAdd(r.q, 'play'); }); const b = R.find(r => r.w); if (b) MO.say(b.q.i, 'laugh'); Sfx.play('coin'); MO.draw(); return MO.w(900); };
MO.evBoard = (nm, ic, R) => new Promise(done => { if (MN.ff || !MO.el) return done(); const L = R.slice().sort((a, b) => b.s - a.s || a.q.i - b.q.i), me = MO.mine(), box = el(`<div class="mgO"><div class="mgB res"><div class="mgH"><b>${ic} ${nm}成績</b></div><div class="mgL">${L.map((r, j) => `<div class="${r.w ? 'win' : ''}" style="animation-delay:${j * .09}s"><span class="a" style="--pc:${MO.PC[r.q.i]}">${chib(r.q.id, 'n')}</span><span class="n"><b>${esc(MO.cn(r.q.i))}${r.q.i === me ? '（你）' : ''}</b><i><u style="width:${r.s}%"></u></i></span><span class="m"><b>+$${n$(r.v)}</b><small>${r.s} 分</small></span></div>`).join('')}</div></div></div>`); let over = 0; const o = {el: box, closed: false, close() { if (over) return; over = 1; o.closed = true; const i = sheets.indexOf(o); if (i >= 0) sheets.splice(i, 1); box.classList.add('out'); setTimeout(() => box.remove(), 260); done(); }}; sheets.push(o); MO.el.append(box); requestAnimationFrame(() => box.classList.add('on')); const t0 = performance.now(); box.onclick = () => { if (performance.now() - t0 > 900) o.close(); }; if (L[0] && L[0].q.i === me) FX.burst('confetti', 70); Sfx.play('hu'); setTimeout(() => o.close(), 4200); });

/* ---------- 任務 ----------
   每個人依同樣的順序拿到同樣的任務，三個都做完再加一筆大獎；沒做完的一直留著，不會被換掉。
   20 圈以上的局：自己的三個做完，馬上換下一組新的三個 */
MO.MSB = 50000;
MO.MSK = {
  col: ['📍', '到處走走', g => g.T.length > 28 ? 5 : 4, n => `停在 ${n} 個不同的地產`, 20000],
  ride: ['🚄', '交通達人', () => 1, n => `搭 ${n} 次火車、高鐵或飛機`, 18000],
  card: ['🎴', '好運連連', () => 2, n => `抽 ${n} 張機會或命運`, 15000],
  build: ['🏗️', '大興土木', () => 3, n => `蓋房子或升級 ${n} 次`, 18000],
  toll: ['💰', '收租高手', () => 2, n => `收到 ${n} 次過路費`, 18000],
  item: ['🎒', '道具玩家', () => 1, n => `使用 ${n} 次道具`, 15000],
  play: ['🏅', '小遊戲高手', () => 1, () => '小遊戲拿到 50 分以上', 18000],
  lap: ['🏁', '健行家', () => 2, n => `再走完 ${n} 圈`, 15000]
};
/* 每張地圖開局的三個招牌任務；之後換批時從全部種類裡抽 */
MO.MSN = {tw: {col: '環島集章', ride: '鐵道環島', play: '夜市高手'}, tpe: {col: '捷運集章', item: '信義血拼', toll: '台北包租公'}, jp: {col: '御朱印巡禮', card: '神社求籤', play: '祭典達人'}, kr: {col: '韓流打卡', build: '漢江奇蹟', play: '不動如山'}, cn: {col: '通關文牒', build: '修築長城', card: '廟會抽籤'}, eu: {col: '歐洲護照', ride: '歐鐵通票', toll: '古堡收租'}, us: {col: '66 號公路', item: '瘋狂購物節', build: '摩天大樓'}, sea: {col: '跳島旅行', play: '水上市場王', card: '廟宇祈福'}, af: {col: '草原追蹤', play: '生態攝影師', lap: '動物大遷徙'}, au: {col: '大洋洲環線', play: '衝浪好手', lap: '內陸公路'}, vc: {col: '資料節點', item: '駭客工具', build: '伺服器擴建'}};
/* 第 n 組任務：需要時才抽，抽過就固定，所以每個人的第 n 組都一樣 */
MO.msSet = n => { const g = MO.g, S = g.ms.S; while (S.length <= n) { const i = S.length, N = MO.MSN[g.o.map] || MO.MSN.tw, can = k => k === 'play' ? g.T.some(x => x.t === 'ev') : k === 'ride' ? g.T.some(x => MO.RIDE[x.t]) : true, pv = i ? S[i - 1].map(m => m.k) : [], L = i ? [] : Object.keys(N).filter(can), rest = Object.keys(MO.MSK).filter(k => can(k) && !L.includes(k) && !pv.includes(k)); while (L.length < 3 && rest.length) L.push(rest.splice(MO.rnd() * rest.length | 0, 1)[0]); S.push(L.map(k => ({k, t: MO.MSK[k][2](g)}))); } return S[n]; };
MO.msGo = (p, n) => { MO.msSet(n); p.mi = n; p.mc = [0, 0, 0]; p.mok = [0, 0, 0]; p.mps = []; p.mlp = p.laps; };
MO.msNew = () => { const g = MO.g; g.ms = {S: [], more: g.o.lap >= 20 ? 1 : 0}; g.P.forEach(p => MO.msGo(p, 0)); MO.msPip(); };
MO.msL = p => { const g = MO.g; return g && g.ms && g.ms.S && p && g.ms.S[p.mi || 0] || []; };
MO.msNm = k => (MO.MSN[MO.g.o.map] || {})[k] || MO.MSK[k][1];
MO.msV = k => MO.MSK[k][4];
MO.msAdd = (p, k, key) => { if (!p || !p.mc || p.out) return; MO.msL(p).forEach((m, j) => { if (m.k !== k || p.mok[j]) return; if (k === 'col') { if (p.mps.includes(key)) return; p.mps.push(key); } p.mc[j] = Math.min(m.t, p.mc[j] + 1); }); };
/* 每一回合結束時看看誰完成了 */
MO.msChk = async () => { const g = MO.g; if (!g || !g.ms || !g.ms.S || g.over) return; for (const p of g.P) { if (p.out || !p.mc) continue; const L = MO.msL(p); for (let j = 0; j < L.length; j++) { const m = L[j]; if (m.k === 'lap') p.mc[j] = Math.max(p.mc[j], Math.min(m.t, p.laps - p.mlp)); if (p.mok[j] || p.mc[j] < m.t) continue; p.mok[j] = 1; const all = L.every((_, i) => p.mok[i]), v = MO.msV(m.k) + (all ? MO.MSB : 0), nm = MO.msNm(m.k); p.cash += v; MO.msPip(); MO.float(p.i, `+$${n$(v)}`, 'up'); MO.banner(`🎯 ${esc(MO.cn(p.i))}完成「${nm}」${all ? '，三個任務全部達成' : ''}！+$${n$(v)}`, 2400); MO.log(p.i, `🎯 ${MO.cn(p.i)}完成任務「${nm}」${all ? '，三個全部達成' : ''}，+$${n$(v)}`); Sfx.play('hu'); if (p.i === MO.mine()) { FX.burst(all ? 'confetti' : 'coin', all ? 120 : 60); thud(all ? 80 : 40); } MO.say(p.i, all ? 'laugh' : 'nice'); MO.draw(); await MO.w(1400);
    if (all && g.ms.more && g.o.lap - p.laps >= 1) { MO.msGo(p, (p.mi || 0) + 1); const t = MO.msL(p).map(m => MO.msNm(m.k)).join('、'); MO.msPip(); MO.log(p.i, `🎯 ${MO.cn(p.i)}拿到新任務：${t}`); if (p.i === MO.mine()) { MO.banner(`🎯 新的三個任務：${t}`, 2600); await MO.w(1300); } break; } } } };
/* 計數的地方 */
{ const ld = MO.land; MO.land = async p => { const g = MO.g, x = g.T[p.pos]; if (x) { if (x.t === 'prop') MO.msAdd(p, 'col', x.i); else if (x.t === 'ch' || x.t === 'fa') MO.msAdd(p, 'card'); } return ld(p); };
  const rf = MO.rideFx; MO.rideFx = async function (p) { MO.msAdd(p, 'ride'); return rf.apply(this, arguments); };
  const up = MO.up; MO.up = async (p, x, free) => { const l = x.lv; await up(p, x, free); if (x.own === p.i && x.lv > l) MO.msAdd(p, 'build'); };
  const py = MO.pay; MO.pay = async (p, a, to, why) => { const v = await py(p, a, to, why); if (to && to !== 'pot' && v > 0 && /過路費/.test(why || '')) MO.msAdd(to, 'toll'); return v; };
  const ap = MO.apply; MO.apply = async function (p, k) { const h = p.items.includes(k), r = await ap.apply(this, arguments); if (h) MO.msAdd(p, 'item'); return r; };
  const tu = MO.turn; MO.turn = async p => { const g = MO.g; if (g && !g.over) { g.tk = (g.tk || 0) + 1; if (!g.ms || !g.ms.S) { MO.msNew(); MO.banner(`🎯 任務：${MO.msL(g.P[0]).map(m => MO.msNm(m.k)).join('、')}`, 2400); await MO.w(900); } } await tu(p); if (MO.g !== g || !g || g.over) return; await MO.msChk(); if (MO.g !== g || !MO.el || g.over) return; /* 兩圈都沒有人踩到特色格，就直接辦一次，每一局都玩得到 */ const top = Math.max(...g.P.map(q => q.laps)); if (g.evl == null) g.evl = 0; if (top - g.evl >= 2 && g.o.lap - top >= 1 && g.T.some(x => x.t === 'ev')) { await MO.evPlay(p, 1); if (MO.g === g && MO.el && !g.over) await MO.msChk(); } }; }

/* ---------- 任務按鈕和任務表 ---------- */
MO.msPip = () => { const g = MO.g, e = MO.el; if (!g || !e) return; let b = $('.moMs', e); if (!g.ms || !g.ms.S) { if (b) b.remove(); return; } if (!b) { b = el('<button class="moMs" data-m="ms" aria-label="任務"></button>'); } const ld = e.classList.contains('land'), H = $('.moH', e), at = ld ? H && $('[data-m=own]', H) : $('.moZ', e); if (at && b.nextElementSibling !== at) at.before(b); b.classList.toggle('inH', ld); const p = g.P[MO.mine()] || g.P[0], h = `<b>任務</b><span>${MO.msL(p).map((m, j) => `<i class="${p.mok && p.mok[j] ? 'on' : ''}"><u style="height:${Math.round(100 * Math.min(1, (p.mc ? p.mc[j] : 0) / m.t))}%"></u></i>`).join('')}</span>`; if (b.dataset.h !== h) { b.dataset.h = h; b.innerHTML = h; } };
MO.msSheet = () => { const g = MO.g; if (!g || !g.ms || !g.ms.S) return; const p = g.P[MO.mine()] || g.P[0], L = MO.msL(p), land = MO.el && MO.el.classList.contains('land'), sh = sheet({title: '🎯 特色任務', foot: land ? '' : '<button class="btn pri">知道了</button>'}); if (!land) sh.foot.onclick = () => sh.close(); const done = L.every((_, j) => p.mok[j]);
  sh.body.innerHTML = `<div class="msT">大家的任務和獎金都一樣。${g.ms.more ? '三個都做完，馬上換新的三個。' : done ? '你已經全部完成了！' : '沒做完的會一直留著。'}</div><div class="msG">${L.map((m, j) => { const K = MO.MSK[m.k], c = p.mc[j], ok = p.mok[j]; return `<div class="msR ${ok ? 'ok' : ''}"><em>${m.k === 'play' ? MOD.EVN(g.o.map)[1] : K[0]}</em><div class="msN"><b>${MO.msNm(m.k)}</b><small>${K[3](m.t)}</small></div><div class="msV"><b>$${n$(MO.msV(m.k))}</b><small>${ok ? '✓ 已完成' : `${c}/${m.t}`}</small></div><i class="msB"><u style="width:${Math.round(100 * c / m.t)}%"></u></i></div>`; }).join('')}</div><div class="msX ${done ? 'ok' : ''}"><span>🏆 三個全部完成</span><b>再加 $${n$(MO.MSB)}</b></div><div class="lbl">大家的進度</div><div class="msA">${g.P.map(q => `<div class="${q.out ? 'x' : ''}" style="--pc:${MO.PC[q.i]}">${chib(q.id, 'n')}<b>${esc(MO.cn(q.i))}</b><span>${MO.msL(q).map((m, j) => `<i class="${q.mok && q.mok[j] ? 'on' : ''}"></i>`).join('')}</span><small>${q.out ? '出局' : g.ms.more ? `第 ${(q.mi || 0) + 1} 組` : `${(q.mok || []).filter(Boolean).length}/${L.length}`}</small></div>`).join('')}</div>`; };
{ const dr = MO.draw; MO.draw = function () { const r = dr.apply(this, arguments); try { MO.msPip(); } catch (e) {} return r; };
  const ck = MO.click; MO.click = e => { const b = e.target.closest('[data-m]'); if (b && b.dataset.m === 'ms') return MO.msSheet(); return ck(e); };
  const ru = MO.rules; MO.rules = function () { const r = ru.apply(this, arguments), sh = sheets[sheets.length - 1], g = MO.g; if (sh && sh.body && g && g.o) { const [nm, ic] = MOD.EVN(g.o.map), ev = g.T.some(x => x.t === 'ev'); sh.body.append(el(`<div><div class="h3">特色小遊戲和任務</div><ol class="ptR">${ev ? `<li>${ic} ${nm}：停在這格，還在場上的人一起玩同一關，分數越高拿越多，最高分再多一筆。連續兩圈沒人停到，也會自動辦一次</li>` : ''}<li>🎯 任務：每個人的任務和獎金都一樣，每個至少 $15,000，三個都完成再加 $50,000；沒做完的會一直留著。玩 20 圈以上時，做完三個馬上換新的三個</li></ol></div>`)); } return r; }; }
