/* ============================================================
   v3.28（一）：道具欄三格一排、選顏色／選點數的選單重新排版、地震改用地震的圖示
   選項的 key 和順序都沒變，線上、回放照舊
   ============================================================ */
/* ---------- 選單：第四個欄位放自己排版的內容 ---------- */
{ const c0 = MO.chHTML; MO.chHTML = (t, sub, L) => { if (!L.some(o => o[3])) return c0(t, sub, L); const R = L.filter(o => o[3]), O = L.filter(o => !o[3]);
    return `${sub ? `<div class="moQ pkH">${sub}</div>` : ''}<div class="pkL ${R[0][4] || ''}">${R.map(o => `<button class="pkR ${o[2] || ''}" data-c="${o[0]}">${o[3]}</button>`).join('')}</div><div class="btnCol pkX">${O.map(([k, n, c]) => `<button class="btn block ${c || ''}" data-c="${k}">${n}</button>`).join('')}</div>`; }; }
/* 地震：一組一行，看得到這一區每一塊地是誰的、蓋到幾級 */
MO.grpRow = (k, p) => { const g = MO.g, G = MOD.group(g, k), me = p ? p.i : MO.mine(), hit = x => x.lv > 0 && x.lv < 5, mine = G.filter(x => x.own === me && hit(x)).length, foe = G.filter(x => x.own >= 0 && x.own !== me && hit(x)).length;
  const cell = x => { const o = x.own >= 0 ? g.P[x.own] : null; return `<span class="pkC${o && o.i === me ? ' me' : ''}${hit(x) ? '' : ' no'}" style="--pc:${o ? MO.PC[o.i] : '#cbb89c'}"><b data-fit="1">${esc(x.n)}</b><i>${o ? `<em>${chib(o.id, 'n')}</em><u>${x.lv ? MOD.LVN[x.lv] : '空地'}</u>` : '<u>沒人買</u>'}</i></span>`; };
  return `<span class="pkS" style="--gc:${MOD.GC[k]}"></span><span class="pkB"><span class="pkT">${foe ? `<q>對手 ${foe} 間</q>` : ''}${mine ? `<q class="me">你的 ${mine} 間</q>` : ''}${!foe && !mine ? '<q>沒有房子</q>' : ''}</span><span class="pkG" data-n="${G.length}">${G.map(cell).join('')}</span></span>`; };
/* 遙控骰子：每一個點數會停在哪裡 */
MO.numRow = (p, n) => { const g = MO.g, x = g.T[(p.pos + n) % g.T.length], o = x.t === 'prop' && x.own >= 0 ? g.P[x.own] : null, s = x.t !== 'prop' ? '特殊格' : !o ? '待售' : o === p ? `你的・${MOD.LVN[x.lv]}` : `要付 $${n$(MOD.rent(g, x))}`; return `<span class="pkN">${n}</span><span class="pkM"><b data-fit="1">${esc(MOD.tname(x))}</b><small data-fit="1">${s}</small></span>${o ? `<em style="--pc:${MO.PC[o.i]}">${chib(o.id, 'n')}</em>` : ''}`; };
{ const t0 = MO.target; MO.target = async function (p, I) { const g = MO.g, N = g.T.length;
    if (I.tg === 'grp') { const G = [...new Set(g.T.filter(x => x.t === 'prop' && x.lv > 0 && x.lv < 5).map(x => x.g))]; if (!G.length) { toast('現在沒有房子可以震'); return undefined; } const v = await MO.choose(`${I.i} 地震：選一個區`, '整區的房子少一級，地標不受影響', G.map(k => [String(k), MOD.group(g, k).map(x => x.n).join('、'), '', MO.grpRow(k, p)]).concat([['x', '取消']])); return v === 'x' ? undefined : +v; }
    if (I.tg === 'num') { const n = g.o.dice, L = Array.from({length: n === 1 ? 6 : 11}, (_, i) => [String(i + n), `${i + n}（${MOD.tname(g.T[(p.pos + i + n) % N])}）`, '', MO.numRow(p, i + n), 'two']); const v = await MO.choose(`${I.i} 遙控骰子：要擲幾點？`, '', L.concat([['x', '取消']])); return v === 'x' ? undefined : +v; }
    return t0.call(this, p, I); }; }
/* 地震用地震的圖（裂開的房子），不是火山 */
if (MO.DZ && MO.DZ.quake) MO.DZ.quake[0] = '🏚️';
/* ---------- 玩家資產：道具標題在上面，三格一樣大排在下面 ---------- */
MO.itRow = p => `<div class="iR iT3"><i>🎒</i><span><b>道具</b><small>${p.items.length}／3</small></span><div class="iT">${[0, 1, 2].map(k => { const I = p.items[k] && MOD.it(p.items[k]); return I ? `<q>${E3.img(E3.item(I.id)) || `<i>${I.i}</i>`}<b>${I.n}</b></q>` : '<q class="no"><b>空位</b></q>'; }).join('')}</div></div>`;

