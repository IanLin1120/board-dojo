/* ============================================================
   v3.44 開放原始碼授權：用到的元件、作者、原始碼位置和授權全文，離線也看得到
   ============================================================ */
const LIC = {T: __LIC__,
  /* 授權：代號 → [顯示的名稱, 一句話說明] */
  K: {gpl: ['GPL-3.0', '可以自由使用、修改和散布；散布時要附上原始碼和同一份授權。'], mit: ['MIT', '可以自由使用、修改和散布；要保留版權聲明。'], apa: ['Apache-2.0', '可以自由使用、修改和散布；要保留版權聲明和授權。'], isc: ['ISC', '可以自由使用、修改和散布；要保留版權聲明。'], cc0: ['CC0-1.0', '作者放棄著作權，任何人都能自由使用。'], nc: ['限非商業使用', '只能用在非商業用途。棋樂無窮永久免費、沒有廣告，符合這個條件。'], ncb: ['CC BY-NC 4.0', '標示作者後可以自由使用，但只限非商業用途。棋樂無窮永久免費、沒有廣告，符合這個條件。']},
  /* 名稱、用途、授權、版權、版本、原始碼、說明、授權全文 */
  L: [['棋類引擎', '每個引擎都是獨立的程式，原始碼沒有修改', [
    ['Stockfish', '西洋棋', 'gpl', 'Copyright (C) 2004-2025 The Stockfish developers', 'sf_17.1', 'https://github.com/official-stockfish/Stockfish/tree/sf_17.1'],
    ['Pikafish', '象棋', 'gpl', 'Copyright (C) 2004-2026 The Stockfish developers、The Pikafish developers', 'f1b2208', 'https://github.com/official-pikafish/Pikafish/tree/f1b2208ba7fb92f72d5e36f40e17ccf1187fbde0'],
    ['Pikafish 神經網路檔', '象棋', 'nc', 'The Pikafish developers', 'master-net', 'https://github.com/official-pikafish/Networks'],
    ['Fairy-Stockfish', '將棋和其他棋類', 'gpl', 'Copyright (C) 2018-2022 Fabian Fichter、The Stockfish developers', '4779441', 'https://github.com/fairy-stockfish/Fairy-Stockfish/tree/4779441312a5ddfbee5e340ce46a6b95d23cd421'],
    ['KataGo', '圍棋（程式和神經網路檔）', 'mit', 'Copyright 2025 David J Wu ("lightvector") and/or other authors', 'v1.18.2', 'https://github.com/lightvector/KataGo/tree/v1.18.2', 'kg'],
    ['Edax', '黑白棋（程式和評估檔）', 'gpl', 'Copyright 1998-2026 Richard Delorme、Toshihiko Okuhara', '4.7', 'https://github.com/abulmo/edax-reversi/tree/786421f355219ade872ce7285c1cab1eaf67836a'],
    ['Rapfi', '五子棋', 'gpl', 'Copyright (C) 2022 Rapfi developers', '1387d11', 'https://github.com/dhbloo/rapfi/tree/1387d11312190ec66665d361ff07a7c70221b78a'],
    ['Rapfi 神經網路檔', '五子棋', 'cc0', 'dhbloo', '7eeb19b', 'https://github.com/dhbloo/rapfi-networks/tree/7eeb19b55219a48138756293f92211a1539bab4d']]],
   ['角色語音', 'App 裡只有合成好的聲音，不含模型', [
    ['Kokoro-82M v1.1-zh', '國語語音', 'apa', 'hexgrad', 'v1.1-zh', 'https://github.com/hexgrad/kokoro'],
    ['ZipVoice', '國語語音', 'apa', 'k2-fsa', 'zh-en-emilia', 'https://github.com/k2-fsa/ZipVoice'],
    ['Meta MMS-TTS', '台語語音', 'ncb', 'Meta Platforms, Inc.', 'mms-tts-nan', 'https://huggingface.co/facebook/mms-tts-nan'],
    ['OpenVoice V2', '台語角色的音色', 'mit', 'Copyright 2024 MyShell.ai', 'V2', 'https://github.com/myshell-ai/OpenVoice']]],
   ['畫面和工具', '包在 App 的介面裡', [
    ['three.js', '3D 畫面', 'mit', 'Copyright © 2010-2024 three.js authors', 'r170', 'https://github.com/mrdoob/three.js/tree/r170'],
    ['Lucide', '線條圖示', 'isc', 'Copyright (c) 2026 Lucide Icons and Contributors', '1.95.0', 'https://github.com/lucide-icons/lucide', 'luc'],
    ['jsQR', '掃描 QR Code', 'apa', 'cozmo', '1.4.0', 'https://github.com/cozmo/jsQR'],
    ['QR Code Generator', '產生 QR Code', 'mit', 'Copyright (c) 2009 Kazuhiko Arase', '', 'https://github.com/kazuhikoarase/qrcode-generator'],
    ['mp4-muxer', '輸出影片', 'mit', 'Copyright (c) 2023 Vanilagy', '5.2.2', 'https://github.com/Vanilagy/mp4-muxer'],
    ['NSFWJS', '檢查不當圖片', 'mit', 'Copyright (c) 2019 Infinite Red, Inc.', '4.3.0', 'https://github.com/infinitered/nsfwjs', 'nsfw']]]],
  mit: c => `MIT License\n\n${c}\n\nPermission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:\n\nThe above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.\n\nTHE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.`,
  /* 全文：App 裡有就直接看，沒有的（CC 系列、非商業說明）開官方網頁 */
  text(x) { return x[6] ? LIC.T[x[6]] : x[2] === 'mit' ? LIC.mit(x[3]) : LIC.T[x[2]] || ''; },
  web: {cc0: 'https://creativecommons.org/publicdomain/zero/1.0/legalcode', ncb: 'https://creativecommons.org/licenses/by-nc/4.0/legalcode', nc: 'https://github.com/official-pikafish/Networks'},
  full(n, t) { const sh = sheet({title: n, full: true, html: '<div class="licT"></div>'}); /* 原文固定寬度斷行，手機上會變得參差不齊：同一段接起來，字一個都沒少 */ $('.licT', sh.body).textContent = t.split(/\n\s*\n/).map(p => p.replace(/\s*\n\s*/g, ' ').trim()).join('\n\n'); return sh; },
  item(x) { const k = LIC.K[x[2]], t = LIC.text(x), sh = sheet({title: x[0], html: `<div class="licI"><span class="licB">${k[0]}</span><p>${k[1]}</p><dl><dt>用在</dt><dd>${esc(x[1])}</dd>${x[4] ? `<dt>版本</dt><dd>${esc(x[4])}</dd>` : ''}<dt>版權</dt><dd>${esc(x[3])}</dd></dl></div>`, foot: `<button class="btn" data-l="t">授權全文</button><button class="btn pri" data-l="s">原始碼</button>`});
    sh.foot.classList.add('licF'); sh.foot.onclick = e => { const b = e.target.closest('[data-l]'); if (!b) return; thud(12); if (b.dataset.l === 's') openUrl(x[5]); else if (t) LIC.full(k[0], t); else openUrl(LIC.web[x[2]]); }; return sh; },
  open() { const sh = sheet({title: '開放原始碼授權', full: true, html: `<div class="licW"><div class="callout">棋樂無窮永久免費、沒有廣告，也沒有內購。感謝以下開源專案的作者。</div>${LIC.L.map(([n, d, L], i) => `<div class="setG"><h3>${n}</h3><p class="licD">${d}</p><div class="setC">${L.map((x, j) => `<button class="setR" data-li="${i},${j}"><div class="t"><b>${esc(x[0])}</b><small>${esc(x[1])}</small></div><span class="licB">${LIC.K[x[2]][0]}</span><span class="chev">›</span></button>`).join('')}</div></div>`).join('')}</div>`});
    sh.body.onclick = e => { const b = e.target.closest('[data-li]'); if (!b) return; thud(12); const [i, j] = b.dataset.li.split(',').map(Number); LIC.item(LIC.L[i][2][j]); }; return sh; }
};
