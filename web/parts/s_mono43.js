/* ============================================================
   環遊地王 v3.11：擲骰倒數
   每次 30 秒，最後 10 秒震動越來越急；看地產、別人的資產、紀錄這些資訊時先暫停，
   一回合總共可以暫停 15 秒，所以一個人一回合最多 45 秒。用完道具接著原本的秒數，不會重新算
   ============================================================ */
MO.CD = {roll: 30, hold: 15, cap: 45};
MO.cdPill = (t, hot) => { let e = MO.cdE; if (!t) { if (e) e.remove(); MO.cdE = null; return; } if (!e) { e = MO.cdE = el('<div class="moPz" role="status"></div>'); document.body.append(e); } if (e.dataset.t !== t) { e.dataset.t = t; e.textContent = t; } e.classList.toggle('hot', !!hot); };
MO.autoRoll = q => { if (MO.rp) return; const g = MO.g, C = MO.CD, tk = (g.tk || 0) + '|' + q.p.i; let c = MO.cdS;
  if (!c || c.g !== g || c.tk !== tk) c = MO.cdS = {g, tk, used: 0, hold: C.hold, left: C.roll};
  else c.left = c.item ? Math.max(5, c.left) : Math.min(C.roll, Math.max(10, C.cap - c.used));
  c.item = 0; let last = performance.now(), nv = 0; const rs = q.res, end = () => { clearInterval(q.ti); MO.cdPill(''); }; q.res = v => { c.item = v && v.use ? 1 : 0; /* 暫停回來：至少還有 15 秒 */ if (v && v.pz) { c.left = Math.max(15, c.left); c.item = 1; } end(); rs(v); };
  const up = () => { q.left = Math.max(0, Math.ceil(c.left)); const b = MO.el && $('.moB .moR', MO.el); if (b) { if (b.dataset.cd !== q.left + '') b.dataset.cd = q.left; b.classList.toggle('hurry', c.left <= 10); } }; up();
  q.ti = setInterval(() => { const now = performance.now(), dt = Math.min(1, Math.max(0, (now - last) / 1000)); last = now; if (MO.rq !== q || !MO.el) return end(); if (MO.evOn || MO.afk || MPZ.hold()) return MO.cdPill('');
    const m = $('.moMenu', MO.el), see = sheets.some(s => s !== MO.me && !s.closed) || !!MO.lp || !!MO.sv || !!(m && !m.hidden), pz = see && c.hold > 0; c.used += dt; if (pz) c.hold = Math.max(0, c.hold - dt); else c.left -= dt; up();
    MO.cdPill(!see ? '' : pz ? `⏸ 倒數暫停，還能看 ${Math.ceil(c.hold)} 秒` : `⏱ 倒數中，剩 ${q.left} 秒`, see && !pz && c.left <= 10);
    if (!pz && c.left <= 10 && now >= nv) { const u = Math.max(0, c.left) / 10; nv = now + 100 + 600 * u; buzzAt = 0; buzz(Math.round(40 + 50 * (1 - u))); }
    if (c.left > 0) return; MO.rq = null; toast('⏱ 時間到，自動幫你擲骰'); sheets.filter(s => s !== MO.me && !s.closed).forEach(s => s.close && s.close()); q.res({aim: q.aim || 0, acc: q.aim ? .45 : 0}); }, 100); };
{ const ru = MO.rules; MO.rules = function () { const r = ru.apply(this, arguments), sh = sheets[sheets.length - 1]; if (sh && sh.body) sh.body.append(el(`<div><div class="h3">擲骰時間</div><ol class="ptR"><li>輪到你有 ${MO.CD.roll} 秒，時間到自動擲</li><li>看資料時會暫停，一回合最多 ${MO.CD.hold} 秒</li></ol></div>`)); return r; }; }
