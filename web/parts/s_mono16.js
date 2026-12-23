/* ============================================================
   大富翁 v3.5：重新繪製的按鈕圖示、「⋯」收合選單、視角設定、
   縮放鈕移到右下角、全局觀看時每位玩家頭上的標記
   ============================================================ */
/* 雙色線條圖示：深色線條＋柔和的填色 */
MO.IC = (() => { const W = (b, fill) => `<svg class="moI2" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">${fill ? `<g class="f" stroke="none">${fill}</g>` : ''}${b}</svg>`;
  return {
    back: W('<path d="M14.5 5.5 8 12l6.5 6.5"/>'),
    own: W('<path d="M3.5 11 12 4l8.5 7"/><path d="M5.5 9.5V19.5h13V9.5"/><path d="M10 19.5v-5h4v5"/>', '<path d="M5.5 10 12 4.8 18.5 10v9.5h-13z"/>'),
    log: W('<rect x="5" y="3.5" width="14" height="17" rx="2.2"/><path d="M8.5 8h7M8.5 12h7M8.5 16h4.5"/>', '<rect x="5" y="3.5" width="14" height="17" rx="2.2"/>'),
    more: W('<circle cx="6" cy="12" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="18" cy="12" r="1.3"/>'),
    view: W('<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.6 2.4 3.8 5.2 3.8 8.5s-1.2 6.1-3.8 8.5c-2.6-2.4-3.8-5.2-3.8-8.5S9.4 5.9 12 3.5z"/>', '<circle cx="12" cy="12" r="8.5"/>'),
    sv: W('<path d="M3.5 7.2 9 5l6 2.2L20.5 5v11.8L15 19l-6-2.2L3.500 19z"/><path d="M9 5v11.800M15 7.200V19"/>', '<path d="M3.5 7.2 9 5v11.800L3.500 19zM15 7.200 20.500 5v11.800L15 19z"/>'),
    zin: W('<path d="M12 6v12M6 12h12"/>'), zout: W('<path d="M6 12h12"/>'),
    me3: W('<circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="2.4"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3"/>', '<circle cx="12" cy="12" r="2.4"/>'),
    afk: W('<rect x="5" y="8" width="14" height="10.5" rx="3"/><path d="M12 4.5V8M9.5 12.5v1.2M14.5 12.5v1.2M3 12v3M21 12v3"/>', '<rect x="5" y="8" width="14" height="10.5" rx="3"/>'),
    rule: W('<path d="M6.5 3.5h9l3 3v14h-12z"/><path d="M15.5 3.5v3h3M9.5 11h6M9.5 14.5h6M9.5 18h3.5"/>', '<path d="M6.5 3.5h9l3 3v14h-12z"/>'),
    snd: W('<path d="M4.5 9.5h3l4.5-4v13l-4.5-4h-3z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/>', '<path d="M4.5 9.5h3l4.5-4v13l-4.5-4h-3z"/>'),
    snd0: W('<path d="M4.5 9.5h3l4.5-4v13l-4.5-4h-3z"/><path d="m16 9.5 5 5M21 9.5l-5 5"/>', '<path d="M4.5 9.5h3l4.5-4v13l-4.5-4h-3z"/>'),
    cam: W('<path d="M4 8.5h3l1.6-2.5h6.8L17 8.5h3v10H4z"/><circle cx="12" cy="13.2" r="3.2"/>', '<path d="M4 8.5h3l1.6-2.5h6.8L17 8.5h3v10H4z"/>'),
    ori: W('<rect x="8" y="3.5" width="8" height="13" rx="1.8"/><path d="M11 14h2"/><path d="M4 14.5a8 8 0 0 0 5.5 6"/><path d="m7.6 21 2-.4-.5-2"/>', '<rect x="8" y="3.5" width="8" height="13" rx="1.8"/>'),
    ppl: W('<circle cx="9" cy="8" r="3.4"/><path d="M3 19.5a6 6 0 0 1 12 0"/><path d="M15.5 5.2a3.2 3.2 0 0 1 0 5.8M17.5 14.2a5.6 5.6 0 0 1 3.5 5.3"/>', '<circle cx="9" cy="8" r="3.4"/><path d="M3 19.5a6 6 0 0 1 12 0z"/>'),
    cast: W('<circle cx="12" cy="12" r="8.3"/><path d="M9 10v.8M15 10v.8M8.6 14.2a4.4 4.4 0 0 0 6.8 0"/>', '<circle cx="12" cy="12" r="8.3"/>'),
    dice: W('<rect x="3.6" y="9" width="11.4" height="11.4" rx="2.6"/><path d="M11.6 6.2l2.300-2.300a2.200 2.200 0 0 1 3.100 0l3.300 3.300a2.200 2.200 0 0 1 0 3.100L18 12.600"/><path d="M7 12.400h.01M11.600 17h.01M9.300 14.700h.01" stroke-width="2.600"/>', '<rect x="3.6" y="9" width="11.4" height="11.4" rx="2.6"/>'),
    fresh: W('<path d="M19.5 12a7.5 7.5 0 1 1-2.4-5.5"/><path d="M19.8 3.6v4h-4"/>'),
    chat: W('<path d="M4.5 6.5a2 2 0 0 1 2-2h11a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-6l-4 3.5v-3.5h-1a2 2 0 0 1-2-2z"/>', '<path d="M4.5 6.5a2 2 0 0 1 2-2h11a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-6l-4 3.5v-3.5h-1a2 2 0 0 1-2-2z"/>')}; })();
