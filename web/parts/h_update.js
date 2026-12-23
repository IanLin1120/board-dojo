/* ============================================================
   版本與更新（與 Terra 瀏覽器／網頁擷取、AI 全能翻譯相同的機制）
   - version.json：最新版本號。App 每個版本都下載安裝新的 APK
   - apks.json：所有 APK 版本清單，可下載任一版
   - index.html：網頁版（手機瀏覽器、電腦、iPhone 主畫面）用的最新介面
   ============================================================ */
function dialog(title, html, btns) {
  const w = el('<div class="shWrap center"><div class="shBg"></div><div class="dlg"><h3 class="dlgT"></h3><div class="dlgB"></div><div class="dlgBtns"></div></div></div>');
  $('.dlgT', w).textContent = title; $('.dlgB', w).innerHTML = html;
  const me = {el: w, closed: false, close() { if (me.closed) return; me.closed = true; const i = sheets.indexOf(me); if (i >= 0) sheets.splice(i, 1); w.classList.remove('on'); setTimeout(() => w.remove(), 220); }};
  btns.forEach((b, i) => { const x = el(`<button class="btn block ${i === 0 && btns.length > 1 ? 'pri' : ''}"></button>`); x.textContent = b[0]; x.onclick = () => { me.close(); if (b[1]) b[1](); }; $('.dlgBtns', w).append(x); });
  $('.shBg', w).onclick = () => me.close(); document.body.append(w); w.offsetHeight; w.classList.add('on'); sheets.push(me); return me;
}
var Upd = {
  gt(a, b) { const x = String(a).split('.').map(Number), y = String(b).split('.').map(Number); for (let i = 0; i < Math.max(x.length, y.length); i++) { const p = x[i] || 0, q = y[i] || 0; if (p !== q) return p > q; } return false; },
  apk() { try { return (IS_APP && NB.version && NB.version()) || ''; } catch (e) { return ''; } },
  autoOn() { return S.autoUpd !== false; },
  native() { return !!(IS_APP && NB.installApk); },
  say(t) { const st = $('#updSt'); if (st) st.textContent = t; },
  boot() {
    document.addEventListener('visibilitychange', () => { if (!document.hidden) this.onResume(); });
    if (!this.autoOn()) return; setTimeout(() => this.auto(), 4000);
  },
  auto() { if (!this.autoOn() || this.isOpen() || sheets.length || (this.instAt && Date.now() - this.instAt < 10 * 60e3)) return;   /* 正在下載安裝新版時不重複提醒 */
    lsSet('bd.updAt', Date.now()); this.check(false); },
  async getJson(name) {
    const r = await fetch(GH.pages + name + '?t=' + Date.now(), {cache: 'no-store'});
    if (!r.ok) throw new Error(r.status === 404 ? 'GitHub 上還沒有發布版本（請確認已開啟 GitHub Pages）' : 'HTTP ' + r.status); return r.json();
  },
  async check(manual) {
    const self = this;
    try {
      this.say('檢查中…');
      const v = await this.getJson('version.json'); lsSet('bd.updLast', {v, t: Date.now()});
      /* App：每個版本都下載安裝新的 APK，不再只換介面。網頁版：重新整理就是最新版 */
      const apk = this.apk(), nv = v.apkName || v.app;
      if (IOSA) { if (!this.gt(v.app, APP_VERSION)) { this.say('已經是最新版本 v' + APP_VERSION); if (manual) toast('已經是最新版本 v' + APP_VERSION); return; }
        this.say('有新版本 v' + v.app); const z = lsGet('bd.updZ', null); if (!manual && z && z.v === v.app && Date.now() - z.t < 12 * 3600e3) return;
        this.dialog('🎉 有新版本 v' + esc(v.app), (v.notes ? `<div class="updN">${v.notes.split('；').map(esc).join('<br>')}</div>` : '') + '按「更新」會下載新的介面，大約 10 MB，好了會自動重新打開。不用接電腦，對局紀錄和設定都會保留。', [['⬇ 更新', () => self.iosUpd(v.app)], ['稍後', () => lsSet('bd.updZ', {v: v.app, t: Date.now()})]]); return; }
      if (!IS_APP) { if (!this.gt(v.app, APP_VERSION)) { this.say('已經是最新版本 v' + APP_VERSION); if (manual) toast('已經是最新版本 v' + APP_VERSION); return; }
        this.say('有新版本 v' + v.app);
        if (manual) this.dialog('有新版本 v' + esc(v.app), (v.notes ? esc(v.notes) + '<br><br>' : '') + '網頁版請開啟 GitHub 上的最新網頁版，或重新下載 HTML 檔。', [['🌐 開啟最新網頁版', () => openUrl(GH.pages)], ['稍後', null]]); return; }
      if (!this.gt(nv, apk || APP_VERSION)) { this.say('已經是最新版本 v' + APP_VERSION); if (manual) toast('已經是最新版本 v' + APP_VERSION); return; }
      this.say('有新版 APK v' + nv);
      const z = lsGet('bd.updZ', null); if (!manual && z && z.v === nv && Date.now() - z.t < 12 * 3600e3) return;   /* 按過「稍後」：12 小時內不再自動跳出來 */
      this.dialog('🎉 有新版本 v' + esc(nv), (v.notes ? `<div class="updN">${v.notes.split('；').map(esc).join('<br>')}</div>` : '') +
        (this.native() ? '按「下載並安裝」會在 App 裡下載，完成後跳出系統的「更新」確認。' : '') + '會直接覆蓋舊版，對局紀錄、學習進度、自製殘局與設定都會保留。<br><br>如果跳出「Play 安全防護建議掃描應用程式」，按「掃描應用程式」就可以繼續安裝。',
        [[this.native() ? '⬇ 下載並安裝' : '⬇ 下載最新版 APK', () => self.installLatest()], ['稍後', () => lsSet('bd.updZ', {v: nv, t: Date.now()})]]);
    } catch (e) { const m = e instanceof TypeError ? '網路連線失敗' : e.message; this.say('無法檢查更新：' + m); if (manual) toast('無法檢查更新：' + m, 3500); }
  },
  iosUpd(v) { this.instAt = Date.now(); this.dialog('⬇ 更新到 v' + esc(v), '<div class="small muted">下載中，請不要關掉 App…</div><div class="prog ind" style="margin-top:8px"><i style="width:30%"></i></div>', [['在背景繼續', null]]); NB.webUpd(v); },
  /* iPhone 外殼回報：空字串是成功 */
  onIos(e) { this.instAt = 0; if (e) { this.dialog('更新沒有完成', esc(e), [['知道了', null]]); return; } const busy = (typeof MO !== 'undefined' && MO.el) || PT.el; if (busy) { this.dialog('✓ 新版已經下載好', '這一局玩完，下次打開 App 就是新版。', [['知道了', null]]); return; } NB.reload(); },
  async releases() {
    this.dialog('⬇ 下載 APK', '<div id="relL" class="small muted">讀取 GitHub 版本清單中…</div>', [['關閉', null]]);
    try { const L = await this.getJson('apks.json'), apk = this.apk(), box = $('#relL'); if (!box) return; box.className = '';
      /* 每個版本一列：版本號、標籤、日期大小，右邊一顆「下載」；說明只留前三個重點，每點一行 */ const pts = n => String(n || '').replace(/^v[\d.]+\s*/, '').split(/\n|・/).map(t => t.replace(/[（(][^）)]*[）)]/g, '').split(/[：:，,]/)[0].trim()).filter(t => t.length > 1).slice(0, 3);
      box.innerHTML = L.length ? `<div class="relList">${L.map((x, i) => `<div class="relR"><div class="relTop"><b class="relV">v${esc(x.v)}</b>${i === 0 ? '<span class="vTag" style="background:#5f9a5a">最新</span>' : ''}${apk && x.v === apk ? '<span class="vTag" style="background:#a2613a">目前安裝</span>' : ''}<span class="grow"></span><button class="btn sm relD ${i === 0 ? 'pri' : ''}" data-v="${esc(x.v)}" data-u="${esc(GH.pages + 'apk/' + encodeURIComponent(x.file))}">下載</button></div>
        <div class="small muted relM">${esc(x.date || '')}${x.size ? '・' + (x.size / 1048576).toFixed(1) + ' MB' : ''}</div>${pts(x.notes).length ? `<ul class="relN">${pts(x.notes).map(t => `<li>${esc(t)}</li>`).join('')}</ul>` : ''}</div>`).join('')}</div>` : '<div class="small muted">GitHub 上還沒有可下載的 APK</div>';
      $$('[data-u]', box).forEach(b => { b.onclick = () => this.install(b.dataset.u, b.dataset.v); });
    } catch (e) { const box = $('#relL'); if (box) box.textContent = '⚠️ 無法讀取版本清單：' + (e instanceof TypeError ? '網路連線失敗' : e.message); }
  },
  async installLatest() { try { const L = await this.getJson('apks.json'); if (!L.length) throw new Error('沒有可下載的 APK'); this.install(GH.pages + 'apk/' + encodeURIComponent(L[0].file), L[0].v); }
    catch (e) { toast('無法取得版本清單：' + e.message, 3500); this.releases(); } },
  install(url, v) {
    const self = this;
    if (!this.native()) { openUrl(url); toast('已用瀏覽器開始下載，完成後點通知安裝（直接覆蓋安裝，資料會保留）', 4500); return; }
    if (!NB.canInstall()) { this.pend = {url, v};
      this.dialog('需要允許安裝', '第一次在 App 內更新，需要允許「' + APP_NAME + '」安裝應用程式。按「前往設定」打開「允許來自這個來源的應用程式」，回到 App 後會自動繼續下載安裝。',
        [['前往設定', () => NB.askInstall()], ['改用瀏覽器下載', () => { self.pend = null; openUrl(url); }], ['取消', () => { self.pend = null; }]]); return; }
    this.pend = null; this.instUrl = url; this.instAt = Date.now();
    this.dialog('⬇ 更新到 v' + esc(v || ''), '<div id="apkTx" class="small muted">準備下載…</div><div class="prog ind" style="margin-top:8px"><i id="apkBar" style="width:30%"></i></div>', [['在背景繼續', null]]);
    NB.installApk(url);
  },
  onResume() {
    if (this.autoOn() && Date.now() - lsGet('bd.updAt', 0) > 30 * 60e3) setTimeout(() => this.auto(), 1500);
    if (this.pend && this.native() && NB.canInstall()) { const p = this.pend; this.pend = null; setTimeout(() => this.install(p.url, p.v), 400); }
  },
  /* 原生端回報下載／安裝進度 */
  onApk(d) {
    try { d = typeof d === 'string' ? JSON.parse(d) : d; } catch (e) { return; }
    const set = (t, p) => { const tx = $('#apkTx'), bar = $('#apkBar'); if (tx) tx.textContent = t; if (bar) setBar(bar.parentNode, p); };
    if (d.state === 'download') set('下載中 ' + (d.pct > 0 ? Math.round(d.pct * 100) + '%' : '') + (d.msg ? '（' + d.msg + '）' : '…'), d.pct > 0 ? d.pct : null);
    else if (d.state === 'installing') set('下載完成，準備安裝…', 1);
    else if (d.state === 'confirm') set('請在系統視窗按「更新」；安裝完成後重新開啟 App 就是新版本（對局紀錄、學習進度與設定都保留）', 1);
    else if (d.state === 'done') { this.instAt = 0; set('✓ 安裝完成', 1); toast('✓ 已更新完成'); }
    else if (d.state === 'error') { this.instAt = 0; const u = this.instUrl; this.dialog('更新沒有完成', esc(d.msg || '未知錯誤') + '<br><br>可以改用瀏覽器下載 APK，再點通知安裝（直接覆蓋舊版）。', [['改用瀏覽器下載', () => { if (u) openUrl(u); }], ['關閉', null]]); }
  },
  /* 分享 App：選「連結」或「QR Code」。QR Code 可以給對方直接掃，也可以存成精美圖片分享 */
  share() { const url = GH.pages + 'download.html', txt = APP_NAME + ' App 下載：' + url;
    const sh = sheet({title: '📤 分享這個 App'}); sh.body.innerHTML = `<div class="shareCh"><button class="card" data-s="link"><i>🔗</i><b>分享連結</b><small>傳到 LINE、訊息、Email</small></button><button class="card" data-s="qr"><i>🔳</i><b>QR Code</b><small>給對方掃描，或分享成圖片</small></button></div><div class="small muted" style="margin-top:.6rem">網址固定不變，打開永遠是最新版 APK</div>`;
    sh.body.onclick = e => { const b = e.target.closest('[data-s]'); if (!b) return; buzz(10);
      if (b.dataset.s === 'link') { sh.close(); if (IS_APP && NB.share) NB.share(txt); else if (navigator.share) navigator.share({title: APP_NAME, text: txt, url}).catch(() => {}); else copyText(url); return; }
      sh.close(); this.shareQr(url, txt); }; },
  /* 畫一張大地色系的分享卡：App 圖示、名稱、QR Code、網址 */
  async qrCard(url) { const W = 1080, H = 1500, cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d'), F = '"Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif';
    const bg = g.createLinearGradient(0, 0, W, H); bg.addColorStop(0, '#f6eddc'); bg.addColorStop(1, '#e8d8bc'); g.fillStyle = bg; g.fillRect(0, 0, W, H);
    g.fillStyle = 'rgba(181,101,58,.08)'; g.beginPath(); g.arc(W - 80, 120, 260, 0, 7); g.fill(); g.beginPath(); g.arc(90, H - 60, 220, 0, 7); g.fill();
    const rr = (x, y, w, h, r) => { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); };
    try { const im = new Image(); im.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(APP_ICON); await im.decode(); g.save(); rr(W / 2 - 110, 110, 220, 220, 48); g.clip(); g.drawImage(im, W / 2 - 110, 110, 220, 220); g.restore(); } catch (e) {}
    g.textAlign = 'center'; g.fillStyle = '#3b2b1d'; g.font = `900 92px ${F}`; g.fillText(APP_NAME, W / 2, 450);
    g.fillStyle = '#7a6550'; g.font = `500 40px ${F}`; g.fillText('圍棋・象棋・西洋棋・麻將', W / 2, 515);
    g.shadowColor = 'rgba(60,40,20,.18)'; g.shadowBlur = 40; g.shadowOffsetY = 12; g.fillStyle = '#fffaf0'; rr(170, 590, 740, 740, 36); g.fill(); g.shadowColor = 'transparent';
    const q = qrcode(0, 'M'); q.addData(url); q.make(); const n = q.getModuleCount(), cell = Math.floor(620 / n), qs = cell * n, x0 = (W - qs) / 2, y0 = 590 + (740 - qs) / 2;
    g.fillStyle = '#3b2b1d'; for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) if (q.isDark(r, c)) g.fillRect(x0 + c * cell, y0 + r * cell, cell + .5, cell + .5);
    g.fillStyle = '#fffaf0'; rr(W / 2 - 62, y0 + qs / 2 - 62, 124, 124, 26); g.fill(); try { const im = new Image(); im.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(APP_ICON); await im.decode(); g.save(); rr(W / 2 - 52, y0 + qs / 2 - 52, 104, 104, 22); g.clip(); g.drawImage(im, W / 2 - 52, y0 + qs / 2 - 52, 104, 104); g.restore(); } catch (e) {}
    g.fillStyle = '#5a7a3a'; g.font = `800 44px ${F}`; g.fillText('📷 用相機掃描，下載最新版 APK', W / 2, 1405);
    g.fillStyle = '#8a7560'; g.font = `500 30px ${F}`; g.fillText(url.replace(/^https?:\/\//, ''), W / 2, 1458); return cv; },
  async shareQr(url, txt) { const cv = await this.qrCard(url), png = cv.toDataURL('image/png'), sh = sheet({title: '🔳 QR Code', full: true,
      foot: `<div class="qrFoot"><button class="btn pri" data-q="share">📤 分享圖片</button><button class="btn" data-q="save">💾 存到相簿</button><button class="btn" data-q="copy">🔗 複製連結</button></div>`});
    sh.body.innerHTML = `<div class="qrCardW"><img src="${png}" alt="QR Code"></div><div class="small muted" style="text-align:center;margin-top:.5rem">讓對方直接用相機掃畫面，或分享這張圖片</div>`;
    sh.foot.onclick = async e => { const b = e.target.closest('[data-q]'); if (!b) return; buzz(10); const q = b.dataset.q, b64 = png.split(',')[1], name = `${APP_NAME}_QR_${Date.now()}.png`;
      if (q === 'copy') { copyText(url); toast('已複製下載連結'); return; }
      if (IS_APP && NB.shareImg) { const ok = NB.shareImg(b64, name, q === 'share' ? txt : '', q === 'share'); if (q === 'save') toast(ok ? '💾 已存到相簿（圖片／' + APP_NAME + '）' : '存檔失敗'); else if (!ok) NB.share(txt); return; }
      const blob = await (await fetch(png)).blob(), file = new File([blob], name, {type: 'image/png'});
      if (q === 'share' && navigator.canShare && navigator.canShare({files: [file]})) { navigator.share({files: [file], text: txt}).catch(() => {}); return; }
      const a = document.createElement('a'); a.href = png; a.download = name; a.click(); }; },
  dialog(title, html, btns) { if (this.dlg) this.dlg.close(); this.dlg = dialog(title, html, btns); return this.dlg; },
  isOpen() { return !!(this.dlg && !this.dlg.closed); },
  /* 設定頁的「版本與更新」卡片 */
  card() {
    const last = lsGet('bd.updLast', null), apk = this.apk();
    const row = (a, ic, t, s, extra) => `<button class="setR" data-a="${a}" style="width:100%;text-align:left"><span class="gRi">${ic}</span><div class="t"><b>${t}</b><small>${s}</small>${extra || ''}</div><span class="chev">›</span></button>`;
    return `<div class="setR"><div class="t"><b>自動更新</b><small>${IOSA ? '開啟時檢查，有新版按一下就換好，不用接電腦' : IS_APP ? '開啟時檢查，有新版就提醒下載安裝' : '開啟時檢查有沒有新版'}</small></div><button class="sw2 ${this.autoOn() ? 'on' : ''}" data-sw="autoUpd" role="switch" aria-checked="${this.autoOn()}"></button></div>` +
      row('updChk', '🔄', '檢查更新', '目前版本 v' + APP_VERSION + (IOSA ? '・iPhone App v' + (apk || '?') : IS_APP ? '・APK v' + (apk || '?') : '・網頁版'),
        `<small id="updSt">${last ? '上次檢查 ' + new Date(last.t).toLocaleString('zh-TW', {hour12: false}).slice(0, -3) + (last.v && this.gt(last.v.app, APP_VERSION) ? '・有新版本 v' + esc(last.v.app) : '') : ''}</small>`) +
      (IS_APP && !IOSA ? row('updApk', '⬇', '下載 APK 到手機', '可選最新版或任一舊版本') : row('updWeb', '🌐', '開啟線上最新網頁版', 'GitHub Pages 上永遠是最新版')) +
      row('updShare', '📤', '分享這個 App', '傳最新版 APK 下載網址');
  }
};
