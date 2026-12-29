/* ============================================================
   環遊地王 v3.6 規則：越玩越刺激（獎懲、過路費隨圈數放大）、每 4 圈一次世界末日、
   醫院獨立區塊、機會命運分散、道具屋重新洗牌、第 3 圈全員七折、關在裡面的人不會被外星人抓
   ============================================================ */
MOD.RV = 47;
{ const mk = MOD.make; MOD.make = (o, ids, R) => { const g = mk(o, ids, R); g.rv = MOD.RV; return g; }; }
/* 洗牌：用同一組亂數，每台手機結果一定一樣（原本用 sort 洗牌，不同瀏覽器會洗出不同結果，也洗得不均勻） */
MO.shuf = L => { const A = L.slice(); for (let i = A.length - 1; i > 0; i--) { const j = MO.rnd() * (i + 1) | 0, t = A[i]; A[i] = A[j]; A[j] = t; } return A; };
MOD.top = g => g && g.P ? Math.max(0, ...g.P.map(p => p.laps || 0)) : 0;
/* 金額倍率：第 1 圈 1 倍，之後每圈多約 16%；大家的錢越來越多，獎勵和懲罰也跟著變大 */
MOD.ESC = 1.16;
MOD.esc = g => Math.pow(MOD.ESC, Math.min(30, MOD.top(g)));
MOD.amt = (g, v) => { const x = v * MOD.esc(g), u = x >= 20000 ? 500 : x >= 4000 ? 100 : 50; return v >= 50 ? Math.max(10, Math.round(x / u) * u) : Math.round(x / 10) * 10; };
/* 過路費：第 4 圈起再往上加；起點薪水的成長放慢，錢才不會只進不出 */
MOD.RK = {r0: 4, r: 0, s: .7};
{ const rn = MOD.rent; MOD.rent = (g, x, payer) => { const r = rn(g, x, payer); if (!r || payer && MOD.rvOn(payer)) return r; return Math.round(r * (1 + Math.max(0, MOD.top(g) - MOD.RK.r0) * MOD.RK.r) / 10) * 10; }; }
{ const sl = MOD.salary; MOD.salary = (g, p, e) => Math.round(sl(g, p, e) * Math.pow(MOD.boost(g), MOD.RK.s - 1) / 10) * 10; }
/* ---------- 機會、命運：金額照圈數放大，卡片上直接寫這次的金額；後面幾圈多幾張大的 ---------- */
{ const A = MOD.amt, W = (g, v) => MOD.cardW ? MOD.cardW(g, v) : MOD.win(g, v), ea = (g, v) => Math.round(W(g, v) / Math.max(1, g.P.filter(q => !q.out).length - 1) / 10) * 10, own = (g, p) => g.T.filter(x => x.own === p.i).length, pct = (g, p, base, r) => Math.round(Math.max(A(g, base), p.cash * r * Math.min(1.8, 1 + MOD.top(g) * .05)) / 10) * 10, $ = v => '$' + n$(v), lv = (g, p) => g.T.filter(x => x.own === p.i).reduce((a, x) => a + (x.lv || 0), 0);
  MOD.CARDS = {ch: [
      {n: g => `中了統一發票二獎，得到 ${$(W(g, 2000))}`, g: 1, f: g => ({cash: W(g, 2000)})}, {n: '股票大賺一筆', g: 1, f: (g, p) => ({cash: Math.max(W(g, 1000), Math.min(50000, pct(g, p, 1000, .08)))})}, {n: '前進到起點', g: 1, f: () => ({to: 0})}, {n: '撿到一張道具', g: 1, f: () => ({item: 1})}, {n: g => `朋友還錢 ${$(W(g, 1200))}`, g: 1, f: g => ({cash: W(g, 1200)})}, {n: g => `大家請你喝飲料，每人給你 ${$(ea(g, 1200))}`, g: 1, f: g => ({each: ea(g, 1200)})}, {n: '前進 3 格', g: 1, f: () => ({step: 3})},
      {n: g => `直播爆紅，廠商贊助 ${$(W(g, 3500))}`, g: 1, lo: 6, f: g => ({cash: W(g, 3500)})}, {n: '每塊地都漲租，地越多收越多', g: 1, lo: 4, f: (g, p) => ({cash: W(g, 350 * own(g, p))})},
      {n: g => `超速罰款 ${$(A(g, 800))}`, g: 0, f: g => ({cash: -A(g, 800), pot: 1})}, {n: g => `手機摔壞了，換新的花 ${$(A(g, 1000))}`, g: 0, f: g => ({cash: -A(g, 1000)})}, {n: '後退 3 格', g: 0, f: () => ({step: -3})}, {n: g => `請大家喝飲料，每人 ${$(A(g, 300))}`, g: 0, f: g => ({each: -A(g, 300)})}, {n: '闖紅燈，進監獄', g: 0, f: () => ({jail: 1})}, {n: '錢包掉了，現金少了一截', g: 0, f: (g, p) => ({cash: -Math.min(p.cash * .3, pct(g, p, 500, .08))})},
      {n: '股市崩盤，現金大縮水', g: 0, lo: 6, f: (g, p) => ({cash: -pct(g, p, 1500, .18)})}],
    fa: [
      {n: g => `中了樂透頭彩 ${$(W(g, 5000))}`, g: 1, f: g => ({cash: W(g, 5000)})}, {n: '政府發紓困金，越窮領越多', g: 1, f: (g, p) => ({cash: W(g, MOD.poor(g, p) ? 6000 : 1500)})}, {n: '你的城市舉辦慶典，自選一塊地過路費兩倍三回合', g: 1, f: () => ({fest: 1})}, {n: '免費升級一塊地', g: 1, f: () => ({up: 1})}, {n: '飛到機場', g: 1, f: g => ({to: Math.max(0, g.T.findIndex(x => x.t === 'air'))})}, {n: g => `收到遺產 ${$(W(g, 3000))}`, g: 1, f: g => ({cash: W(g, 3000)})},
      {n: g => `房屋稅：每一級房子 ${$(A(g, 250))}`, g: 0, f: (g, p) => ({cash: -A(g, 250) * lv(g, p), pot: 1})}, {n: '食物中毒，送醫院', g: 0, f: () => ({hosp: 1})}, {n: '颱風，你的一塊地少一級', g: 0, f: () => ({down: 1})}, {n: '投資失利，現金縮水', g: 0, f: (g, p) => ({cash: -Math.min(p.cash * .4, pct(g, p, 1200, .15))})}, {n: g => `被詐騙集團騙走 ${$(A(g, 2000))}`, g: 0, f: g => ({cash: -A(g, 2000)})}, {n: g => `捐款做公益，給最窮的人 ${$(A(g, 1500))}`, g: 0, f: g => ({give: A(g, 1500)})},
      {n: g => `金融海嘯，賠掉 ${$(A(g, 4000))}`, g: 0, lo: 7, f: g => ({cash: -A(g, 4000), pot: 1})}]};
  const dr = MOD.draw; MOD.draw = (g, p, k, R) => { const all = MOD.CARDS[k], t = MOD.top(g) + 1; MOD.CARDS[k] = all.filter(c => !c.lo || t >= c.lo); let c; try { c = dr(g, p, k, R); } finally { MOD.CARDS[k] = all; } return {...c, n: typeof c.n === 'function' ? c.n(g) : c.n}; }; }