MO.menuHtml = () => [['afk', MO.afk ? 'AI 代打中（按一下接手）' : 'AI 代打', 'afk'], ['cam', '視角與畫質', 'cam'], ['ori', '切換直式／橫式', 'ori'], ['rule', '遊戲說明', 'rule'], ['snd', S.voice === false ? '語音：關' : '語音：開', S.voice === false ? 'snd0' : 'snd']].map(([k, t, ic]) => `<button data-m="${k}" class="${k === 'afk' && MO.afk ? 'on' : ''}"><i>${MO.IC[ic]}</i>${t}</button>`).join('');
MO.menu = on => { const m = MO.el && $('.moMenu', MO.el), b = MO.el && $('.moMoreB', MO.el); if (!m) return; const v = on == null ? m.hidden : !!on; if (v) m.innerHTML = MO.menuHtml(); m.hidden = !v; b && b.classList.toggle('on', v); b && b.setAttribute('aria-expanded', v); if (v) thud(8); };
MO.icons = () => { const e = MO.el; if (!e || e.dataset.ic) return; e.dataset.ic = 1; $$('.moH [data-m], .moZ [data-m]', e).forEach(b => { const k = b.dataset.m; if (MO.IC[k]) b.innerHTML = MO.IC[k]; }); };
/* 視角設定：距離和角度，記在設定裡 */
MO.camSet = () => { const c = S.moCam || {}, sh = sheet({title: '🎥 視角與畫質'}), d0 = c.d || 1, e0 = c.el || .56; sh.body.innerHTML = `<div class="moCam"><label>距離<span class="small muted">近</span><input type="range" min="0.6" max="1.5" step="0.05" value="${d0}" data-k="d"><span class="small muted">遠</span></label><label>角度<span class="small muted">低</span><input type="range" min="0.3" max="1.0" step="0.02" value="${e0}" data-k="el"><span class="small muted">高</span></label><div class="small muted">調整時畫面會馬上改變，關掉就記住。遊戲中也可以用兩指轉動地圖、上下滑換角度，按定位鍵復原。</div><button class="btn" data-r>恢復預設</button></div>`;
  sh.body.oninput = e => { const r = e.target.closest('input'); if (!r) return; S.moCam = {...(S.moCam || {}), [r.dataset.k]: +r.value}; MO.view = 'f'; MO.zm = 1; };
  sh.body.onclick = e => { if (!e.target.closest('[data-r]')) return; S.moCam = {}; saveS(); $$('input', sh.body).forEach(r => r.value = r.dataset.k === 'd' ? 1 : .56); toast('已恢復預設視角'); };
  const cl = sh.close.bind(sh); sh.close = () => { saveS(); cl(); }; };
{ const ck = MO.click; MO.click = async e => { const b = e.target.closest('[data-m]'), a = b && b.dataset.m, inMenu = b && b.closest('.moMenu');
    if (a === 'more') return MO.menu(); if (!b || !inMenu) MO.menu(false);
    if (a === 'cam') { MO.menu(false); return MO.camSet(); }
    const r = await ck(e); if (inMenu) { if (a === 'snd' || a === 'afk') { const m = $('.moMenu', MO.el); if (m) m.innerHTML = MO.menuHtml(); } else MO.menu(false); } return r; }; }
