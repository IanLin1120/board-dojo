/* ============================================================
   環遊地王 v3.11：每張地圖的特色小遊戲接到棋盤上、特色任務
   1. 停在特色格：還在場上的人同場比賽同一關，照名次領獎金（規則在 s_mono57）
   2. 任務：每三圈新增一批，每個人都一樣，做完就領；累積每完成三個再加一筆大獎
   ============================================================ */
MO.evTx = () => { const k = MO.g.o.map, [n] = MOD.EVN(k), g = MO.g; return `停在這格，還在場上的人同場比賽「${n}」，題目都一樣。${MG.tip[k] || ''}。先比分數，都完成就比誰快；這一圈第一名 $${n$(MG.prize(g, 0))}，最後一名也有 $${n$(MG.prize(g, 3))}。`; };
{ const pk = MOD.peek; MOD.peek = (g, p, v) => { const R = pk(g, p, v); if (R.x && R.x.t === 'ev') R.st = 'ev'; return R; }; MO.HTX.ev = ['ok', '全員小遊戲']; }

/* ---------- 大家同時做的選擇：每個真人一筆，依座位順序記錄；自己先玩，再等別人 ---------- */
MO.decAll = async (P, local, auto) => { const g = MO.g, i0 = g.dec.length, V = P.map(() => undefined), F = MN.ff, net = MN.on && g.net; if (!P.length) return V;
  if (MO.rp) { for (let k = 0; k < P.length; k++) { V[k] = MO.rp.d[i0 + k]; if (V[k] === undefined) { MO.rpDone(); throw MO.STOP; } } }
  else if (F && i0 < F.length) { P.forEach((q, k) => { V[k] = F[i0 + k]; }); if (i0 + P.length >= F.length) { MN.ff = null; toast('✅ 已經追上了', 2000); MN.send({t: 'mb', n: i0 + P.length}); } }
  const rest = P.map((q, k) => k).filter(k => V[k] === undefined);
  if (rest.length && !net) for (const k of rest) V[k] = MO.afk ? await auto(P[k]) : await local(P[k]);
  else if (rest.length) { MN.mv = {}; const set = (k, v) => { const L = MN.Q[i0 + k], j = L ? L.findIndex(x => MN.may(P[k].i, x.u)) : -1; if (j >= 0) { V[k] = L[j].v; delete MN.Q[i0 + k]; } else { V[k] = v; MN.put(i0 + k, v); } MN.mv[i0 + k] = V[k]; }, mine = k => MN.own(P[k].i) === myUid();
    const me = rest.filter(k => mine(k) && P[k].i === MO.mine()); for (const k of rest) if (mine(k) && !me.includes(k)) set(k, await auto(P[k])); for (const k of me) set(k, MO.afk ? await auto(P[k]) : await MN.timed(() => local(P[k]), auto)); for (const k of rest) if (V[k] === undefined) V[k] = await MN.get(i0 + k, P[k], () => auto(P[k])); }
  P.forEach((q, k) => { if (V[k] == null || !Number.isFinite(+V[k])) V[k] = 0; g.dec.push(V[k]); }); return V; };

