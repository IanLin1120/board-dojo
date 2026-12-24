'use strict';
/* 舊版 Safari 沒有 roundRect */ if (window.CanvasRenderingContext2D && !CanvasRenderingContext2D.prototype.roundRect) CanvasRenderingContext2D.prototype.roundRect = function (x, y, w, h, r) { r = Math.min(Array.isArray(r) ? r[0] : +r || 0, w / 2, h / 2); this.moveTo(x + r, y); this.arcTo(x + w, y, x + w, y + h, r); this.arcTo(x + w, y + h, x, y + h, r); this.arcTo(x, y + h, x, y, r); this.arcTo(x, y, x + w, y, r); this.closePath(); };
/* ============================================================
   棋樂無窮 — 核心：工具、資料儲存、主題、面板、拖曳排序（沿用日日帳本）
   ============================================================ */
const APP_NAME = '__NAME__';
const APP_VERSION = '__VER__';
const APP_VER = APP_VERSION;
/* 線上更新來源（GitHub Pages） */
const GH = {repo: 'https://github.com/IanLin1120/__REPO__', pages: 'https://ianlin1120.github.io/__REPO__/'};
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
const el = html => { const t = document.createElement('template'); t.innerHTML = html.trim(); return t.content.firstElementChild; };
const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 7);
const IS_APP = typeof window.NB === 'object' && !!window.NB; const NB = window.NB || {}; /* iPhone 的 App 外殼（ios/）：有原生震動，更新時只換介面 */ const IOSA = IS_APP && NB.os === 'ios';
const IS_IOS = /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
const sleep = ms => new Promise(r => setTimeout(r, ms));
const lsGet = (k, d) => { try { const v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } };
const lsSet = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
const debounce = (f, ms) => { let t; return (...a) => { clearTimeout(t); t = setTimeout(() => f(...a), ms); }; };


/* ---------- IndexedDB ---------- */
const IDB = {
  db: null, mem: {kv: new Map()},
  open() { return new Promise(res => { try { const r = indexedDB.open('boarddojo', 1);
    r.onupgradeneeded = () => { const d = r.result; ['kv'].forEach(n => { if (!d.objectStoreNames.contains(n)) d.createObjectStore(n); }); };
    r.onsuccess = () => { IDB.db = r.result; res(true); }; r.onerror = () => res(false); r.onblocked = () => res(false); } catch (e) { res(false); } }); },
  run(store, mode, fn) { if (!IDB.db) return Promise.resolve(fn(null, IDB.mem[store]));
    return new Promise((res, rej) => { const t = IDB.db.transaction(store, mode), s = t.objectStore(store); let rq; try { rq = fn(s); } catch (e) { rej(e); return; }
      t.oncomplete = () => res(rq && 'result' in rq ? rq.result : undefined); t.onerror = t.onabort = () => rej(t.error || new Error('儲存失敗')); }); },
  get(st, k) { return IDB.run(st, 'readonly', (s, m) => s ? s.get(k) : m.get(k)); },
  all(st) { return IDB.run(st, 'readonly', (s, m) => s ? s.getAll() : [...m.values()]); },
  keys(st) { return IDB.run(st, 'readonly', (s, m) => s ? s.getAllKeys() : [...m.keys()]); },
  put(st, k, v) { return IDB.run(st, 'readwrite', (s, m) => s ? s.put(v, k) : void m.set(k, v)); },
  del(st, k) { return IDB.run(st, 'readwrite', (s, m) => s ? s.delete(k) : void m.delete(k)); },
  /* 一次刪很多筆：放在同一個交易，不會讓後面的讀寫排隊等 */ dels(st, ks) { return IDB.run(st, 'readwrite', (s, m) => { let r; ks.forEach(k => { r = s ? s.delete(k) : void m.delete(k); }); return r; }); },
  clear(st) { return IDB.run(st, 'readwrite', (s, m) => s ? s.clear() : void m.clear()); }
};