/* ---------- 計分卡：頭像、名字、分數置中，領先的人有皇冠；所有遊戲共用同一塊 ---------- */
const SCB = { PC: ['#d9433b', '#2f7fd8', '#3a9d53', '#d99a22'],
  /* rows：{id 角色, n 名字, v 分數, s 小字, me}；o.plus 正數前面加「＋」、o.fmt 數字怎麼寫 */
  html(rows, o) { o = o || {}; const f = o.fmt || nK, V = rows.map(r => +r.v || 0), mx = Math.max(...V), mn = Math.min(...V), lead = mx > mn;
    return `<div class="sb28${o.c ? ' ' + o.c : ''}" data-n="${rows.length}">${rows.map((r, i) => { const v = V[i], top = lead && v === mx; return `<div class="sc28 ${v > 0 ? 'up' : v < 0 ? 'dn' : 'zr'}${top ? ' top' : ''}${r.me ? ' me' : ''}" style="--pc:${SCB.PC[(r.i == null ? i : r.i) % 4]}"><span class="sa28">${top ? E3.img('mega', 'cw') : ''}<i>${chib(r.id, top ? 'joy' : v < 0 && v === mn ? 'sad' : 'n')}</i></span><b data-fit="1">${esc(r.n)}</b><em data-fit="1">${o.plus !== 0 && v > 0 ? '+' : ''}${f(v)}</em>${r.s ? `<small data-fit="1">${r.s}</small>` : ''}</div>`; }).join('')}</div>`; },
  /* 放不下就縮小，而且四個人的分數、名字各自用同一個字級 */ fit(r) { const g = () => { MO.fit(r); for (const t of ['em', 'b', 'small']) { const L = [...r.querySelectorAll('.sc28>' + t)]; if (L.length < 2) continue; const m = Math.min(...L.map(e => parseFloat(getComputedStyle(e).fontSize))); L.forEach(e => { e.style.setProperty('font-size', m + 'px', 'important'); }); } }; g(); requestAnimationFrame(() => { r.querySelectorAll('.sc28>*').forEach(e => { e.style.fontSize = ''; }); g(); }); } };
/* 重畫的時候名字、分數放不下就自動縮小 */
{ const q = new MutationObserver(L => { for (const m of L) for (const n of m.addedNodes) if (n.nodeType === 1) { const b = n.matches('.sb28') ? n : n.querySelector('.sb28'); if (b) SCB.fit(b); } }); q.observe(document.body, {childList: true, subtree: true}); }

/* ---------- 保險：畫面上的圈圈轉超過 25 秒，下面補一句說明，不讓人以為當掉 ---------- */
{ const T0 = new WeakMap(); setInterval(() => { if (document.hidden) return; const n = Date.now(); for (const e of $$('.spin')) { if (!e.offsetWidth || e.classList.contains('mini')) { T0.delete(e); continue; } if (!T0.has(e)) T0.set(e, n); else if (n - T0.get(e) > 25000 && !(e.nextElementSibling && e.nextElementSibling.classList.contains('spL')) && !(e.parentElement && $('.bar', e.parentElement)) && !e.closest('button,.ntC,.lbSv')) e.after(el('<small class="spL">比平常久，可能是網路不穩，可以關掉等一下再試</small>')); } }, 3000); }

/* ---------- 結算卡：橫式文字多的時候，頭像縮小放到標題旁邊；還是放不下就讓說明那一塊自己捲 ---------- */
{ const e0 = PT.endCard; PT.endCard = function () { const r = e0.apply(this, arguments); PT.endFit(); return r; };
  PT.endFit = () => { const E = PT.el && $('.ptE>div', PT.el); if (!E) return; const f = () => { E.classList.remove('k1', 'k2'); if (!PT.el || !PT.el.classList.contains('land')) return; const a = $('.ptE1', E), b = $('.sb28', E), over = () => { const c = getComputedStyle(E), h = E.parentElement.clientHeight - parseFloat(getComputedStyle(E.parentElement).paddingTop) - parseFloat(getComputedStyle(E.parentElement).paddingBottom) - parseFloat(c.paddingTop) - parseFloat(c.paddingBottom) - 8; return a.scrollHeight + (b ? b.offsetHeight + 8 : 0) - h; }; if (over() > 0) E.classList.add('k1'); const o = over(); if (o > 0) { E.classList.add('k2'); a.style.maxHeight = Math.max(60, a.scrollHeight - o) + 'px'; } else a.style.maxHeight = ''; }; f(); requestAnimationFrame(f); }; addEventListener('resize', () => setTimeout(PT.endFit, 80)); }
/* 德州撲克：金額很大時，四顆按鈕的字一起縮小，不裁切 */
{ const d0 = PT.draw; PT.draw = function () { const r = d0.apply(this, arguments); if (PT.el && PT.k === 'te') { const B = [...$$('.teK>.btn', PT.el)]; if (B.length > 1) { B.forEach(b => { b.style.fontSize = ''; }); let f = parseFloat(getComputedStyle(B[0]).fontSize), n = 0; while (n++ < 8 && f > 11 && B.some(b => b.scrollWidth > b.clientWidth + .5)) { f *= .95; B.forEach(b => { b.style.fontSize = f + 'px'; }); } } } return r; }; }