/* ---------- 棋盤：醫院變成「醫院門口」，本館獨立在圈內；機會、命運、道具屋平均散開，不再擠在一起 ---------- */
Object.assign(MOD.NAME, {hx: '醫院門口'}); Object.assign(MOD.ICON, {hx: '🏥'});
MOD.spread = P => { const N = P.length, kind = x => x.t === 'ch' || x.t === 'fa' ? 'c' : x.t === 'shop' ? 's' : '', cd = (a, b) => { const d = Math.abs(a - b); return Math.min(d, N - d); };
  for (const [K, want] of [['c', 0], ['s', 0]]) { const n = P.filter(x => kind(x) === K).length; if (n < 2) continue; const ideal = Math.max(2, Math.floor(N / n) - 1); for (let it = 0; it < 60; it++) { const at = P.map((x, i) => kind(x) === K ? i : -1).filter(i => i >= 0); let bi = -1, bd = 1e9; at.forEach(i => { const d = Math.min(...at.filter(j => j !== i).map(j => cd(i, j))); if (d < bd) { bd = d; bi = i; } }); if (bd >= ideal) break; const rest = at.filter(j => j !== bi); let to = -1, td = bd; P.forEach((x, i) => { if (x.t !== 'prop') return; const d = Math.min(...rest.map(j => cd(i, j))); if (d > td) { td = d; to = i; } }); if (to < 0) break; const sw = ['t', 'n', 'e', 'price', 'g', 'own', 'lv'], a = P[bi], b = P[to]; sw.forEach(k => { const v = a[k]; if (b[k] === undefined) delete a[k]; else a[k] = b[k]; if (v === undefined) delete b[k]; else b[k] = v; }); } }
  return P; };
{ const bd = MOD.board; MOD.board = mk => { const P = MOD.spread(bd(mk).map(x => x.t === 'hosp' ? {...x, t: 'hx', n: '醫院門口', e: '🏥'} : x));
    /* 重新照路線順序編組、排價錢 */ const Q = P.filter(x => x.t === 'prop'), np = Q.length, pr = Q.map(x => x.price).sort((a, b) => a - b), ng = Math.min(8, Math.max(5, Math.round(np / 3.4))), GS = Array.from({length: ng}, (_, j) => Math.floor(np / ng) + (j >= ng - np % ng ? 1 : 0)); let g = 0, c = 0; Q.forEach((x, k) => { x.price = pr[k]; x.g = g; if (++c >= GS[g]) { g++; c = 0; } }); return P; }; }
