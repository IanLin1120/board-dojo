/* ============================================================
   大富翁 v3.8.1：擲骰提示直接說能不能收購、地契卡（玩家頁、選地點共用）
   ============================================================ */
/* 擲 v 點會停在哪、付完過路費（用現在的現金算）能不能收購。經過起點時先把薪水、利息、閒錢稅算進去；算完全部還原 */
MOD.peek = (g, p, v) => { const N = g.T.length, i = (p.pos + v) % N, x = g.T[i], c0 = p.cash, l0 = p.laps, R = {x, i, st: ''}, O = x.own >= 0 && x.own !== p.i ? g.P[x.own] : null, o0 = O && O.cash;
  try { if (p.pos + v >= N) { p.laps++; const s = MOD.salary(g, p, i === 0); p.cash += s + (p.id === 'bo' ? Math.min(MOD.skAmt(p), Math.round(p.cash * MOD.skP.bo / 10) * 10) : 0); p.cash += MOD.lateB(g, p); if (p.laps < g.o.lap && p.hd >= 1 && p.cash > MOD.safe(g, p) && (p.inv || 0) < p.cash * MOD.HD.min) p.cash -= Math.max(0, MOD.hdTax(g, p, p.hd)); }
    if (x.t !== 'prop') return R; if (x.own < 0) { R.cost = MOD.buyPrice(g, x, p); R.st = p.cash >= R.cost ? 'buy' : 'buy0'; return R; }
    if (x.own === p.i) { R.st = x.lv >= 5 ? 'me' : p.cash >= (R.cost = MOD.bcost(g, x, p)) ? 'up' : 'up0'; return R; }
    let r = MOD.rent(g, x, p); const nf = !r ? 'zero' : p.items.includes('free') ? 'free' : ''; if (nf) { /* 不用付的時候也能收購 */ R.st = nf; if (!O.out && x.lv < 5 && !(x.angel > 0) && !MOD.tk1(p) && p.cash >= (R.cost = MOD.tkC(g, p, x))) R.st = nf + 'T'; return R; } if (p.items.includes('half')) r = Math.round(r / 2 / 10) * 10; R.rent = r; p.cash -= r; O.cash += r;
    R.st = p.cash < 0 ? 'poor' : x.lv >= 5 ? 'mark' : x.angel > 0 ? 'angel' : MOD.tk1(p) ? p.shield > 0 && p.cash + r >= (R.cost = MOD.tkC(g, p, x)) ? 'shT' : 'lap1' : p.cash >= (R.cost = MOD.tkC(g, p, x)) ? 'take' : 'take0'; return R; } finally { p.cash = c0; p.laps = l0; if (O) O.cash = o0; } };
/* 提示固定一行：擲 2 停在佛羅倫斯｜小滿 大樓｜付完可收購｜🎯82% */
MO.HTX = {buy: ['ok', '買得起'], buy0: ['no', '錢不夠買'], me: ['', ''], up: ['ok', '可升級'], up0: ['no', '錢不夠升級'], zero: ['ok', '免過路費'], free: ['ok', '會用免租卡'], zeroT: ['ok', '免付，可收購'], freeT: ['ok', '免租卡，可收購'], poor: ['bad', '不夠付過路費'], mark: ['mk', '不能收購'], angel: ['mk', '不能收購'], lap1: ['mk', '第一圈不能收購'], shT: ['ok', '用防護罩可收購'], take: ['ok', '付完可收購'], take0: ['no', '付完不夠收購']};
MO.hintLn = (P, q, dst) => { if (q.aim < 0) return MO.parHint(P, q); if (!dst) return '先選點數再擲骰，指針停在正中央最容易擲中'; const g = MO.g, k = MOD.peek(g, P, q.aim), x = dst, [c, t] = MO.HTX[k.st] || ['', '']; return `<span class="hN">擲 <b>${q.aim}</b> 停在<strong>${esc(MOD.tname(x))}</strong></span>${x.t === 'prop' ? `<span class="hO${x.own < 0 ? ' sale' : ''}" style="--pc:${x.own < 0 ? '#b9a27e' : MO.PC[x.own]}">${x.own < 0 ? `待售 $${n$(k.cost)}` : `${x.own === P.i ? '你的' : esc(MO.cn(x.own))} ${x.lv >= 5 ? '🏆' : ''}${MOD.LVN[x.lv]}`}</span>` : ''}${t ? `<em class="${c}">${t}</em>` : ''}<span class="hP">🎯${Math.round(MOD.ctl(g, P, 1) * 100)}%${P.combo ? `🔥${P.combo}` : ''}</span>`; };
{ const b0 = MO.bar; MO.bar = () => { b0(); const B = MO.el && $('.moB', MO.el); if (B && $('.moHint', B)) MO.fit(B); }; }

