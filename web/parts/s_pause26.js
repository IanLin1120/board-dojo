/* ============================================================
   環遊地王 v3.26：暫停
   每人一局一次，30 秒～2 分鐘（預設 1 分鐘），隨時可以回來。回來後銀行發補償給其他玩家，
   第一圈每人 $15,000，之後每多一圈多 $5,000，最多 $80,000。
   暫停本身只是大家的時間一起停住，不影響局面；真正會改變局面的只有「發補償」這一步：
     ・暫停的人正好輪到自己擲骰 → 當成他的一個選擇（pz）記下來，馬上發
     ・其他時候 → 約好在第幾回合開始時發（g.pzL），每一台手機、回放都在同一個時間點發，結果才會一樣
   ============================================================ */
MOD.PZ = {S: [30, 60, 90, 120], def: 60, lo: 15000, up: 5000, hi: 80000};
MOD.pzAmt = g => Math.min(MOD.PZ.hi, MOD.PZ.lo + MOD.PZ.up * MOD.top(g));
/* 房主補傳、紀錄裡帶的補償時間表：只收合理的格式 */
MOD.pzOk = L => Array.isArray(L) ? L.filter(x => Array.isArray(x) && Number.isInteger(x[0]) && x[0] > 0 && x[0] < 1e5 && Number.isInteger(x[1]) && x[1] >= 0 && x[1] < 4).slice(0, 8).map(x => [x[0], x[1]]) : [];
const MPZ = { A: {}, g: null, min: 0,
  on: () => { for (const i in MPZ.A) return true; return false; },
  hold: () => MPZ.on() && MPZ.g === MO.g && !!MO.el && !MO.rp && !MN.ff,
  has: i => MPZ.g === MO.g && !!MPZ.A[i],
  net: () => !!(MN.on && MO.g && MO.g.net),
  /* 現在按下去為什麼不行；可以的話回傳空字串 */
  why() { const g = MO.g, p = g && g.P[MO.mine()]; if (!g || g.over || !p || p.out) return '這一局已經結束了'; if (p.pzU || p.pzT) return '每人一局只能暫停一次，你已經用過了'; if (MPZ.on()) return '已經有人在暫停了'; if (MO.afk) return 'AI 代打中，先接手再暫停'; if (MN.ff) return '正在追上進度，等一下再按'; if (MO.rq && MO.rq.st === 'gauge') return '力度條正在跑，先停下來再暫停'; return ''; },
  ask() { const no = MPZ.why(); if (no) return toast(no, 2600); const g = MO.g, v = MOD.pzAmt(g), N = g.P.filter(q => !q.out && q.i !== MO.mine()).length; let s = MOD.PZ.def; const sh = sheet({title: '暫停一下'}), T = x => x < 60 ? `${x} 秒` : x % 60 ? `${Math.floor(x / 60)} 分 ${x % 60} 秒` : `${x / 60} 分鐘`;
    sh.body.innerHTML = `<div class="hldS"><p>想暫停多久？時間還沒到也可以隨時回來。</p><div class="hldT" role="radiogroup" aria-label="暫停時間">${MOD.PZ.S.map(x => `<button role="radio" data-s="${x}">${T(x)}</button>`).join('')}</div><div class="hldI"><span class="hldCo" aria-hidden="true"></span><div><b>回來後，其他 ${N} 位玩家每人得到 $${n$(v)}</b><small>由銀行發放，你不用付錢。圈數越後面補償越多，最多 $${n$(MOD.PZ.hi)}</small></div></div><button class="btn pri block hldGo">開始暫停</button><small class="hldN">每人一局只能暫停一次</small></div>`;
    const dr = () => $$('.hldT button', sh.body).forEach(b => { const y = +b.dataset.s === s; b.classList.toggle('on', y); b.setAttribute('aria-checked', y); }); dr();
    sh.body.onclick = e => { const b = e.target.closest('[data-s]'); if (b) { thud(10); s = +b.dataset.s; return dr(); } if (!e.target.closest('.hldGo')) return; sh.close(); const w = MPZ.why(); if (w) return toast(w, 2600); thud(24); MPZ.go(s); }; },
  go(s) { const g = MO.g, i = MO.mine(); MPZ.start(i, s, 1); if (MPZ.net()) MN.send({t: 'pu', i, s, k: g.tk || 0}); },
  start(i, s, me) { const g = MO.g; if (MPZ.g !== g) { MPZ.A = {}; MPZ.g = g; } g.P[i].pzT = 1; MPZ.A[i] = {i, s, t0: Date.now(), end: Date.now() + s * 1000, me: !!me, k: g.tk || 0}; MPZ.min = 0; MO.log(i, `${MO.cn(i)}暫停 ${s} 秒`); Sfx.play('card'); MPZ.draw(); MO.paPip(); clearInterval(MPZ.ti); MPZ.ti = setInterval(MPZ.tick, 200); },
  /* 有人回來了（或時間到） */
  stop(i) { if (!MPZ.A[i]) return; delete MPZ.A[i]; if (!MPZ.on()) { clearInterval(MPZ.ti); MPZ.ti = 0; } MPZ.draw(); MO.paPip(); if (MPZ.g === MO.g && MO.el) { Sfx.play('chi'); MO.banner(`▶️ ${esc(MO.cn(i))}回來了，繼續！`, 1800); } },
  clear() { MPZ.A = {}; MPZ.g = null; clearInterval(MPZ.ti); MPZ.ti = 0; const e = $('.hldO'); if (e) e.remove(); },
  tick() { const g = MO.g; if (MPZ.g !== g || !MO.el || g.over) return MPZ.clear(); const now = Date.now(); for (const k in MPZ.A) { const a = MPZ.A[k], l = a.end - now; if (a.me) { if (l <= 0) MPZ.back(a.i, l); } else if (MN.host && l < -5000) MPZ.fin(a.i); else if (l < -16000) MPZ.stop(a.i); } if (MPZ.on()) MPZ.draw(1); },
  back(i, l) { const a = MPZ.A[i], q = MO.rq; if (!a) return; if (MPZ.net() && !MN.host && l != null && l < -4000) { /* 手機睡著了、太晚回來：房主已經幫大家繼續了，跟房主對齊就好 */ MPZ.stop(i); MN.fr = 1; MN.send({t: 'mq'}); return; }
    if (q && q.p.i === i && q.st !== 'gauge' && !q.busy) { if (MPZ.net()) MN.send({t: 'pb', i, at: 0}); MPZ.stop(i); MO.rq = null; q.res({pz: 1}); } else MPZ.fin(i); },
  /* 不是輪到他擲骰：約在下一個回合開始時發。大家都停著，最快的那一台也還沒開始那一回合 */
  fin(i) { const a = MPZ.A[i], g = MO.g; if (!a) return; const at = Math.max(g.tk || 0, a.k) + 1; MPZ.book(i, at); if (MPZ.net()) MN.send({t: 'pb', i, at}); MPZ.stop(i); },
  book(i, at) { const g = MO.g, L = g.pzL || (g.pzL = []); if (!g.P[i].pzU && !L.some(x => x[1] === i)) L.push([at, i]); },
  msg(o) { const g = MO.g, i = o.i; if (!o.k1 || !g || !MN.st || !Number.isInteger(i) || !g.P[i]) return; const s = MN.S[i]; if (!s || s.kk) return; const his = s.u === o.u, hst = o.u === MN.hu;
    if (o.t === 'pu') { if (!his || !MOD.PZ.S.includes(o.s) || g.P[i].pzU || g.P[i].pzT || g.P[i].out || g.over) return; if (!MN.ff) { MPZ.start(i, o.s, 0); MPZ.A[i].k = Math.max(MPZ.A[i].k, Number.isInteger(o.k) && o.k < (g.tk || 0) + 9 ? o.k : 0); } else g.P[i].pzT = 1; MN.send({t: 'pk', i, k: g.tk || 0}); return; }
    if (o.t === 'pk') { const a = MPZ.A[i]; if (a && MN.S.some(x => x && x.u === o.u) && Number.isInteger(o.k) && o.k < (g.tk || 0) + 9) a.k = Math.max(a.k, o.k); return; }
    if (o.t === 'pb' && (his || hst)) { if (Number.isInteger(o.at) && o.at > 0 && !g.P[i].pzU && !(g.pzL || []).some(x => x[1] === i)) { const n = (g.tk || 0) + 1; /* 約好的那一回合我已經走過了：房主改成下一回合並請大家對齊；其他人請房主補傳 */ if (o.at >= n && o.at < n + 9) MPZ.book(i, o.at); else if (MN.host) { MPZ.book(i, n); MN.full(); } else { MN.fr = 1; MN.send({t: 'mq'}); } } MPZ.stop(i); } },
  /* 發補償：每一台手機都在同一個時間點跑 */
  async pay(i, q) { const g = MO.g, p = g && g.P[i]; if (!p || p.pzU) return; p.pzU = p.pzT = 1; const v = MOD.pzAmt(g), L = g.P.filter(x => !x.out && x !== p); L.forEach(x => { x.cash += v; MO.log(x.i, `${MO.cn(p.i)}暫停回來，${MO.cn(x.i)}拿到補償 $${n$(v)}`); }); if (q || !L.length) return; MO.banner(`🎁 謝謝大家等${p.i === MO.mine() ? '你' : esc(MO.cn(p.i))}！其他玩家每人得到 <b>$${n$(v)}</b>`, 2600); Sfx.play('coin'); thud(36); L.forEach((x, j) => setTimeout(() => MO.g === g && MO.el && MO.float(x.i, `+$${n$(v)}`, 'up'), 120 + j * 160)); MO.draw(); await MO.w(1900); },
  /* 畫面：暫停的人看到大卡片；其他人可以縮小，先看地圖 */
  draw(t) { let e = $('.hldO'); const ok = MPZ.hold(), K = Object.values(MPZ.A).sort((a, b) => b.me - a.me || a.end - b.end), a = K[0]; if (!ok || !a) { if (e) e.remove(); return; } const mm = a.me ? 0 : MPZ.min, key = [a.i, a.me, mm].join(), l = Math.max(0, Math.ceil((a.end - Date.now()) / 1000)), tm = `${Math.floor(l / 60)}:${String(l % 60).padStart(2, '0')}`;
    if (!e || e.dataset.k !== key || e.parentNode !== MO.el) { if (e) e.remove(); const nm = esc(MO.cn(a.i)), v = n$(MOD.pzAmt(MO.g)); e = el(mm ? `<div class="hldO min" data-k="${key}"><button data-pz="max"><i>${MO.IC.pause}</i><span>${nm}暫停中</span><b class="hldM"></b></button></div>`
        : `<div class="hldO" data-k="${key}" role="dialog" aria-label="暫停中"><div class="hldC"><div class="hldR"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="53"/><circle class="v" cx="60" cy="60" r="53" pathLength="100"/></svg><span class="hldA">${chib(MO.g.P[a.i].id, 'n')}</span></div><h3>${a.me ? '暫停中' : `${nm}暫停中`}</h3><div class="hldM" role="timer"></div><p>${a.me ? '時間到會自動繼續' : '回來後，其他玩家每人得到'}${a.me ? '' : `<b>$${v}</b>`}</p>${a.me ? '<button class="btn pri block" data-pz="back">我回來了</button>' : '<button class="btn block" data-pz="min">先看地圖</button>'}</div></div>`); MO.el.append(e); e.onclick = x => { const b = x.target.closest('[data-pz]'); x.stopPropagation(); if (!b) return; thud(14); const k = b.dataset.pz; if (k === 'back') return MPZ.back(a.i); MPZ.min = k === 'min' ? 1 : 0; MPZ.draw(); }; }
    const m = $('.hldM', e), c = $('.v', e); if (m.textContent !== tm) m.textContent = tm; if (c) c.style.strokeDashoffset = 100 * (1 - Math.max(0, Math.min(1, (a.end - Date.now()) / (a.s * 1000)))); e.classList.toggle('last', l <= 10); }
};
MO.IC.pause = '<svg class="moI2" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6.200" y="5" width="4.100" height="14" rx="1.700"/><rect x="13.700" y="5" width="4.100" height="14" rx="1.700"/></svg>';
/* 按鈕：直式在「任務」右邊；橫式在上方工具列，也是「任務」的右邊 */
MO.paPip = () => { const g = MO.g, e = MO.el; if (!g || !e) return; let b = $('.moPa', e); const ms = $('.moMs', e), p = g.P[MO.mine()]; if (!ms || MO.rp || g.over || !p || p.out) { if (b) b.remove(); return; } if (!b) b = el('<button class="moPa" data-m="pa"></button>'); if (ms.nextElementSibling !== b) ms.after(b); const ld = e.classList.contains('land'); b.classList.toggle('inH', ld); const u = !!(p.pzU || p.pzT), h = `${MO.IC.pause}<b>${u ? '已用過' : '暫停'}</b>`; if (b.dataset.h !== h) { b.dataset.h = h; b.innerHTML = h; b.classList.toggle('no', u); b.setAttribute('aria-label', u ? '暫停（這一局已經用過）' : '暫停'); } if (!ld && b.dataset.w !== ms.dataset.h) { const w = ms.offsetWidth; if (w) { b.dataset.w = ms.dataset.h; e.style.setProperty('--msw', w + 'px'); } } };
{ const mp = MO.msPip; MO.msPip = () => { mp(); try { MO.paPip(); } catch (e) {} };
  const ck = MO.click; MO.click = e => { const b = e.target.closest('[data-m]'); if (b && b.dataset.m === 'pa') return MPZ.ask(); return ck(e); };
  /* 時間停住：動畫之間的等待、擲骰、用道具都先等 */
  const w = MO.w; MO.w = async ms => { await w.call(MO, ms); if (!MPZ.hold()) return; while (MPZ.hold()) await new Promise(r => setTimeout(r, 100)); await w.call(MO, 0); };
  const no = () => MPZ.hold() && (toast('暫停中，等大家回來再繼續', 1600), true), rl = MO.roll; MO.roll = function () { return no() ? undefined : rl.apply(this, arguments); }; const ui = MO.useItem; MO.useItem = function () { return no() ? undefined : ui.apply(this, arguments); };
  /* 約好的補償 */
  const tu = MO.turn; MO.turn = async p => { const g = MO.g, L = g && !g.over && g.pzL || [], n = (g && g.tk || 0) + 1; for (const x of L) if (x[0] === n) await MPZ.pay(x[1]); if (g && g.over) return; return tu(p); };
  const en = MO.end; MO.end = function () { const g = MO.g; if (g && g.pzL) g.pzL.forEach(x => { if (x[0] > (g.tk || 0)) MPZ.pay(x[1], 1); }); MPZ.clear(); return en.apply(this, arguments); };
  const mt = MO.mount, cl = MO.close; MO.mount = g => { MPZ.clear(); if (g && !g.over) g.P.forEach(p => { /* 上次暫停到一半就關掉 App：還沒發補償的話還可以再用 */ if (p.pzT && !p.pzU && !(g.pzL || []).some(x => x[1] === p.i && x[0] > (g.tk || 0))) delete p.pzT; }); return mt(g); }; MO.close = function () { MPZ.clear(); return cl.apply(this, arguments); };
  const mg = MN.msg; MN.msg = o => { if (o && /^p[ukb]$/.test(o.t)) { if (o.to && o.to !== myUid()) return; return MPZ.msg(o); } return mg.call(MN, o); };
  const ru = MO.rules; MO.rules = function () { const r = ru.apply(this, arguments), sh = sheets[sheets.length - 1]; if (sh && sh.body) sh.body.append(el(`<div><div class="h3">暫停</div><ol class="ptR"><li>每人一局一次，30 秒到 2 分鐘，隨時可以回來</li><li>回來後其他玩家每人得到 $${n$(MOD.PZ.lo)}，每多一圈多 $${n$(MOD.PZ.up)}，最多 $${n$(MOD.PZ.hi)}，由銀行發放</li></ol></div>`)); return r; }; }
