/* ============================================================
   環遊地王 v3.7 版面：四張直式玩家卡、金額完整顯示、文字自動縮到放得下、
   底下的 3D 地圖位置對應新的格子、地板改成霧面
   ============================================================ */
/* 文字放不下就縮小字級，永遠不會變成「…」 */
MO.fit = root => { if (!root) return; root.querySelectorAll('[data-fit]').forEach(e => { e.style.fontSize = ''; for (let k = 0; k < 4 && e.scrollWidth > e.clientWidth + .5; k++) { const f = parseFloat(getComputedStyle(e).fontSize); e.style.fontSize = Math.max(8, f * Math.min(.97, e.clientWidth / e.scrollWidth * .99)).toFixed(2) + 'px'; } }); };
{ const dr = MO.draw; MO.draw = (...a) => { const r = dr(...a); const e = MO.el; if (e) { const T = $('.moT', e); if (T) { const b = $('b', T), s = $('small', T); b.dataset.fit = s.dataset.fit = 1; } MO.fit(e); } return r; }; }
/* ---------- 底下的立體地圖：每一格對到真正的地理位置（格子變少後要重新對） ---------- */
MO.geoS = g => { const K = MOD.KEEP[g.o.map], M = MMAP[g.o.map]; if (!K || !M || g.T.length === M.S.length && !(g.rv >= 37)) return null; const S = M.S, ix = g.T.map(x => x.t === 'go' ? S.findIndex(s => s[4] === 'go') : x.t === 'prop' ? S.findIndex(s => s[2] === x.n) : -1), n = ix.length; if (ix.some((v, i) => v < 0 && (g.T[i].t === 'prop' || g.T[i].t === 'go'))) return null;
  return ix.map((v, i) => { if (v >= 0) return S[v]; let a = i, b = i, da = 0, db = 0; while (ix[a] < 0) { a = (a - 1 + n) % n; da++; } while (ix[b] < 0) { b = (b + 1) % n; db++; } const A = S[ix[a]], B = S[ix[b]], t = da / (da + db), lim = Math.hypot(A[0] - B[0], A[1] - B[1]); return [A[0] + (B[0] - A[0]) * t + (lim < .001 ? .1 * t : 0), A[1] + (B[1] - A[1]) * t, '', '', g.T[i].t]; }); };
{ const L5 = MO.lay5; MO.lay5 = function (g) { const M = MMAP[g.o.map], S2 = MO.geoS(g); if (!S2) return L5.apply(this, arguments); const S0 = M.S; M.S = S2; try { return L5.apply(this, arguments); } finally { M.S = S0; } }; }
/* 畫面中心由 MO.cam 裡的 MO.vIns 統一計算，舊的那套不再用（兩套會互相蓋掉） */
MO.off = () => {};