/* ---------- 狀態 ---------- */
const S_DEF = {autoUpd: true, theme: 'auto', skin: 'd3', palette: 'earth', scale: 100, haptic: true, hapLv: 2, hapAll: true, sound: true, aikey: '', aimodel: 'auto', onboard: false, drop: 'double', boardSkin: 'kaya', coord: true, level: {go: 2, xq: 2, chess: 2, mj: 2, sg: 2, ot: 2, ck: 2, wz: 2, dk: 2}, live: true, warn: true, noRep: true, think: 1, game: ''};
let S = Object.assign({}, S_DEF);
const saveS = debounce(() => { IDB.put('kv', 'S', S).catch(() => {}); try { localStorage.setItem('bd.theme', JSON.stringify({theme: S.theme, skin: S.skin, palette: S.palette, scale: S.scale})); } catch (e) {} }, 150);
function saveErr(e) { toast('⚠️ 儲存失敗：' + (e && e.message || e), 4000); }

/* ---------- 震動、提示 ---------- */
/* 震動：強度 0 關／1 弱／2 中／3 強。新版 APK 可直接控制馬達強度，舊版以震動時間長短代替 */
let buzzAt = 0;
function buzz(ms) { const lv = S.haptic === false ? 0 : (S.hapLv == null ? 2 : S.hapLv); if (!lv) return; const now = Date.now(); if (now - buzzAt < 45) return; buzzAt = now; ms = ms || 12;
  try { if (IS_APP && NB.vibrate2) NB.vibrate2(Math.round(ms * [0, .8, 1, 1.4][lv]), [0, 70, 150, 255][lv]); else { const d = Math.max(1, Math.round(ms * [0, .5, 1, 2.2][lv])); if (IS_APP && NB.vibrate) NB.vibrate(d); else if (navigator.vibrate) navigator.vibrate(d); } } catch (e) {} }
/* 只要手指碰到畫面就震動（可在設定改成只有按鈕）；按鈕放開時不重複震 */
let touchAt = 0;
document.addEventListener('pointerdown', e => { const hit = e.target.closest && e.target.closest('button,select,input,textarea,[data-a],label,summary,canvas'); if (S.hapAll !== false || hit) { touchAt = Date.now(); buzz(hit ? 12 : 8); } }, true);
document.addEventListener('click', e => { if (Date.now() - touchAt > 600 && e.target.closest && e.target.closest('button,select,[data-a],label,summary')) buzz(12); }, true);
/* 落子用的重震：不受連續觸控的節流限制 */
let thudN = 0; function thud(ms) { buzzAt = 0; thudN++; buzz(ms || 34); }
/* 自己下、對方下、AI 對打：棋子或牌每動一步都震一下 */ const stepV = () => thud(26);
let toastT; function toast(msg, ms) { const t = $('#toast'); t.textContent = msg; t.classList.remove('undo'); /* 牌桌上：放最上面、短一點，不擋手牌 */ const tb = !!document.querySelector('.pty'); t.classList.toggle('tb', tb); if (tb) ms = Math.min(ms || 1600, 2000); t.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('on'), ms || 2400); }
/* 有「復原」按鈕的提示（刪除後 5 秒內可以救回來） */
function toastUndo(msg, undo) { const t = $('#toast'); t.innerHTML = `<span>${esc(msg)}</span><button class="tUndo">↩ 復原</button>`; t.classList.add('on', 'undo'); clearTimeout(toastT);
  t.querySelector('.tUndo').onclick = e => { e.stopPropagation(); buzz(15); t.classList.remove('on', 'undo'); clearTimeout(toastT); undo(); };
  toastT = setTimeout(() => t.classList.remove('on', 'undo'), 5000); }
