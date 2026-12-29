/* ============================================================
   v3.36：畫面幀率，偵測這台手機最高能跑多少（120、144、165…），玩到一半隨時可以改
   環遊地王放在「視角與畫質」，牌桌放在右上角「⋯」，設定頁也有同一份
   ・Android 的 App：請手機把螢幕切到對應的更新率，畫面和螢幕才會對得剛剛好
   ・網頁、iPhone 或手機不肯切的時候：每隔固定幾格畫一次，間隔一樣長，不會忽快忽慢
   每台手機不一樣，所以選的數字只存在這台手機，不會跟著備份帶到別台
   自動時照 v3.34 的做法（跟著螢幕，跑不動就固定成一半）；自己選的就一直用那個，不會被改掉
   ============================================================ */
const FPS = {
  n: 0, c: 0, ct: 0, hz: 0, hn: 0, v: 0, top: 0,
  load() { try { const j = JSON.parse(localStorage.getItem('bd.fps') || '{}'); FPS.v = +j.v || 0; FPS.top = +j.top || 0; } catch (e) {} }, keep() { try { localStorage.setItem('bd.fps', JSON.stringify({v: FPS.v, top: FPS.top})); } catch (e) {} },
  want: () => FPS.v,
  /* 隔幾格畫一次：ms 是螢幕一格多久 */ step(ms) { return FPS.v ? Math.max(1, Math.round(1000 / ms / FPS.v - .1)) : 0; },
  /* 螢幕實際每秒更新幾次：常見的數字取整 */ round: h => [30, 48, 60, 72, 75, 90, 100, 120, 144, 165, 185, 200, 240].reduce((a, b) => Math.abs(b - h) < Math.abs(a - h) ? b : a),
  modes() { if (FPS.md) return FPS.md; let L = null; try { L = IS_APP && NB.rates ? JSON.parse(NB.rates()) : null; } catch (e) {} return FPS.md = Array.isArray(L) && L.length ? L.map(Math.round) : []; },
  /* 這台手機最高多少：手機自己說的，和實際量到的，取比較大的 */ max: () => Math.max(...FPS.modes(), FPS.top, FPS.hz, 0) || 60,
  max0: () => Math.max(...FPS.modes(), FPS.top, 0),
  /* 可以選的：手機支援的全部更新率，加上 30 和 60；網頁不知道支援哪些，用最高的除以整數 */
  list() { const M = FPS.max(), m = FPS.modes().filter(x => x >= 58); let L = m.length ? [30, 60, ...m, M] : [M, ...[2, 3, 4, 5, 6].map(k => Math.round(M / k))].filter(x => x >= 28); L = [...new Set(L)].filter(x => x <= M).sort((a, b) => a - b); /* 最多五個，一排放得下、一樣寬 */ for (const x of [40, 72, 90, 100, 36, 48, 144, 120]) if (L.length > 5 && x !== M) L = L.filter(y => y !== x); return L.length > 5 ? [...L.slice(0, 2), ...L.slice(-3)] : L; },
  /* 現在的設定對應到哪一顆按鈕（換手機後原本的數字可能沒有） */ cur(L) { const w = FPS.want(); return w ? L.reduce((a, b) => Math.abs(b - w) < Math.abs(a - w) ? b : a) : 0; },
  tx(v, L) { const M = FPS.max(); return !v ? `跟著手機的最高更新率（${M}）；跑不動時會自動固定在一半，整局維持一樣` : v >= M && v > 60 ? '這台手機的最高，最滑順，也最耗電、手機會比較熱。如果忽快忽慢，選低一級反而更順' : v > 60 ? '比 60 更滑，耗電多一點' : v === 60 ? '一般遊戲的標準，穩定又不太耗電。選更高會頓的話用這個' : v > 30 ? '比 30 滑一點，還是很省電' : '最省電、手機最不燙，動作看起來比較沒那麼滑'; },
  /* 手機的系統設定或省電模式把螢幕壓低了 */ nat: () => { try { return IS_APP && NB.hz ? Math.round(NB.hz()) : 0; } catch (e) { return 0; } },
  low: () => FPS.nat() && FPS.on3d() && FPS.hn >= 4 && FPS.hz < Math.min(FPS.v || 999, FPS.max()) * .85 ? `手機現在只給 ${FPS.hz} Hz。請到手機設定的「螢幕更新率」選「高」，並關掉省電模式` : '',
  body() { const L = FPS.list(), v = FPS.cur(L), O = [0, ...L]; return `<div class="fpsH">偵測到這台${IS_APP || matchMedia('(pointer:coarse)').matches ? '手機' : '螢幕'}最高 <b>${FPS.max()}</b> Hz</div><div class="seg" style="grid-template-columns:repeat(${O.length},minmax(0,1fr))" role="group" aria-label="畫面幀率">${O.map(x => `<button data-fps="${x}" class="${v === x ? 'on' : ''}" aria-pressed="${v === x}">${x || '自動'}</button>`).join('')}</div><div class="small muted hintL">${FPS.tx(v, L)}</div><div class="fpsL" data-fpsl ${FPS.low() ? '' : 'hidden'}>${FPS.low()}</div><div class="fpsR"><span data-fpsn>${FPS.live()}</span><button class="sw2 ${S.fpsOn ? 'on' : ''}" data-fps="show" role="switch" aria-checked="${!!S.fpsOn}" aria-label="玩的時候顯示幀率"></button></div>`; },
  html: () => { FPS.watch(); return `<div class="fpsB">${FPS.body()}</div>`; },
  on3d: () => performance.now() - (FPS.lt || 0) < 700,
  live() { return `<b>玩的時候顯示幀率</b><small>${FPS.on3d() ? `現在每秒 ${FPS.n} 格` : '開著 3D 遊戲時會顯示實際的數字'}${FPS.hz ? `・螢幕 ${FPS.hz} Hz` : ''}</small>`; },
  sync() { $$('.fpsB').forEach(e => { e.innerHTML = FPS.body(); }); FPS.badge(); },
  set(v) { FPS.v = v; FPS.keep(); FPS.hz = FPS.hn = 0; FPS.apply(); /* 重新量，不要用切換前的數字 */ for (const Z of [MO.Z, T3.R]) if (Z && Z.pc) { const P = Z.pc; P.H = null; P.n = P.s = P.gd = P.bw = 0; if (!v) P.dv = (S.gdv || {})[Z.dk || Z.qk] === 2 ? 2 : 1; } FPS.sync(); },
  apply() { try { if (IS_APP && NB.fps) NB.fps(FPS.want()); } catch (e) {} },
  /* 畫了一格 */ hit(now) { FPS.c++; FPS.lt = now; const d = now - FPS.ct; if (d > 1500) { FPS.ct = now; FPS.c = 0; } else if (d >= 500) { FPS.n = Math.round(FPS.c * 1000 / d); FPS.ct = now; FPS.c = 0; if (S.fpsOn) FPS.badge(); } },
  badge() { const h = (MO.el && MO.el.isConnected && MO.el) || (PT.el && PT.el.isConnected && PT.el.classList.contains('d3') && PT.el) || null; let e = FPS.be; if (!S.fpsOn || !h) { if (e) { e.remove(); FPS.be = null; } return; } if (!e || e.parentNode !== h) { if (e) e.remove(); e = FPS.be = el('<div class="fpsT" aria-hidden="true"><b></b><small>幀</small></div>'); h.append(e); } e.firstChild.textContent = FPS.n; },
  /* 設定畫面開著時：量螢幕更新率、更新實際數字 */
  watch() { if (FPS.w) return; FPS.w = 1; const D = []; let l = 0, t0 = performance.now(), seen = 0; const f = now => { const A = $$('.fpsB').filter(e => e.offsetWidth); if (A.length) seen = now; else if (now - Math.max(seen, t0) > 3000) { FPS.w = 0; return; } requestAnimationFrame(f); if (l && now - l > 2 && now - l < 60) D.push(now - l); l = now; if (now - t0 < 600 || D.length < 12) return; t0 = now; D.sort((a, b) => a - b); const h = FPS.nat() || FPS.round(1000 / D[D.length >> 2]), same = h === FPS.hz; D.length = 0; FPS.hz = h; FPS.hn++; if (same && h > FPS.max0()) { FPS.top = h; FPS.keep(); FPS.sync(); return; } A.forEach(e => { const q = $('[data-fpsn]', e), w = $('[data-fpsl]', e), t = FPS.low(); if (q) q.innerHTML = FPS.live(); if (w && w.textContent !== t) { w.textContent = t; w.hidden = !t; } }); }; requestAnimationFrame(f); },
  sheet() { FPS.hn = 0; const sh = sheet({title: '🎞️ 畫面幀率'}); sh.body.innerHTML = `<div class="moHd"><div class="lbl">每秒畫幾格</div>${FPS.html()}</div>`; return sh; }
};
FPS.load();
document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-fps]'); if (!b) return; e.stopPropagation(); e.preventDefault(); thud(12); if (b.dataset.fps === 'show') { S.fpsOn = !S.fpsOn; saveS(); FPS.sync(); } else FPS.set(+b.dataset.fps); }, true);
MO.IC.fps = '<svg class="moI2" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><g class="f" stroke="none"><path d="M3.500 16.500a8.500 8.500 0 1 1 17 0z"/></g><path d="M5 18.500a8.500 8.500 0 1 1 14 0"/><path d="m12 14.500 4-4.500"/><circle cx="12" cy="14.500" r="1.200"/></svg>';
/* 環遊地王：視角與畫質裡，排在清晰度下面 */
{ const cs = MO.camSet; MO.camSet = () => { cs(); const sh = sheets[sheets.length - 1], b = sh && sh.body && $('.moCam', sh.body); if (!b) return; const w = el(`<div class="moHd"><div class="lbl">畫面幀率（每秒畫幾格）</div>${FPS.html()}</div>`), a = $('.moHd', b); if (a) a.after(w); else b.prepend(w); }; }
/* 牌桌：右上角「⋯」 */
{ const mh = PT.menuHtml; PT.menuHtml = () => { const s = mh.call(PT); return PT.el && PT.el.classList.contains('d3') ? s.replace('<button data-x="rule"', `<button data-x="fps"><i>${MO.IC.fps}</i>畫面幀率</button><button data-x="rule"`) : s; };
  const ck = PT.click; PT.click = e => { if (e.target.closest('[data-x=fps]')) { PT.more(false); FPS.sheet(); return; } return ck.call(PT, e); }; }
