/* ============================================================
   大富翁 v2.8：
   1. 每一個「要選擇的地方」都記下來 → 可以完整回放
   2. 線上對戰：每台手機用同一個亂數種子跑同一局，只互傳每個人的選擇 → 大家畫面同步
   3. 對局中聊天：打字、快捷短語、按住錄語音訊息
   ============================================================ */
/* 固定種子的亂數：存在 g.rs 裡，存檔、回放、線上都會一樣 */
MO.rnd = () => { const g = MO.g; if (!g || g.rs == null) return Math.random(); let t = g.rs = (g.rs + 0x6D2B79F5) | 0; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; };
{ const mk0 = MOD.make; MOD.make = (o, ids, R) => { const g = mk0(o, ids, R); g.ver = 5; g.rs = (Math.random() * 2147483647) | 0; g.dec = []; g.hs = g.P.map((p, i) => i === 0); return g; }; }
const MN = { on: false, host: false, R: null, code: '', S: [], Q: {}, W: null, quiet: 0, seen: {}, chat: [], sz: 4, o: null, tm: null, st: 0,
  me: () => myUid(),
  own: i => { const s = MN.S[i]; return s ? s.own || s.u : ''; },
  send(o) { if (MN.R) MN.R.send({u: myUid(), ...o}); },
  /* ---------- 連線 ---------- */
  link(code, host) { MN.leave(true); Object.assign(MN, {on: true, host, code, Q: {}, W: null, seen: {}, chat: [], st: 0}); const tk = MN.tk = {}; MN.R = Room(code, {up(v) { if (MN.tk !== tk) return; MN.up = v; if (v && !host) MN.hello(); MN.lob(); }, msg: o => { if (MN.tk === tk) MN.msg(o); }}); MN.tm = setInterval(MN.beat, 5000); },
  leave(q) { clearInterval(MN.tm); if (MN.R) { MN.send({t: 'mx'}); const r = MN.R; setTimeout(() => r.close(), 300); } MN.R = null; MN.tk = null; MN.on = false; MN.host = false; MN.S = []; MN.W = null; MN.st = 0; if (!q) MO.mine = () => 0; },
  hello() { MN.send({t: 'mj', n: nick(), c: MO.crew()[0], v: (S.moO || {}).veh || 'car'}); },
  beat() { if (!MN.on) return; const g = MO.g; MN.send({t: 'mh', n: g && MN.st ? g.dec.length : -1}); if (MN.host) { if (!MN.st) MN.say(); else MN.S.forEach((s, i) => { if (!s || !s.u || s.u === myUid() || s.own) return; if (Date.now() - (MN.seen[s.u] || 0) > 40000) { s.own = myUid(); MN.send({t: 'mo', i, own: myUid()}); toast(`📶 ${s.n} 斷線了，先由電腦代打`, 3000); } }); } },
  say() { MN.send({t: 'ml', S: MN.S, sz: MN.sz, o: MN.o}); MN.lob(); },
  msg(o) { if (o.to && o.to !== myUid()) return; MN.seen[o.u] = Date.now(); const g = MO.g;
    if (o.t === 'mc' || o.t === 'ma') return MN.hear(o);
    if (MN.host) { if (o.t === 'mj' && !MN.st) { let i = MN.S.findIndex(s => s && s.u === o.u); const nw = i < 0; if (i < 0) { i = MN.S.findIndex((s, k) => k < MN.sz && !s); if (i < 0) { if (MN.S.filter(Boolean).length < MN.sz) { MN.S.push(null); i = MN.S.length - 1; } else return MN.send({t: 'mf', to: o.u}); } } MN.S[i] = {u: o.u, n: SAFE.nm(o.n, o.u), c: o.c, v: o.v}; if (nw) { toast(`🙋 ${MN.S[i].n} 進房間了`); thud(20); } return MN.say(); }
      if (o.t === 'mj' && MN.st) { const i = MN.S.findIndex(s => s && s.u === o.u); if (i >= 0) MN.full(o.u); else MN.send({t: 'mf', to: o.u}); return; }
      if (o.t === 'mq') return MN.full(o.u);
      if (o.t === 'mb') { const i = MN.S.findIndex(s => s && s.u === o.u); if (i >= 0 && MN.S[i].own) { delete MN.S[i].own; MN.send({t: 'mo', i, own: ''}); toast(`📶 ${MN.S[i].n} 回來了`); } return; }
      if (o.t === 'mx' && !MN.st) { const i = MN.S.findIndex(s => s && s.u === o.u); if (i > 0) { MN.S[i] = null; MN.say(); } return; } }
    if (o.t === 'ml' && !MN.host) { MN.S = o.S; MN.sz = o.sz; MN.o = o.o; if (!MN.S.some(s => s && s.u === myUid()) && !MN.st) MN.hello(); return MN.lob(); }
    if (o.t === 'mf' && !MN.host) { toast('這個房間已經滿了', 3000); MN.leave(); return MN.lob(); }
    if (o.t === 'mg' && !MN.host) return MN.begin(o);
    if (o.t === 'mo') { if (MN.S[o.i]) { if (o.own) MN.S[o.i].own = o.own; else delete MN.S[o.i].own; } return; }
    if (o.t === 'md' && g && MN.st) { if (o.n >= g.dec.length && MN.Q[o.n] === undefined) MN.Q[o.n] = o.v; return; }
    if (o.t === 'mr' && g && MN.st && (MN.host || MN.own(o.p) === myUid())) { const v = g.dec[o.n] !== undefined ? g.dec[o.n] : MN.mv ? MN.mv[o.n] : undefined; if (v !== undefined) MN.send({t: 'md', n: o.n, v}); return; }
    if (o.t === 'mh' && !MN.host && MN.st && g && o.n > g.dec.length + 6 && !MN.W) { /* 我落後太多（可能斷線過）：請房主補 */ if (Date.now() - (MN.lq || 0) > 15000) { MN.lq = Date.now(); MN.send({t: 'mq'}); } }
    if (o.t === 'mx' && MN.st && !MN.host) { const i = MN.S.findIndex(s => s && s.u === o.u); if (i === 0) toast('房主離開了，房間關閉', 3000); }
  },
  /* 房主開局：把起始狀態和目前所有的選擇傳給大家（晚到、斷線回來的人會快轉追上） */
  full(to) { const g = MO.g; if (!g || !g.g0) return; MN.send({t: 'mg', to, g0: g.g0, dec: g.dec, S: MN.S}); },
  start() { const o = MN.o, ids = MO.ids(), used = []; MN.S = MN.S.slice(0, MN.sz); for (let i = 0; i < MN.sz; i++) { const s = MN.S[i]; if (s && s.c && CAST.some(x => x.id === s.c) && !used.includes(s.c)) used.push(s.c); else used.push(null); } const free = CAST.map(c => c.id).filter(c => !used.includes(c)).sort(() => Math.random() - .5); for (let i = 0; i < MN.sz; i++) if (!used[i]) used[i] = free.pop();
    const g = MOD.make({...o, np: MN.sz}, used, Math.random); g.o.dice = o.dice; g.o.catch = !!o.catch; g.o.lv = o.lv; g.hs = g.P.map((p, i) => !!(MN.S[i] && MN.S[i].u)); g.nn = g.P.map((p, i) => MN.S[i] && MN.S[i].u ? MN.S[i].n : ''); g.P.forEach((p, i) => { const s = MN.S[i]; if (s && s.u && MOD.VEH.some(v => v[0] === s.v)) p.veh = s.v; }); g.net = 1; g.g0 = JSON.stringify(g);
    MN.st = 1; if (MN.sh) { MN.sh.done = 1; MN.sh.close(); MN.sh = null; } MN.send({t: 'mg', g0: g.g0, dec: [], S: MN.S}); MO.mine = () => 0; MO.mount(g); },
  begin(o) { if (MN.st && MO.g && MO.g.g0 === o.g0 && o.dec.length <= MO.g.dec.length) return; const g = JSON.parse(o.g0); g.g0 = o.g0; MN.S = o.S; MN.st = 1; const me = MN.S.findIndex(s => s && s.u === myUid()); MO.mine = () => Math.max(0, me); MN.ff = o.dec.length ? o.dec.slice() : null; if (MN.sh) { MN.sh.done = 1; MN.sh.close(); MN.sh = null; } MN.Q = {}; MO.mount(g); if (MN.ff) toast('⏩ 追上目前的進度…', 2500); },
  /* ---------- 等別人的選擇 ---------- */
  get(i, p, auto) { return new Promise(res => { const w = MN.W = {i, p, t0: Date.now(), rq: 0}; MO.bar(); const chk = () => { if (MN.W !== w || !MO.el) return; const v = MN.Q[i]; if (v !== undefined) { MN.W = null; delete MN.Q[i]; MO.bar(); return res(v); } if (MN.own(p.i) === myUid()) { MN.W = null; MO.bar(); Promise.resolve(auto()).then(v => { MN.put(i, v); res(v); }); return; } if (Date.now() - w.t0 > 3500 && Date.now() - w.rq > 3000) { w.rq = Date.now(); MN.send({t: 'mr', n: i, p: p.i}); } setTimeout(chk, 250); }; chk(); }); },
  put(i, v) { MN.send({t: 'md', n: i, v}); },
  /* 自己的選擇有時間限制，時間到自動幫忙選 */
  timed(local, auto) { let to; const p = local(); to = setTimeout(() => { if (MO.rq) { const q = MO.rq; MO.rq = null; q.res({aim: 0, acc: 0}); } else { const t = sheets[sheets.length - 1]; if (t && t !== MO.me && t.close) t.close(); } toast('⏰ 時間到，幫你選好了'); }, MO.rq ? 60000 : MO.el && $('.mgO', MO.el) ? 62000 : 45000); return p.then(v => { clearTimeout(to); return v; }); },
  /* ---------- 大廳 ---------- */
  lobby(o) { MN.o = {...o}; const sh = MN.sh = sheet({title: '🌐 大富翁線上對戰', full: true, onClose() { if (!sh.done && !MN.st) MN.leave(); MN.sh = null; }}); MN.lob(); },
  lob() { const sh = MN.sh; if (!sh) return; const M = MMAP[(MN.o || {}).map] || MMAP.tw; if (!MN.on) { sh.body.innerHTML = `<div class="moQ">和朋友用房號一起玩，最多 4 個人，空位由電腦補。每個人的畫面都會同步，對局中可以打字聊天、傳語音訊息。</div><div class="lbl">開一個房間</div><div class="small muted hintL">地圖：${M.ic} ${M.n}・${MN.oT()}（在上一頁選好）</div><div class="lbl">房間人數</div><div class="seg moSz" data-k="sz">${[2, 3, 4].map(n => `<button data-sz="${n}" class="${MN.sz === n ? 'on' : ''}">${n} 人</button>`).join('')}</div><button class="btn pri block" data-mk style="margin-top:.6rem">🏠 開房間</button><div class="lbl" style="margin-top:1rem">加入朋友的房間</div><div class="moJn"><input id="mnC" maxlength="6" placeholder="輸入 6 碼房號" autocomplete="off"><button class="btn pri" data-jn>加入</button></div>`; }
    else { const me = myUid(), list = Array.from({length: MN.sz}, (_, i) => MN.S[i]); sh.body.innerHTML = `<div class="moRc"><small>房號</small><b>${MN.code}</b><button class="btn" data-qr>邀請朋友</button></div><div class="small muted hintL">${MN.up ? '已連上，把房號傳給朋友' : '連線中…'}・${M.ic} ${M.n}・${MN.oT()}</div>${MN.host ? `<div class="seg moBz" style="margin:.1rem 0 .6rem">${MOD.SZN.map(([v, n, t]) => `<button data-bz="${v}" class="${+(MN.o.bz || 28) === v ? 'on' : ''}"><b>${n}</b><small>${t}</small></button>`).join('')}</div>` : ''}<div class="moSe">${list.map((s, i) => `<div class="${s ? 'on' : ''}"><span>${s ? chib(s.c || 'man', 'n') : '🤖'}</span><b>${s ? esc(s.n) + (s.u === me ? '（你）' : '') + (i === 0 ? ' 👑' : '') : '空位（電腦補）'}</b><small>${s ? esc((CAST.find(x => x.id === s.c) || CAST[0]).n) + '・' + (MOD.vn(s.v) || [])[2] : ''}</small></div>`).join('')}</div><button class="btn block" data-wh style="margin:.1rem 0 .6rem">換我的角色</button>${MN.host ? `<button class="btn pri block" data-go ${MN.up ? '' : 'disabled'}>▶ 開始（${list.filter(Boolean).length} 人＋${list.filter(x => !x).length} 電腦）</button>` : '<div class="moQ">等房主按開始…</div>'}<button class="btn block" data-lv style="margin-top:.6rem">離開房間</button>`; }
    sh.body.onclick = async e => { const t = e.target; const bz = t.closest('[data-bz]'); if (bz) { MN.o.bz = +bz.dataset.bz; MN.o.lap = MOD.lapOf(MN.o.map, MN.o.bz); return MN.say(); }
      if (t.closest('[data-sz]')) { MN.sz = +t.closest('[data-sz]').dataset.sz; return MN.lob(); }
      if (t.closest('[data-mk]')) { try { const bi = await findBroker(), code = newCode(bi, 1); MN.link(code, true); MN.S = [{u: myUid(), n: nick(), c: MO.crew()[0], v: MN.o.veh}]; MN.lob(); } catch (x) { toast(x.message, 3000); } return; }
      if (t.closest('[data-jn]')) { const c = ($('#mnC', sh.body).value || '').trim().toUpperCase(); if (!/^[1-9][A-Z0-9]{5}$/.test(c)) return toast('房號是 6 碼'); MN.link(c, false); return MN.lob(); }
      if (t.closest('[data-qr]')) return MN.invite(); if (t.closest('[data-cp]')) { const s = `來玩棋樂無窮大富翁！房號 ${MN.code}`; try { await navigator.clipboard.writeText(s); toast('已複製'); } catch (x) { toast(s, 4000); } return; }
      if (t.closest('[data-wh]')) return MO.chPick(() => { const c = MO.crew()[0]; if (MN.host) { const m = MN.S.find(s => s && s.u === myUid()); if (m) m.c = c; MN.say(); MN.lob(); } else MN.hello(); });
      if (t.closest('[data-go]')) return MN.start();
      if (t.closest('[data-lv]')) { MN.leave(); return MN.lob(); } }; },
  /* ---------- 聊天 ---------- */
  QC: ['👋 大家好', '😂 哈哈哈', '😭 好慘', '💸 我沒錢了', '🏠 這塊是我的！', '🙏 放過我', '⏰ 快一點啦', '🔥 再來一局'],
  hear(o) { const i = MN.S.findIndex(s => s && s.u === o.u), nm = i >= 0 ? MN.S[i].n : '朋友'; const m = {i, n: nm, x: o.t === 'mc' ? String(o.x || '').slice(0, 80) : '', a: o.t === 'ma' ? o.a : '', d: o.d, at: Date.now()}; MN.chat.push(m); if (MN.chat.length > 60) MN.chat.shift(); buzz(25); if (m.a) MN.play(m.a); if (MO.el && i >= 0) MO.bubble(i, m.a ? `🎤 語音 ${m.d || ''} 秒` : m.x); else toast(`💬 ${nm}：${m.x || '🎤 語音'}`, 2500); MN.dot(1); if (MN.ch) MN.chatDraw(); },
  dot(v) { const b = MO.el && $('[data-m=chat]', MO.el); if (b) b.classList.toggle('dot', !!v); },
  post(x) { x = String(x || '').trim().slice(0, 80); if (!x) return; if (SAFE.bad && SAFE.bad(x)) return toast('換個說法吧'); MN.send({t: 'mc', x}); MN.chat.push({i: MO.mine(), n: '你', x, at: Date.now(), me: 1}); MO.bubble(MO.mine(), x); if (MN.ch) MN.chatDraw(); },
  chatOpen() { MN.dot(0); const sh = MN.ch = sheet({title: '💬 聊天', onClose() { MN.ch = null; MN.recStop(true); }}); MN.chatDraw(); sh.body.onclick = e => { const q = e.target.closest('[data-q]'); if (q) return MN.post(q.dataset.q); if (e.target.closest('[data-snd]')) { const i = $('#mnT', sh.body); MN.post(i.value); i.value = ''; i.focus(); } const pl = e.target.closest('[data-pl]'); if (pl) MN.play(MN.chat[+pl.dataset.pl].a); };
    const r = () => $('[data-rec]', sh.body); sh.body.addEventListener('pointerdown', e => { if (e.target.closest('[data-rec]')) { e.preventDefault(); MN.recGo(r()); } }); sh.body.addEventListener('pointerup', e => { if (MN.mr) MN.recStop(); }); sh.body.addEventListener('pointercancel', () => MN.recStop(true)); sh.body.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.id === 'mnT') { MN.post(e.target.value); e.target.value = ''; } }); },
  chatDraw() { const sh = MN.ch; if (!sh) return; const keep = $('#mnT', sh.body), v = keep ? keep.value : ''; sh.body.innerHTML = `<div class="moCh">${MN.chat.length ? MN.chat.map((m, k) => `<div class="${m.me ? 'me' : ''}" style="--pc:${MO.PC[m.i] || '#888'}"><b>${esc(m.n)}</b>${m.a ? `<button data-pl="${k}">▶ 語音 ${m.d || ''} 秒</button>` : `<span>${esc(m.x)}</span>`}</div>`).join('') : '<div class="small muted">還沒有人說話</div>'}</div><div class="qcG">${MN.QC.map(x => `<button class="btn" data-q="${esc(x)}">${x}</button>`).join('')}</div><div class="moJn"><input id="mnT" maxlength="80" placeholder="輸入訊息" value="${esc(v)}" autocomplete="off"><button class="btn pri" data-snd>送出</button></div><button class="btn block moRec" data-rec>🎤 按住說話（最多 8 秒）</button>`; const c = $('.moCh', sh.body); c.scrollTop = c.scrollHeight; },
  async recGo(b) { if (MN.mr) return; try { const st = await navigator.mediaDevices.getUserMedia({audio: {echoCancellation: true, noiseSuppression: true}}); const ty = ['audio/webm;codecs=opus', 'audio/ogg;codecs=opus', 'audio/mp4'].find(t => window.MediaRecorder && MediaRecorder.isTypeSupported(t)) || ''; const mr = MN.mr = new MediaRecorder(st, ty ? {mimeType: ty, audioBitsPerSecond: 16000} : {}), ch = []; mr.t0 = Date.now(); mr.ondataavailable = e => e.data.size && ch.push(e.data); mr.onstop = () => { st.getTracks().forEach(t => t.stop()); if (mr.cancel) return; const d = Math.round((Date.now() - mr.t0) / 100) / 10; if (d < .5) return toast('太短了'); const bl = new Blob(ch, {type: mr.mimeType}); const fr = new FileReader(); fr.onload = () => { const a = fr.result; if (a.length > 180000) return toast('太長了'); MN.send({t: 'ma', a, d}); MN.chat.push({i: MO.mine(), n: '你', a, d, at: Date.now(), me: 1}); MO.bubble(MO.mine(), `🎤 語音 ${d} 秒`); if (MN.ch) MN.chatDraw(); }; fr.readAsDataURL(bl); }; mr.start(); thud(20); if (b) { b.classList.add('on'); b.textContent = '🔴 錄音中…放開送出'; } MN.rt = setTimeout(() => MN.recStop(), 8000); } catch (e) { MN.mr = null; toast('沒辦法用麥克風：' + (e.message || '請允許麥克風權限'), 3500); } },
  recStop(cancel) { clearTimeout(MN.rt); const mr = MN.mr; if (!mr) return; MN.mr = null; mr.cancel = !!cancel; try { mr.stop(); } catch (e) {} const b = MN.ch && $('[data-rec]', MN.ch.body); if (b) { b.classList.remove('on'); b.textContent = '🎤 按住說話（最多 8 秒）'; } },
  play(a) { if (!a) return; try { const au = new Audio(a); au.play().catch(() => {}); } catch (e) {} }
};
/* ---------- 誰在做選擇、選擇怎麼來 ---------- */
MO.hum = p => { MO.who = p; const g = MO.g; return g && g.hs ? !!g.hs[p.i] : p.i === 0; };
MO.dec = async (local, auto) => { const g = MO.g, p = MO.who || g.P[g.turn], i = g.dec.length; let v;
  if (MO.rp) { v = MO.rp.d[i]; if (v === undefined) { MO.rpDone(); throw MO.STOP; } await MO.w(200); }
  else if (MN.ff && i < MN.ff.length) { v = MN.ff[i]; if (i === MN.ff.length - 1) { MN.ff = null; toast('✅ 已經追上了', 2000); MN.send({t: 'mb'}); } }
  else if (!MN.on || !g.net) v = MO.afk ? await auto() : await local();
  else if (MN.own(p.i) === myUid()) { v = MO.afk ? await auto() : await MN.timed(local, auto); MN.put(i, v); }
  else v = await MN.get(i, p, auto);
  if (v === undefined) v = null; g.dec.push(v); return v; };