MO.cellP = c => { const L = MO.L; return c === 'hosp' && L.Q ? [L.Q, L.Qr] : [L.J, L.Jr]; };
/* 舊的存檔：醫院格改成醫院門口 */
{ const m0 = MO.mount; MO.mount = async g => { if (g && g.T && !(g.rv >= 36)) { g.T.forEach(x => { if (x.t === 'hosp') Object.assign(x, {t: 'hx', n: '醫院門口', e: '🏥'}); }); if (!MO.rp && !g.net) g.rv = MOD.RV; } return m0(g); }; }
/* 舊版規則錄的對局，照新規則重播會走樣，先提醒 */
{ const rp = MO.replay; MO.replay = rec => { let v = 0; try { v = JSON.parse(rec.g0).rv || 0; } catch (e) {} if (rec && v !== MOD.RV) return toast('規則更新過，這一局不能回放', 4000); return rp(rec); }; }
/* 線上：兩邊的規則版本要一樣，不然會各走各的 */
{ const bg = MN.begin; MN.begin = o => { let v = 0; try { v = JSON.parse(o.g0).rv || 0; } catch (e) {} if (v !== MOD.RV) { MN.leave(); if (MN.sh) MN.lob(); return toast('⚠️ 你和房主的 App 版本不同，請都更新到最新版再一起玩', 5000); } return bg(o); }; }
/* ---------- 道具：記下買的時候花多少，失敗退那個價錢的一半（打折買的不會退超過） ---------- */
MOD.back = (p, k, peek) => { const I = MOD.it(k), L = p && p.paid && p.paid[k], v = L && L.length ? (peek ? L[0] : L.shift()) : I.p; return Math.round(v / 2 / 10) * 10; };
MOD.paid = (p, k, v) => { p.paid = p.paid || {}; (p.paid[k] = p.paid[k] || []).push(v); };
/* 道具屋：每次踩到都重新洗牌，八張裡盡量不出上次看過的；sale＝第 3 圈的全員特賣（七折，但高級道具比較少） */
MOD.stock = (g, p, sale) => { const W = I => (I.rare ? 1 : 1) * (sale && I.p >= 2500 ? .3 : 1) * ((p.seen || []).includes(I.id) ? .18 : 1), pool = MOD.IT.slice(), L = [], rare = MO.shuf(MOD.IT2).filter(I => MO.rnd() < MOD.offer(g, p, I) * (sale ? .25 : 1)).slice(0, 2).map(I => ({...I, p: MOD.oprice(g, p, I), rare: 1}));
  while (L.length < 8 - rare.length && pool.length) { const w = pool.map(W), t = w.reduce((a, b) => a + b, 0); let r = MO.rnd() * t, j = 0; while (j < pool.length - 1 && (r -= w[j]) > 0) j++; L.push(pool.splice(j, 1)[0]); }
  const R = MO.shuf(L.concat(rare)); p.seen = R.map(I => I.id); return R.map(I => ({...I})); };