/* ---------- 特色格 ---------- */
MO.evPlay = async (p, day) => { const g = MO.g, k = g.o.map, [nm, ic] = MOD.EVN(k), L = g.P.filter(q => !q.out), tk = g.tk || 0;
  if (!day && g.evt != null && tk - g.evt < L.length) { MO.banner(`${ic} ${nm}正在換場，先送${esc(MO.cn(p.i))}一份紀念品`, 1600); return MO.earn(p, MOD.win(g, 400), `收到${nm}的紀念品`); }
  g.evt = tk; g.evl = Math.max(...g.P.map(q => q.laps)); const sd = MO.rnd() * 2147483647 | 0, lv = Math.max(1, Math.min(3, g.o.lv || 2)), ai = L.map(q => MG.ai(k, q.bt ? 3 : lv));
  Sfx.play('combo'); thud(24); MO.banner(day ? `${ic} 特色活動時間：${nm}！${L.length} 個人同場比賽，都完成就比誰快` : `${ic} ${nm}開始！${L.length} 個人同場比賽，都完成就比誰快`, 2200); MO.log(day ? -1 : p.i, day ? `${ic} 特色活動：${nm}，大家同場比賽` : `${ic} ${MO.cn(p.i)}走到${nm}，大家同場比賽`); await MO.w(1500);
  const hs = L.filter(q => !q.bt && (g.hs ? g.hs[q.i] : q.i === 0)), V = await MO.decAll(hs, q => MG.run(k, sd, L.map((x, j) => ({q: x, me: x === q, v: hs.includes(x) ? null : ai[j]}))), async q => q && q.i !== MO.mine() ? MG.enc(66 + Math.random() * 30, (MG.TT[k] || 26) * (.66 + Math.random() * .2)) : MG.enc(42 + Math.random() * 45, (MG.TT[k] || 26) * (.8 + Math.random() * .2))); /* 快得不像真人的時間，用很熟練的人的時間算 */ if (g.net) V.forEach((v, j) => { const [s, t] = MG.dec(v), f = MG.FT[k] || (MG.TT[k] || 26) * .6; if (s >= 100 && t < f * .4) V[j] = MG.enc(100, f); }); if (!MO.el || MO.g !== g) return;
  const R = MG.rank(L.map((q, j) => { const h = hs.indexOf(q), [sc, t] = MG.dec(h >= 0 ? V[h] : ai[j]); return {q, s: sc, t}; })); R.forEach(r => { r.w = r.r === 0; r.v = MG.prize(g, r.r); });
  await MO.evBoard(nm, ic, R); if (!MO.el || MO.g !== g) return;
  R.forEach(r => { r.q.cash += r.v; MO.float(r.q.i, `+$${n$(r.v)}`, 'up'); MO.log(r.q.i, `${ic} ${MO.cn(r.q.i)}在${nm}拿第 ${r.r + 1} 名（${r.s} 分${r.t < 99 ? '，' + MG.sec(r.t) : ''}），+$${n$(r.v)}`); if (r.s >= 50) MO.msAdd(r.q, 'play'); }); const b = R.find(r => r.w); if (b) MO.say(b.q.i, 'laugh'); Sfx.play('coin'); MO.draw(); return MO.w(900); };
MO.evBoard = (nm, ic, R) => new Promise(done => { if (MN.ff || !MO.el) return done(); const L = R.slice().sort((a, b) => a.r - b.r), me = MO.mine(), box = el(`<div class="mgO"><div class="mgB res"><div class="mgH"><b>${ic} ${nm}名次</b></div><div class="mgL">${L.map((r, j) => `<div class="${r.w ? 'win' : ''}" style="animation-delay:${j * .09}s"><span class="a" style="--pc:${MO.PC[r.q.i]}">${chib(r.q.id, 'n')}<em class="p${r.r + 1}">${r.r + 1}</em></span><span class="n"><b>${esc(MO.cn(r.q.i))}${r.q.i === me ? '（你）' : ''}</b><i><u style="width:${r.s}%"></u></i></span><span class="m"><b>+$${n$(r.v)}</b><small>${r.s >= 100 ? '完成' : r.s + ' 分'}${r.t < 99 ? `・${MG.sec(r.t)}` : ''}</small></span></div>`).join('')}</div></div></div>`); let over = 0; const o = {el: box, closed: false, close() { if (over) return; over = 1; o.closed = true; const i = sheets.indexOf(o); if (i >= 0) sheets.splice(i, 1); box.classList.add('out'); setTimeout(() => box.remove(), 260); done(); }}; sheets.push(o); MO.el.append(box); requestAnimationFrame(() => box.classList.add('on')); const t0 = performance.now(); box.onclick = () => { if (performance.now() - t0 > 900) o.close(); }; if (L[0] && L[0].q.i === me) FX.burst('confetti', 70); Sfx.play('hu'); setTimeout(() => o.close(), 4200); });