function busy(msg) { $('#busyT').textContent = msg || ''; $('#busy').classList.toggle('on', msg != null && msg !== false); }
function openUrl(u) { if (IS_APP && NB.openUrl) NB.openUrl(u); else window.open(u, '_blank', 'noopener'); }
/* 大數字縮短：清單和小格子用，超過百萬才縮，最多 7 個字 */ const nS = v => { v = +v || 0; const a = Math.abs(v), f = (x, u) => (x >= 1000 ? Math.floor(x) : x >= 100 ? x.toFixed(0) : Math.floor(x * 10) / 10) + u; return a >= 1e8 ? (v < 0 ? '−' : '') + f(a / 1e8, '億') : a >= 1e6 ? (v < 0 ? '−' : '') + f(a / 1e4, '萬') : v.toLocaleString('en-US'); };
async function copyText(t) { try { if (IS_APP && NB.copy) NB.copy(t); else await navigator.clipboard.writeText(t); toast('已複製'); } catch (e) { toast('無法複製'); } }

/* ---------- 主題配色（與網頁擷取相同：底色維持大地色，只換重點色） ---------- */
const PALETTES = {
  earth: {name: '大地棕', sw: '#a2613a', sd: '#e0a066'},
  moss: {name: '苔蘚綠', sw: '#5a7a44', sd: '#a8c787', l: {accent: '#5a7a44', 'accent-2': '#47622f'}, d: {accent: '#a8c787', 'accent-2': '#bcd69e', 'accent-fg': '#1a2410'}},
  teal: {name: '青瓷', sw: '#3f7a74', sd: '#86c4bb', l: {accent: '#3f7a74', 'accent-2': '#30625d'}, d: {accent: '#86c4bb', 'accent-2': '#9fd3cb', 'accent-fg': '#0d2421'}},
  indigo: {name: '靛藍', sw: '#3f6185', sd: '#97b7dc', l: {accent: '#3f6185', 'accent-2': '#304d6c'}, d: {accent: '#97b7dc', 'accent-2': '#adc7e6', 'accent-fg': '#0f1d2c'}},
  plum: {name: '紫藤', sw: '#6e5896', sd: '#b9a6e0', l: {accent: '#6e5896', 'accent-2': '#59467c'}, d: {accent: '#b9a6e0', 'accent-2': '#cabbe9', 'accent-fg': '#1e1430'}},
  rose: {name: '玫瑰', sw: '#a94f66', sd: '#eba0b2', l: {accent: '#a94f66', 'accent-2': '#8d3f54'}, d: {accent: '#eba0b2', 'accent-2': '#f2b5c3', 'accent-fg': '#2c0f17'}},
  amber: {name: '琥珀', sw: '#9a6b12', sd: '#e3b55a', l: {accent: '#9a6b12', 'accent-2': '#7e570d'}, d: {accent: '#e3b55a', 'accent-2': '#ecc679', 'accent-fg': '#2a1d04'}},
  ink: {name: '墨黑', sw: '#3f3a34', sd: '#ddd2c2', l: {accent: '#3f3a34', 'accent-2': '#2c2824'}, d: {accent: '#ddd2c2', 'accent-2': '#ebe2d5', 'accent-fg': '#1e1a15'}}
};
const isDark = () => S.theme === 'dark' || (S.theme === 'auto' && window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches);
let palStyle;
function applyTheme() {
  const root = document.documentElement, dark = isDark();
  root.setAttribute('data-theme', dark ? 'dark' : 'light'); root.setAttribute('data-face', S.skin === 'flat' ? 'flat' : 'd3');
  const p = PALETTES[S.palette] || PALETTES.earth, vars = (dark ? p.d : p.l) || {};
  if (!palStyle) { palStyle = document.createElement('style'); document.head.appendChild(palStyle); }
  palStyle.textContent = ':root:root{' + Object.keys(vars).map(k => '--' + k + ':' + vars[k]).join(';') + '}';
  root.style.setProperty('--ui', (S.scale || 100) / 100);
  const bg = dark ? '#1d1812' : '#efe5d3';
  const m = $('meta[name=theme-color]'); if (m) m.content = bg;
  try { if (IS_APP && NB.setBars) NB.setBars(bg, !dark); } catch (e) {}
}
if (window.matchMedia) matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => applyTheme());