MO.shop = async (p, sale) => { const g = MO.g; if (p.items.length >= 3) { if (!sale) { MO.banner('🛍️ 道具欄滿了（最多三張）'); await MO.w(800); } return; }
  const L = MOD.stock(g, p, sale), pr = I => Math.round(I.p * (p.id === 'mi' ? MOD.skP.mi : 1) * (sale ? .7 : 1) / 50) * 50, buy = async I => { const v = pr(I); await MO.pay(p, v, null); if (p.out) return; p.items.push(I.id); MOD.paid(p, I.id, v); MO.invest(p, v); if (p.id === 'mi') MO.skFx(p); };
  if (!MO.hum(p)) { const lv = p.bt ? 3 : g.o.lv, k = MOD.keep(g, p, lv), C = L.filter(I => p.cash - pr(I) > k * (sale ? 1.4 : 2)).sort((a, b) => b.p * b.ok - a.p * a.ok); if (C.length && MO.rnd() < (sale ? .95 : lv > 2 ? .9 : .65)) { const I = C[lv > 1 ? 0 : C.length - 1]; await buy(I); MO.banner(`🛍️ ${esc(MO.cn(p.i))}買了「${I.i} ${I.n}」`); MO.log(p.i, `${MO.cn(p.i)}買了道具「${I.n}」${sale ? '（七折）' : ''}`); } else if (!sale) MO.banner(`🛍️ ${esc(MO.cn(p.i))}逛了一下道具屋`); MO.draw(); return MO.w(sale ? 600 : 900); }
  /* 滿版、永遠在最上層。買東西要按價錢，買完不會關；只有按右上角的 X 才離開 */ let SH = null, rs = null; const say = v => { const r = rs; rs = null; if (r) r(v); }, draw = () => MO.shopUI(SH, {p, L, pr, sale, say}), pick = () => new Promise(res => { rs = res; if (!SH) { SH = sheet({hold: 1, full: true, title: sale ? '🎊 全員特賣 7 折' : '🛍️ 道具屋', onClose() { say(null); }}); SH.el.classList.add('fs'); } else if (SH.closed) return say(null); draw(); });
  try { for (;;) { if (p.items.length >= 3 || p.out) break; MO.who = p; const a = await MO.dq(pick, () => -1), I = a == null || a < 0 ? null : L[a]; if (!I || I.sold || p.cash < pr(I)) { if (SH) SH.close(); return; } await buy(I); I.sold = 1; Sfx.play('chi'); thud(24); MO.log(p.i, `${MO.cn(p.i)}買了道具「${I.n}」${sale ? '（七折）' : ''}`); MO.draw(); }
    /* 拿滿三張：畫面還是留著，等他按 X（線上對戰最多等 15 秒，不讓別人空等） */ if (SH && !SH.closed && !p.out) await new Promise(res => { rs = res; draw(); if (MN.on) setTimeout(() => say(null), 15000); }); } finally { rs = null; if (SH) SH.close(); } };
MO.shopUI = (sh, {p, L, pr, sale, say}) => { const full = p.items.length >= 3, top = sh.body.scrollTop, n = MO.shopN = (sh.n0 === undefined ? p.items.length : sh.n0); sh.n0 = p.items.length;
  sh.body.innerHTML = `<div class="spTop"><div class="spCash"><small>現金</small><b data-fit="1">$${n$(p.cash)}</b></div><div class="spBag"><small>${full ? '道具滿了' : `帶著 ${p.items.length}／3`}</small><div>${[0, 1, 2].map(k => { const I = p.items[k] && MOD.it(p.items[k]); return `<i class="${I ? 'on' : ''}${I && k >= n ? ' nw' : ''}" title="${I ? I.n : ''}">${I ? I.i : ''}</i>`; }).join('')}</div></div></div>${sale ? '<div class="moQ">每個人都能買，全部打七折。高級道具比較少出現。</div>' : ''}<div class="moSp">${L.map((I, j) => { const v = pr(I), poor = p.cash < v; return `<div class="${I.rare ? 'rare' : ''}${I.sold ? ' sold' : ''}"><i>${I.i}</i>${I.rare ? '<q>稀有</q>' : ''}<b>${I.n}</b><small>${I.d}</small><em>成功率 ${Math.round(MO.okP(p, I.id) * 100)}%</em><button data-b="${j}" ${poor || I.sold || full ? 'disabled' : ''} aria-label="買${I.n}">${I.sold ? '✓ 已買' : (v < I.p ? `<s>$${n$(I.p)}</s>` : '') + '$' + n$(v)}</button></div>`; }).join('')}</div><div class="small muted spN">使用失敗會退回買價的一半。${p.id === 'mi' ? `糯米撒嬌，再打 ${Math.round(MOD.skP.mi * 100) / 10} 折。` : ''}按右上角的 X 離開。</div>`;
  sh.body.scrollTop = top; sh.body.onclick = e => { const b = e.target.closest('[data-b]'); if (b && !b.disabled) say(+b.dataset.b); }; };