/* ---------- 任務 ----------
   每跑完三圈新增三個任務，第 n 批每個人都一樣；做完就領獎。沒做完的會留著（最多同時六個，太舊的先收掉）。
   累積完成 3、6、9… 個，各再領一筆大獎，不用同一批都做完 */
MO.MSB = 50000; MO.MSE = 3; MO.MSX = 6;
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
MO.msGo = (p, n) => { const L = MO.msSet(n).map(m => ({k: m.k, t: m.t, c: 0, ok: 0, n, lp: p.laps, ps: []})); p.mi = n; let o = (p.ml || []).filter(m => !m.ok); /* 同一種還沒做完的，留舊的就好，不重複 */ const nw = L.filter(m => !o.some(q => q.k === m.k && q.t === m.t && q.c > 0)); o = o.filter(q => !nw.some(m => m.k === q.k)); p.ml = o.concat(nw).slice(-MO.MSX); delete p.mc; delete p.mok; delete p.mps; delete p.mlp; };
MO.msNew = () => { const g = MO.g; g.ms = {S: [], v: 2}; g.P.forEach(p => { p.mn = 0; p.ml = []; MO.msGo(p, 0); }); MO.msPip(); };
MO.msL = p => { const g = MO.g; if (!g || !g.ms || !g.ms.S || !p) return []; /* 舊版存檔玩到一半的局 */ if (!p.ml && p.mc) { p.ml = (g.ms.S[p.mi || 0] || []).map((m, j) => ({k: m.k, t: m.t, c: p.mc[j], ok: p.mok[j], n: 0, lp: p.mlp || 0, ps: p.mps || []})); p.mn = p.ml.filter(m => m.ok).length; p.mi = Math.floor(p.laps / MO.MSE); delete p.mc; } return p.ml || []; };
/* 下一個大獎還差幾個 */
MO.msNx = p => MO.MSE - (p.mn || 0) % MO.MSE;
MO.msNm = k => (MO.MSN[MO.g.o.map] || {})[k] || MO.MSK[k][1];
/* 任務獎金：越後面的批次越高，每批加三成，最多 $50,000 */
MO.msV = (k, n) => Math.min(50000, Math.round(MO.MSK[k][4] * (1 + .3 * (n || 0)) / 500) * 500);
MO.msAdd = (p, k, key) => { if (!p || p.out) return; MO.msL(p).forEach(m => { if (m.k !== k || m.ok) return; if (k === 'col') { if (m.ps.includes(key)) return; m.ps.push(key); } m.c = Math.min(m.t, m.c + 1); }); };
/* 每一回合結束時看看誰完成了；跑滿三圈就發新任務 */
MO.msChk = async () => { const g = MO.g; if (!g || !g.ms || !g.ms.S || g.over) return; for (const p of g.P) { if (p.out) continue; for (const m of MO.msL(p)) { if (m.k === 'lap') m.c = Math.max(m.c, Math.min(m.t, p.laps - m.lp)); if (m.ok || m.c < m.t) continue; m.ok = 1; m.v = MO.msV(m.k, m.n); p.mn = (p.mn || 0) + 1; const big = p.mn % MO.MSE === 0, v = MO.msV(m.k, m.n) + (big ? MO.MSB : 0), nm = MO.msNm(m.k); p.cash += v; MO.msPip(); MO.float(p.i, `+$${n$(v)}`, 'up'); MO.banner(big ? `🏆 ${esc(MO.cn(p.i))}累積完成 ${p.mn} 個任務！<br>「${nm}」＋累積獎，共 <b>$${n$(v)}</b>` : `🎯 ${esc(MO.cn(p.i))}完成「${nm}」！+$${n$(v)}`, big ? 2800 : 2200); MO.log(p.i, `🎯 ${MO.cn(p.i)}完成任務「${nm}」${big ? `，累積 ${p.mn} 個` : ''}，+$${n$(v)}`); Sfx.play('hu'); if (p.i === MO.mine()) { FX.burst(big ? 'confetti' : 'coin', big ? 120 : 60); thud(big ? 80 : 40); } MO.say(p.i, big ? 'laugh' : 'nice'); MO.draw(); await MO.w(1400); }
    const n = Math.floor(p.laps / MO.MSE); if (n > (p.mi || 0) && g.o.lap - p.laps >= 1) { const had = new Set(MO.msL(p).filter(m => !m.ok).map(m => m.k)); MO.msGo(p, n); const t = MO.msL(p).filter(m => m.n === n && !had.has(m.k)).map(m => MO.msNm(m.k)).join('、'); MO.msPip(); MO.log(p.i, `🎯 ${MO.cn(p.i)}拿到新任務：${t || '繼續做原本的'}`); if (p.i === MO.mine() && t) { thud(30); MO.banner(`🎯 跑完 ${p.laps} 圈，新任務：${t}`, 2600); await MO.w(1300); } } } };