/* ---------- 地契卡：色帶＋立體地標＋金框，跟玩家卡同一套 ---------- */
MO.deedImg = x => { const k = MO.i3key && MO.i3key(MO.g, x), c = k && MO.i3c[k]; return c ? `<img src="${c.u || (c.u = c.toDataURL())}" alt="">` : `<i>${x.t === 'prop' ? '🏠' : MOD.ICON[x.t] || ''}</i>`; };
MO.deed = x => { const g = MO.g, r = MOD.row(g, x), tg = [x.gold > 0 && '📜', x.fest > 0 && '🎉', x.angel > 0 && '😇'].filter(Boolean).join(''); return `<button class="moDd${x.lv >= 5 ? ' top' : ''}" data-ti="${x.i}" style="--gc:${MOD.GC[x.g]}"><span class="dI">${MO.deedImg(x)}</span>${tg ? `<span class="dT">${tg}</span>` : ''}<b data-fit="1">${esc(x.n)}</b><span class="dL"><u>${[1, 2, 3, 4, 5].map(l => `<i class="${l <= x.lv ? 'on' : ''}"></i>`).join('')}</u>${MOD.LVN[x.lv]}</span><span class="dR"><small>過路費</small><strong data-fit="1">$${n$(MOD.rent(g, x))}</strong></span><span class="dF" data-fit="1"><span>價值 $${n$(MOD.value(x))}</span>${r.k > 1 ? `<span>連 ${r.k} 塊 ×${r.m}</span>` : ''}</span></button>`; };
/* 小張的：選地點用（道具、飛機、賣地…） */
MO.deedS = i => { const g = MO.g, x = g.T[i], p = x.t === 'prop'; return `<button class="moDd s${p && x.lv >= 5 ? ' top' : ''}" data-t="${i}" style="--gc:${p ? MOD.GC[x.g] : '#a9927a'}"><span class="dI">${MO.deedImg(x)}</span><b data-fit="1">${esc(MOD.tname(x))}</b><span class="dO" data-fit="1" ${p && x.own >= 0 ? `style="--pc:${MO.PC[x.own]}"` : ''}>${p ? x.own >= 0 ? `<i></i>${esc(MO.cn(x.own))}・${MOD.LVN[x.lv]}` : `待售 $${n$(MOD.buyPrice(MO.g, x))}` : '特殊格'}</span></button>`; };
MO.info = p => { const g = MO.g, L = g.T.filter(x => x.t === 'prop' && x.own === p.i).sort((a, b) => MOD.rent(g, b) - MOD.rent(g, a)), sk = MOD.SK[p.id], pv = L.reduce((s, x) => s + MOD.value(x), 0), sh = sheet({title: `${MO.cn(p.i)}${p.i === MO.mine() ? '（你）' : ''}`}), safe = MOD.safe(g, p);
  sh.body.innerHTML = `<div class="moIf" style="--pc:${MO.PC[p.i]}"><div class="iH"><span class="iA">${chib(p.id, p.out ? 'cry' : 'n')}</span><div class="iW"><small>資產</small><strong>$${n$(MOD.worth(g, p))}</strong></div><div class="iG"><span>🏠 ${L.length}</span><span>🏁 第 ${p.laps + 1} 圈</span></div></div>
  <div class="moOs"><span><small>現金</small><b data-fit="1">$${n$(p.cash)}</b></span><u>＋</u><span><small>地產</small><b data-fit="1">$${n$(pv)}</b></span><u>－</u><span><small>貸款</small><b data-fit="1">$${n$(p.loan || 0)}</b></span></div>
  ${MO.stBox(p)}
  <div class="iR"><i>🌟</i><span><b>${sk[0]}</b>${sk[1]}</span></div>
  ${MOD.VKD && MOD.VKD[p.veh] ? `<div class="iR"><i>${(MOD.vn(p.veh) || [])[1]}</i><span><b>${(MOD.vn(p.veh) || [])[2]}・${MOD.VKD[p.veh].n}</b>${MOD.vkT(p.veh)}</span></div>` : ''}
  <div class="iR"><i>💤</i><span><b>閒錢稅</b>現金超過 $${n$(safe)} 才會課，這圈已投資 $${n$(p.inv || 0)}${p.hd ? `<em>已警告，下次課 ${Math.round(MOD.HD.r[Math.min(3, p.hd)] * 100)}%</em>` : ''}</span></div>
  ${MO.itRow(p)}</div>
  <div class="moDh"><b>地契</b><small>${L.length ? `${L.length} 張・點一下看各級過路費` : ''}</small></div>${L.length ? `<div class="moDg">${L.map(MO.deed).join('')}</div>` : '<div class="moDe">還沒有地產</div>'}`;
  sh.body.onclick = e => { const b = e.target.closest('[data-ti]'); if (b) MO.tileInfo(+b.dataset.ti); }; const f = () => MO.fit(sh.body); f(); requestAnimationFrame(f); };
/* 大富翁的視窗打開後，放不下的金額自動縮小 */
{ const ft = () => { const s = sheets[sheets.length - 1]; if (s && s.body) { const f = () => MO.fit(s.body); f(); requestAnimationFrame(f); } }; for (const k of ['tileInfo', 'owners', 'choose']) { const o = MO[k]; MO[k] = (...a) => { const r = o.apply(MO, a); ft(); return r; }; } }