/* 第 3 圈：不管站在哪裡，每個人都能買一輪（七折） */
MO.saleDay = async () => { const g = MO.g; g.sale = 1; Sfx.play('combo'); MO.flash('#ffd27a'); MO.banner('🎊 第 3 圈全員特賣！道具七折，每個人都能買', 2800); MO.log(-1, '第 3 圈全員特賣，道具七折'); MO.evOn = 1; await MO.w(1300); try { const N = g.P.length; for (let d = 1; d <= N; d++) { const p = g.P[(g.turn + d) % N]; if (p.out) continue; if (p.items.length >= 3) { MO.banner(`🎒 ${esc(MO.cn(p.i))}的道具欄滿了，這次不用買`, 1200); await MO.w(500); continue; } await MO.shop(p, 1); } } finally { MO.evOn = 0; } MO.draw(); };
/* ---------- 世界末日：每 4 圈隨機挑一圈；最後一次最慢在倒數第 3 圈；兩次至少隔 2 圈 ---------- */
/* 前五圈不會有世界末日；10 圈以內的短局不受這個限制，第 3 圈起就可能發生 */
MOD.dm0 = g => g.o.lap > 10 ? 6 : 3;
MOD.dmPlan = g => { if (g.dm && g.dm.L) return; const last = g.o.lap - 2, L = [], cur = MOD.top(g) + 1, s0 = MOD.dm0(g); let prev = -9; for (let a = s0; a <= last; a += 4) { const lo = Math.max(a, prev + 2), hi = Math.min(a + 3, last); if (lo > hi) continue; const v = lo + (MO.rnd() * (hi - lo + 1) | 0); L.push(v); prev = v; } g.dm = {n: g.dm && g.dm.n || 0, L: L.filter(v => v >= cur)}; };
MOD.dmGo = (g, top) => { const D = g.dm, now = top + 1; if (!D || !D.L.length) return MO.dmF ? (MO.dmF = 0, true) : false; const at = D.L[0]; if (now < at) return false; if (now === at && at < g.o.lap - 2 && MO.rnd() > .3) return false; while (D.L.length && D.L[0] <= now) D.L.shift(); return true; };
/* ---------- 關在監獄、醫院、飛碟裡的人不會再被外星人抓、也不會出車禍 ---------- */
MOD.roam = p => !!p && !p.out && !p.cell && !(p.skip > 0);
{ const ds = MO.disaster; MO.disaster = async (k, T) => { if (/^(ufo|crash)$/.test(k) && !MOD.roam(T)) { const A = MO.g.P.filter(MOD.roam); if (!A.length) return; T = A[MO.rnd() * A.length | 0]; } return ds(k, T); }; }
{ const tu = MO.turn; MO.turn = async p => { await tu(p); const g = MO.g; if (!g || g.over) return; if (!g.sale && MOD.top(g) >= 2) await MO.saleDay(); }; }
/* 格數、道具屋數（開局畫面用，算過就記著） */
MOD.blen = (k, sh) => { const C = MOD.bl0 = MOD.bl0 || {}; if (!C[k]) { const P = MOD.board(k); C[k] = [P.length, P.filter(x => x.t === 'shop').length]; } return C[k][sh ? 1 : 0]; };