/* ---------- 底部面板、對話框 ---------- */
const sheets = [];
/* 關閉的 ✕：畫成線條，永遠在按鈕正中央 */
const XI = '<svg class="xi" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" aria-hidden="true"><path d="M6.500 6.500l11 11M17.500 6.500l-11 11"/></svg>';
/* 要做決定的視窗：點旁邊或按返回都不會關，只會晃一下提醒，要按按鈕才算 */
const shNudge = w => { const s = w.querySelector('.sheet,.dlg'); if (!s) return; s.classList.remove('nudge'); void s.offsetWidth; s.classList.add('nudge'); buzz(18); };
function sheet(o) {
  const w = el(`<div class="shWrap"><div class="shBg"></div><div class="sheet ${o.full ? 'full' : ''}"><div class="shHead"><b class="shTitle"></b><span class="shTools row"></span><button class="ic shX" aria-label="關閉">${XI}</button></div><div class="shBody"></div>${o.foot ? '<div class="shFoot"></div>' : ''}</div></div>`);
  $('.shTitle', w).textContent = o.title || '';
  const body = $('.shBody', w); if (typeof o.html === 'string') body.innerHTML = o.html; else if (o.html) body.append(o.html);
  if (o.foot) $('.shFoot', w).innerHTML = o.foot;
  const me = {el: w, body, foot: $('.shFoot', w), tools: $('.shTools', w), closed: false,
    title(t) { $('.shTitle', w).textContent = t; },
    close() { if (me.closed) return; me.closed = true; const i = sheets.indexOf(me); if (i >= 0) sheets.splice(i, 1); w.classList.remove('on'); setTimeout(() => w.remove(), 260); if (o.onClose) o.onClose(); }};
  if (o.hold) { me.back = () => { shNudge(w); return true; }; } $('.shBg', w).onclick = () => o.hold ? shNudge(w) : me.close(); $('.shX', w).onclick = () => me.close();
  /* 先讓呼叫的地方把內容放進去、畫好，下一個畫格才開始滑上來，避免滑動時畫面破碎閃爍 */
  document.body.append(w); sheets.push(me); requestAnimationFrame(() => requestAnimationFrame(() => { if (!me.closed) w.classList.add('on'); })); return me;
}
function ask(msg, okLabel, danger, noLabel) {
  return new Promise(res => { let done = false;
    const w = el(`<div class="shWrap center"><div class="shBg"></div><div class="dlg"><p></p><div class="row"><button class="btn ghost" data-a="0">取消</button><button class="btn ${danger ? 'danger' : 'pri'}" data-a="1"></button></div></div></div>`);
    { /* 問句放大當標題，說明放在下一行 */ const m = String(msg).match(/^([^\n？?]*[？?]|[^\n]*(?=\n))\s*([\s\S]*)$/); $('p', w).innerHTML = m ? `<b class="dq">${esc(m[1])}</b>${esc(m[2])}` : esc(msg); } $('[data-a="1"]', w).textContent = okLabel || '確定'; if (noLabel) $('[data-a="0"]', w).textContent = noLabel;
    const me = {el: w, closed: false, close(v) { if (done) return; done = true; me.closed = true; const i = sheets.indexOf(me); if (i >= 0) sheets.splice(i, 1); w.classList.remove('on'); setTimeout(() => w.remove(), 220); res(!!v); }};
    $('.shBg', w).onclick = () => me.close(false); $$('button', w).forEach(b => b.onclick = () => me.close(b.dataset.a === '1'));
    document.body.append(w); w.offsetHeight; w.classList.add('on'); sheets.push(me); });
}
function askText(msg, val, ph) {
  return new Promise(res => { let done = false;
    const w = el(`<div class="shWrap center"><div class="shBg"></div><div class="dlg"><p></p><input style="margin-bottom:1rem"><div class="row"><button class="btn ghost" data-a="0">取消</button><button class="btn pri" data-a="1">確定</button></div></div></div>`);
    $('p', w).textContent = msg; const inp = $('input', w); inp.value = val || ''; inp.placeholder = ph || '';
    const me = {el: w, closed: false, close(v) { if (done) return; done = true; me.closed = true; const i = sheets.indexOf(me); if (i >= 0) sheets.splice(i, 1); w.classList.remove('on'); setTimeout(() => w.remove(), 220); res(v); }};
    $('.shBg', w).onclick = () => me.close(null); $$('button', w).forEach(b => b.onclick = () => me.close(b.dataset.a === '1' ? inp.value : null));
    inp.addEventListener('keydown', e => { if (e.key === 'Enter' && !e.isComposing) me.close(inp.value); });
    document.body.append(w); w.offsetHeight; w.classList.add('on'); sheets.push(me); setTimeout(() => inp.focus(), 250); });
}
const blobB64 = blob => new Promise((res, rej) => { const fr = new FileReader(); fr.onload = () => res(String(fr.result).split(',')[1] || ''); fr.onerror = () => rej(fr.error); fr.readAsDataURL(blob); });
async function saveFile(name, blob) {
  if (IS_APP && NB.saveBegin) { if (!NB.saveBegin(name, blob.type || 'application/octet-stream')) throw new Error('無法建立檔案'); const CH = 3 * 256 * 1024;
    for (let o = 0; o < blob.size; o += CH) { if (!NB.saveChunk(await blobB64(blob.slice(o, o + CH)))) throw new Error('寫入檔案失敗'); } const p = NB.saveEnd(); if (!p) throw new Error('儲存檔案失敗'); return p; }
  const u = URL.createObjectURL(blob), a = document.createElement('a'); a.href = u; a.download = name; document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 5000); return name;
}
/* 選檔案（Excel、PDF、圖片、音訊…） */
function pickFile(accept, multi) { return new Promise(res => { const f = $('#filePick'); f.accept = accept || '*/*'; f.multiple = !!multi; f.value = ''; let done = false;
  f.onchange = () => { done = true; res([...f.files]); }; f.oncancel = () => { if (!done) res([]); }; f.click(); }); }