/* 版面：縮放鈕接在下方面板上面（右下角），玩家卡和地圖名稱可以用滿上方 */
{ const dr = MO.draw; MO.draw = (...a) => { const r = dr(...a); const e = MO.el; if (!e) return r; MO.icons(); const B = $('.moB', e); if (B) { const fs = parseFloat(getComputedStyle(document.documentElement).fontSize), h = B.offsetHeight ? (e.clientHeight - B.offsetTop) / fs : 4; if (Math.abs((MO.bhV || 0) - h) > .1) { MO.bhV = h; e.style.setProperty('--bh', h.toFixed(2) + 'rem'); } } return r; }; }
/* ---------- 全局觀看：每位玩家頭上一個大頭標記，跟著角色移動 ---------- */
MO.markTick = () => { const Z = MO.Z, e = MO.el, g = MO.g; if (!Z || !e || !g || !Z.D) return; let box = $('.moMk', e); if (!box) { box = document.createElement('div'); box.className = 'moMk'; e.append(box); } const on = MO.view === 'a'; box.classList.toggle('on', on); if (!on) return;
  if (box.childElementCount !== g.P.length) box.innerHTML = g.P.map(p => `<div class="mk" style="--pc:${MO.PC[p.i]}"><span>${chib(p.id, 'n')}</span><b>${esc(MO.cn(p.i))}</b></div>`).join('');
  const v = MO.mkV || (MO.mkV = new THREE.Vector3()), W = Z.w || e.clientWidth, H = Z.h || e.clientHeight, used = []; [...box.children].forEach((m, i) => { const d = Z.D[i], p = g.P[i]; if (!d || p.out) { m.style.display = 'none'; return; } m.style.display = ''; v.setFromMatrixPosition(d.G.matrixWorld); v.y += .9; v.project(Z.cam); let x = (v.x + 1) / 2 * W; const y = (1 - v.y) / 2 * H; /* 站在同一格的人左右排開 */ const near = used.filter(u => Math.abs(u[0] - x) < 30 && Math.abs(u[1] - y) < 40).length; used.push([x, y]); x += (near % 2 ? 1 : -1) * Math.ceil(near / 2) * 38; x = Math.max(24, Math.min(W - 24, x)); m.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) translate(-50%,-100%)`; m.classList.toggle('cur', i === g.turn); }); };
{ const lp = MO.loop; MO.loop = (...a) => { const r = lp(...a); if (!MO.mkI) { const f = () => { MO.mkI = requestAnimationFrame(f); try { MO.markTick(); } catch (x) {} }; MO.mkI = requestAnimationFrame(f); } return r; }; }
{ const cl = MO.close; if (cl) MO.close = (...a) => { T3.rim.value = .3; T3.fill.value.set(1, 1, 1); if (MO.mkI) { cancelAnimationFrame(MO.mkI); MO.mkI = 0; } return cl(...a); }; }
/* 金額太大時用 K、M：十萬以上顯示 K，一百萬以上顯示 M（人多時一萬以上就用 K） */
MO.km = (v, bare) => { const n = MO.g ? MO.g.P.length : 4, a = Math.abs(v), sg = v < 0 ? '-' : '', d = (x, k) => (x / k).toFixed(x / k >= 100 ? 0 : 1).replace(/\.0$/, ''); const t = a >= 1e6 ? d(a, 1e6) + 'M' : a >= 1e5 ? d(a, 1e3) + 'K' : n$(a); return sg + (bare ? '' : '$') + t; };
/* 狀態圖示多的時候，整排卡片加寬（直式） */
{ const d0 = MO.draw; MO.draw = function () { const r = d0.apply(this, arguments), P = MO.el && $('.moPs', MO.el); if (P) { const mx = Math.max(0, ...[...P.querySelectorAll('.moC')].map(c => Math.max([...(c.querySelector('.moX') || {textContent: ''}).textContent].length / 2, [...(c.querySelector('.moI') || {textContent: ''}).textContent].length / 2))); P.classList.toggle('wide', mx > 3); } return r; }; }