MO.dq = (f, auto) => MN.quiet || !MO.g || !MO.g.dec ? f() : MO.dec(f, auto || (() => null));
{ const ch0 = MO.choose, pt0 = MO.pickTile, pf0 = MO.pickFoe;
  MO.choose = (t, h, L) => MO.dq(() => ch0(t, h, L), async () => (L.find(x => x[2] === 'pri') || L[0])[0]);
  MO.pickTile = (t, L, cx) => MO.dq(() => pt0(t, L, cx), async () => cx ? null : L[0]);
  MO.pickFoe = (t, p) => MN.quiet || !MO.g || !MO.g.dec ? pf0(t, p) : MO.dec(async () => { const q = await pf0(t, p); return q ? q.i : null; }, async () => { const L = MO.g.P.filter(q => !q.out && q !== p); return L.length ? L[0].i : null; }).then(i => i == null ? null : MO.g.P[i]); }
/* 輪到真人：擲骰或用道具都是一個選擇；用道具的結果所有人一起演 */
MO.ask = async p => { for (;;) { MO.who = p; const v = await MO.dec(() => new Promise(res => { const q = {p, aim: 0, st: 'idle', nd: MO.g.o.dice, res: v => { clearInterval(q.ti); res(Object.assign({nd: q.nd}, v)); }}; MO.rq = q; MO.draw(); MO.autoRoll(q); }), async () => { const a = MOD.aiAim(MO.g, p, 3, Math.random); return {aim: a, acc: a ? MOD.aiAcc(3, Math.random) : 0, nd: MO.g.o.dice}; }); MO.rq = null; MO.bar(); if (v && v.use) { await MO.apply(p, v.use, MN.de(v.T)); MO.draw(); if (p.out || p.skip || p.fx.end) return {end: 1}; continue; } return v || {aim: 0, acc: 0}; } };
MN.se = T => T == null ? null : typeof T === 'number' ? {n: T} : Array.isArray(T) ? {a: T.map(x => x.i)} : T.cash != null ? {p: T.i} : T.i != null ? {t: T.i} : null;
MN.de = T => { const g = MO.g; if (!T) return null; if (T.n != null) return T.n; if (T.a) return T.a.map(i => g.T[i]); if (T.p != null) return g.P[T.p]; if (T.t != null) return g.T[T.t]; return null; };
{ const ui0 = MO.useItem; MO.useItem = async (p, j) => { const q = MO.rq, k = p.items[j], I = MOD.it(k); if (!q || !I || I.tg === 'pas') return ui0(p, j); MN.quiet = 1; try { const y = await MO.choose(`${I.i} ${I.n}`, `${I.d}<br><small>成功率 ${Math.round(MO.okP(p, k) * 100)}%，失敗會退回一半的錢（$${n$(MOD.back(p, k, 1))}）</small>`, [['use', '使用', 'pri'], ['no', '先不要']]); if (y !== 'use') return; const T = await MO.target(p, I); if (T === undefined) return; if (MO.rq === q) { MO.rq = null; q.res({use: k, T: MN.se(T)}); } } finally { MN.quiet = 0; } }; }
/* 名字：線上用暱稱 */ { const cn0 = MO.cn; MO.cn = i => { const g = MO.g; return g && g.nn && g.nn[i] ? g.nn[i] : cn0(i); }; }
/* 等別人的時候，下方顯示在等誰 */ { const b0 = MO.bar; MO.bar = () => { b0(); const B = MO.el && $('.moB', MO.el); if (B && MN.W && !MO.rq) B.innerHTML = `<div class="moW">⏳ 等 ${esc(MO.cn(MN.W.p.i))} 決定…</div>`; }; }
/* 開局前記下起始狀態（回放、晚到的人追進度用） */ { const m0 = MO.mount; MO.mount = async g => { if (!g.dec) g.dec = []; if (g.rs == null) g.rs = (Math.random() * 2147483647) | 0; if (!g.hs) g.hs = g.P.map((p, i) => i === 0); if (!g.g0 && !g.started) g.g0 = JSON.stringify(g); await m0(g); if (MO.el) { const h = $('.moH', MO.el), lg = $('[data-m=log]', MO.el); if (g.net && h && lg && !$('[data-m=chat]', h)) { const c = el('<button class="ic" data-m="chat" aria-label="聊天">💬</button>'); lg.before(c); } if (MO.rp && h) $('.moT small', h) && h.classList.add('rp'); } }; }
{ const ck0 = MO.click; MO.click = e => { const b = e.target.closest('[data-m]'); if (b && b.dataset.m === 'chat') return MN.chatOpen(); if (b && b.dataset.m === 'rp') return MO.replay(MO.rpRec || MO.lastRec); return ck0(e); }; }
/* 存檔：線上和回放不存 */ { const sv0 = MO.save; MO.save = () => { if (MO.rp || (MO.g && MO.g.net)) return; return sv0(); }; }
/* 離開：線上的話也離開房間 */ { const lv0 = MO.leave; MO.leave = async () => { if (MO.rp && MO.g && !MO.g.over) { MO.rp = null; MO.g.over = {why: '回放'}; MO.close(); return; } await lv0(); if (!MO.el) { MO.rp = null; if (MN.on) MN.leave(); } }; const c0 = MO.click; }
/* 快轉追進度、回放時動畫加快 */ { const sp0 = MO.sp; MO.sp = () => MN.ff ? .04 : MO.rp ? sp0() * .75 : sp0(); }
/* ---------- 對局記錄與回放 ---------- */
Object.assign(MO, {
  async keep() { const g = MO.g; if (!g || !g.g0 || MO.rp || g.kept) return; g.kept = 1; const M = MOD.MAPS[g.o.map] || {}, rec = {id: g.t0 + '', at: Date.now(), map: g.o.map, t: `${M.ic || ''} ${M.n || ''}・${g.P.map((p, i) => MO.cn(i)).join('、')}`, w: g.over && g.over.why, ...MO.recX(g), g0: g.g0, dec: g.dec.slice()}; MO.lastRec = rec; try { const L = (await IDB.get('kv', 'mo:recs')) || []; L.unshift(rec); await IDB.put('kv', 'mo:recs', L.filter((r, i) => i < MO.KEEP || r.fav)); } catch (e) {} },
  KEEP: 30,
  /* 紀錄清單上要顯示的：我的名次、資產、圈數、是不是線上 */ recX(g) { try { const m = MO.mine(), W = g.P.map(p => p.out ? -1e9 : MOD.worth(g, p)); return {pl: W.filter(w => w > W[m]).length, as: Math.max(0, Math.round(MOD.worth(g, g.P[m]))), lap: g.o.lap, net: g.net ? 1 : 0}; } catch (e) { return {}; } },
  recs: () => REC.sheet('mo'),
  replay(rec) { if (!rec) return toast('沒有記錄'); const g = JSON.parse(rec.g0); g.g0 = rec.g0; g.dec = []; MO.rp = {d: rec.dec}; MO.rpRec = rec; MO.afk = 0; MO.mount(g).then(() => { MO.rp && MO.banner('🎬 回放中：照當時的每一個選擇重新演一次', 2600); }); },
  rpDone() { const r = MO.rp; MO.rp = null; MO.banner('🎬 回放到這裡結束（這一局當時還沒玩完）', 3000); }
});
{ const e0 = MO.end; MO.end = () => { const rp = !!MO.rp; if (!rp) MO.keep(); e0(); const stop = rp || (MO.g && MO.g.net); if (MO.rp) MO.rp = null; if (stop) { clearInterval(MO.nxI); const nx = MO.el && $('.moEnd .nxC', MO.el); if (nx) nx.remove(); } const c = MO.el && $('.moEnd .btnCol', MO.el); if (c && !$('[data-m=rp]', c)) { const b = el(`<button class="btn block" data-m="rp">🎬 ${rp ? '再看一次回放' : '回放這一局'}</button>`); c.insertBefore(b, c.children[1] || null); } if (MN.on && MO.g && MO.g.net) { const a = $('[data-m=again]', MO.el); if (a) a.remove(); } }; }