/* ---------- 全 App：橫向捲動的分類列，在畫面重畫時保留捲動位置，不要每次跳回最前面 ----------
   （地點地圖、選店家、點餐、記帳類別、常用紀錄…都會用 innerHTML 重畫，這裡統一處理） */
(() => { const D = Object.getOwnPropertyDescriptor(Element.prototype, 'innerHTML'); if (!D || !D.set) return;
  const SEL = '#chips,.amChips,.psChips,.ordCats,.mcats,.acPar,.acTpl,.chipRow,.regBar .seg,.thumbs,.ebImgs,.pal,.dkSeg,.catRow,.hScroll';
  const key = e => (e.id ? '#' + e.id : String(e.className || '').split(/\s+/)[0]);
  Object.defineProperty(Element.prototype, 'innerHTML', {configurable: true, enumerable: D.enumerable, get() { return D.get.call(this); },
    set(v) { let keep = null; if (this.isConnected && this.firstElementChild) { const L = this.querySelectorAll(SEL); if (L.length) { const cnt = {}; keep = []; L.forEach(e => { const k = key(e), i = cnt[k] = (cnt[k] || 0) + 1; if (e.scrollLeft > 0) keep.push([k, i, e.scrollLeft]); }); } }
      D.set.call(this, v);
      if (keep && keep.length) { const cnt = {}, N = {}; this.querySelectorAll(SEL).forEach(e => { const k = key(e), i = cnt[k] = (cnt[k] || 0) + 1; N[k + '#' + i] = e; });
        keep.forEach(([k, i, x]) => { const e = N[k + '#' + i]; if (!e) return; e.scrollLeft = x; const on = e.querySelector('.on'); if (on && (on.offsetLeft < e.scrollLeft || on.offsetLeft + on.offsetWidth > e.scrollLeft + e.clientWidth)) e.scrollLeft = on.offsetLeft - e.clientWidth / 2 + on.offsetWidth / 2; }); } }}); })();