/* 計數的地方 */
{ const ld = MO.land; MO.land = async p => { const g = MO.g, x = g.T[p.pos]; if (x) { if (x.t === 'prop') MO.msAdd(p, 'col', x.i); else if (x.t === 'ch' || x.t === 'fa') MO.msAdd(p, 'card'); } return ld(p); };
  const rf = MO.rideFx; MO.rideFx = async function (p) { MO.msAdd(p, 'ride'); return rf.apply(this, arguments); };
  const up = MO.up; MO.up = async (p, x, free) => { const l = x.lv; await up(p, x, free); if (x.own === p.i && x.lv > l) MO.msAdd(p, 'build'); };
  const py = MO.pay; MO.pay = async (p, a, to, why) => { const v = await py(p, a, to, why); if (to && to !== 'pot' && v > 0 && /過路費/.test(why || '')) MO.msAdd(to, 'toll'); return v; };
  const ap = MO.apply; MO.apply = async function (p, k) { const h = p.items.includes(k), r = await ap.apply(this, arguments); if (h) MO.msAdd(p, 'item'); return r; };
  const tu = MO.turn; MO.turn = async p => { const g = MO.g; if (g && g.P[p.i] !== p) throw MO.STOP; if (g && !g.over) { g.tk = (g.tk || 0) + 1; if (!g.ms || !g.ms.S) { MO.msNew(); MO.banner(`🎯 任務：${MO.msL(g.P[0]).map(m => MO.msNm(m.k)).join('、')}`, 2400); await MO.w(900); } } await tu(p); if (MO.g !== g || !g || g.over) return; await MO.msChk(); if (MO.g !== g || !MO.el || g.over) return; }; }

