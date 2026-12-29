/* ============================================================
   v3.44 AI 認輸：確定救不回來就直接認輸，不讓你白白多走好幾手
   兩道關卡：(1) AI 自己覺得快輸了 (2) 用手上最強的引擎再確認一次。
   連續確認幾手才認輸；兩步內就要將死的，留給你親手將死
   ============================================================ */
const RSG = { NEED: 3, G: /^(go|xq|chess|sg)$/,
  /* 對方剩下的子力夠不夠贏（內建引擎看不出「理論和棋」，這裡擋掉） */
  can(s, side) { const g = s.g; if (g !== 'chess' && g !== 'xq') return true; const G = rulesOf(g); G.setFen(s.init.fen); s.mv.slice(0, s.i).forEach(u => { const m = G.fromUci(u); if (m) G.make(m); }); const b = G.fen().split(' ')[0], w = [], k = []; for (const c of b.replace(/[^a-zA-Z]/g, '')) (c < 'a' ? w : k).push(c.toLowerCase()); const F = side ? w : k, E = side ? k : w, n = (L, c) => L.filter(x => x === c).length;
    if (g === 'chess') return n(F, 'q') + n(F, 'r') + n(F, 'p') > 0 || n(F, 'b') > 1 || n(F, 'b') > 0 && n(F, 'n') > 0;
    const A = n(F, 'r') * 2 + n(F, 'n') + n(F, 'h') + n(F, 'c') + n(F, 'p') * .6, D = (n(E, 'a') + n(E, 'b') + n(E, 'e')) * .35; return A - D >= 1.4; },
  /* 分數 → 這一手算幾分。e = {s 分數（AI 的角度）, eng 有沒有用強的引擎} */
  cl(s, e) { const g = s.g, i = s.i, m = mateN(e.s); if (m && e.s < 0) return m <= 2 ? 0 : 1.5; const T = {chess: [550, 900, 16], xq: [700, 1200, 20], sg: [2400, 3800, 40]}[g], k = e.eng ? 1 : 1.35; if (!T || i < T[2] || e.s > -T[0] * k) return 0; return e.s <= -T[1] * k ? 1.5 : 1; },
  /* 圍棋：w 勝率、L 領先目數（AI 的角度）；M 還沒確定的地方加起來有幾目，D 目前落後幾目 */
  go(s, e, o) { const N = s.init.n * s.init.n, i = s.i; if (i < N * .3) return 0; if (!e.eng) return o && i > N * .42 && o.D > o.M * .5 + 6 ? 1 : 0;
    if (e.w > .02) return 0; if (o && i > N * .4 && o.D > o.M * .5 + 2) return 1.5; if (e.L < -N * .1) return e.w < .005 ? 1.5 : 1; if (i > N * .45 && e.L < -N / 30) return 1; return i > N * .5 && e.w < .01 && e.L < -2.5 ? 1 : 0; },
  async own(s, side, a) { const B = St.pos(s), f = side ? -1 : 1, o = a && a.eng && a.own ? {own: a.own, score: a.score + s.init.komi} : await Eng.call('go', 'own', {n: B.n, buf: B.buf.slice(), k: 260}); let M = 0; B.pts.forEach(p => { const v = Math.abs(o.own[p]); if (v < .8) M += 1 - v; }); return {M, D: -(o.score - s.init.komi) * f}; },
  /* 現在該不該認輸：回傳 null 或說明文字。a 是這個局面的分析（沒有就自己算） */
  async ask(q, side, x, a, ok) { const s = q.s, g = s.g, H = q.hp = q.hp || [0, 0]; if (q.me === 3 && q.rs === 0 || q.nr || !x || !/^(go|xq|chess|sg)$/.test(g)) return null; const N = g === 'go' ? s.init.n * s.init.n : 0;
    /* 圍棋初階的 AI 只看眼前，自己的勝率不準：看現成的分析，沒有就每三手請強的引擎看一次 */
    if (N ? s.i < N * .3 || !H[side] && !(a && a.eng) && (x.w > .97 || (s.i >> 1) % 3) : x.s > -450 && !(a && a.eng && (side ? -a.s : a.s) < -450)) { if (!N) H[side] = 0; return null; }
    if (!a || !a.eng && NE.pick(g)) { a = await analyze(s, {ms: 700, eff: 0, threat: false, ban: 1}); if (ok && !ok()) return null; } let p = 0, tx = '';
    if (N) { const f = side ? -1 : 1, e = {w: side ? 1 - a.win : a.win, L: a.score * f, eng: a.eng}, o = s.i > N * .4 && (e.eng ? e.w < .02 : true) ? await RSG.own(s, side, a) : null; if (ok && !ok()) return null; p = RSG.go(s, e, o); const L = e.eng || !o ? -e.L : o.D, d = Math.max(1, Math.round(L)); tx = o && s.i > N * .5 && o.D > o.M * .5 + 2 ? `官子全部收完，還是差約 ${d} 目` : `落後約 ${d} 目，追不回來了`; }
    else { const e = {s: side ? -a.s : a.s, eng: a.eng}, m = mateN(e.s); p = RSG.can(s, side) ? RSG.cl(s, e) : 0; tx = m ? `算到 ${m} 步後會被將死` : '形勢差太多，守不住了'; }
    H[side] = p ? H[side] + p : 0; RSG.dbg = {p, h: H[side], tx, a}; return H[side] >= RSG.NEED ? tx : null; } };