/* ---------- 任務按鈕和任務表 ---------- */
MO.msPip = () => { const g = MO.g, e = MO.el; if (!g || !e) return; let b = $('.moMs', e); if (!g.ms || !g.ms.S) { if (b) b.remove(); return; } if (!b) { b = el('<button class="moMs" data-m="ms" aria-label="任務"></button>'); } const ld = e.classList.contains('land'), H = $('.moH', e), at = ld ? H && $('[data-m=own]', H) : $('.moZ', e); const nx = b.nextElementSibling; if (at && nx !== at && !(nx && nx.classList.contains('moPa') && nx.nextElementSibling === at)) at.before(b); b.classList.toggle('inH', ld); const p = g.P[MO.mine()] || g.P[0], L = MO.msL(p), h = `<b>任務</b><span${L.length > 3 ? ' class="six"' : ''}>${L.map(m => `<i class="${m.ok ? 'on' : ''}"><u style="height:${Math.round(100 * Math.min(1, m.c / m.t))}%"></u></i>`).join('')}</span>`; if (b.dataset.h !== h) { b.dataset.h = h; b.innerHTML = h; } };
MO.msSheet = () => { const g = MO.g; if (!g || !g.ms || !g.ms.S) return; const p = g.P[MO.mine()] || g.P[0], L = MO.msL(p), land = MO.el && MO.el.classList.contains('land'), sh = sheet({title: '🎯 特色任務', foot: land ? '' : '<button class="btn pri">知道了</button>'}); if (!land) sh.foot.onclick = () => sh.close(); const mn = p.mn || 0, nx = MO.msNx(p), at = Math.floor(mn / MO.MSE) * MO.MSE, nl = (Math.floor(p.laps / MO.MSE) + 1) * MO.MSE;
  sh.body.innerHTML = `<div class="msX"><div class="msXh"><span>🏆 累積完成 <b>${mn}</b> 個</span><em>第 ${at + MO.MSE} 個再加 <b>$${n$(MO.MSB)}</b></em></div><div class="msXb">${Array.from({length: MO.MSE}, (_, j) => `<i class="${j < mn - at ? 'on' : ''}">${at + j + 1}</i>`).join('')}</div><small>還差 ${nx} 個。不用同一批都做完，累積到 3、6、9… 個都有大獎</small></div>
  <div class="msG">${L.map(m => { const K = MO.MSK[m.k]; return `<div class="msR ${m.ok ? 'ok' : ''}"><em>${m.k === 'play' ? MOD.EVN(g.o.map)[1] : K[0]}</em><div class="msN"><b>${MO.msNm(m.k)}</b><small>${K[3](m.t)}</small></div><div class="msV"><b>$${n$(m.v || MO.msV(m.k, m.n))}</b><small>${m.ok ? '✓ 已完成' : `${m.c}/${m.t}`}</small></div><i class="msB"><u style="width:${Math.round(100 * m.c / m.t)}%"></u></i></div>`; }).join('')}</div><div class="msT">${nl < g.o.lap ? `跑完第 ${nl} 圈會再新增三個任務，` : ''}沒做完的會留著，每個人的任務和獎金都一樣。</div>
  <div class="lbl">大家的進度</div><div class="msA">${g.P.map(q => `<div class="${q.out ? 'x' : ''}" style="--pc:${MO.PC[q.i]}">${chib(q.id, 'n')}<b>${esc(MO.cn(q.i))}</b><span>${Array.from({length: MO.MSE}, (_, j) => `<i class="${j < (q.mn || 0) % MO.MSE || (q.mn && q.mn % MO.MSE === 0) ? 'on' : ''}"></i>`).join('')}</span><small>${q.out ? '出局' : `累積 ${q.mn || 0} 個`}</small></div>`).join('')}</div>`; };
{ const dr = MO.draw; MO.draw = function () { const r = dr.apply(this, arguments); try { MO.msPip(); } catch (e) {} return r; };
  const ck = MO.click; MO.click = e => { const b = e.target.closest('[data-m]'); if (b && b.dataset.m === 'ms') return MO.msSheet(); return ck(e); };
  const ru = MO.rules; MO.rules = function () { const r = ru.apply(this, arguments), sh = sheets[sheets.length - 1], g = MO.g; if (sh && sh.body && g && g.o) { const [nm, ic] = MOD.EVN(g.o.map), ev = g.T.some(x => x.t === 'ev'); sh.body.append(el(`<div><div class="h3">特色小遊戲和任務</div><ol class="ptR">${ev ? `<li>${ic} ${nm}：不管誰停在這格，還在場上的人馬上同場比賽同一關，前三回合是正常節奏，之後會變難。先比分數，都完成就比誰快。獎金照第幾圈倍增：第 1 圈第一名 $8,000、最後一名 $4,000，每多一圈多一倍，最多 $50,000。一整圈都沒有人停到，等最後一位走完那一圈就自動辦一次</li>` : ''}<li>🎯 任務：每個人的任務和獎金都一樣，每個至少 $15,000，越後面的批次和圈數越高，最多 $50,000。每跑完 3 圈再新增三個，沒做完的會留著；累積完成 3、6、9… 個，每次再加 $50,000</li></ol></div>`)); } return r; }; }
