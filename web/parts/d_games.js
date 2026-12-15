/* ============================================================
   四種棋的共同介面：狀態、走子、文字、分析
   狀態 St = {g, init, mv:[], i, opt}；mv 是字串（圍棋 'D4'、'虛手'；象棋／西洋棋 'h2e2'）
   ============================================================ */
const GAMES = {
  go: {n: '圍棋', en: 'GO', d: '九路、十三路、十九路', c: '#6b5344', s: ['黑', '白'], ic: 'go'},
  xq: {n: '象棋', en: 'XIANGQI', d: '紅黑對弈、實用殘局', c: '#a8472f', s: ['紅', '黑'], ic: 'xq'},
  chess: {n: '西洋棋', en: 'CHESS', d: '開局、戰術、殘局', c: '#3f6e8c', s: ['白', '黑'], ic: 'chess'},
  mj: {n: '麻將', en: 'MAHJONG', d: '台灣十六張', c: '#5a7a44', s: ['東', '南'], ic: 'mj'}
};
const LV = [['新手', '🌱', '#5a7a44'], ['中階', '🌿', '#3f8f86'], ['高手段位', '🔥', '#d2603a'], ['大師段位', '👑', '#8a5a9e']];
const CL0 = {chess: 'rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1', xq: 'rnbakabnr/9/1c5c1/p1p1p1p1p/9/9/P1P1P1P1P/1C5C1/9/RNBAKABNR w - - 0 1'};
const isCL = g => g === 'xq' || g === 'chess';
const G1 = {chess: null, xq: null};   /* 主執行緒用的規則物件 */
const rulesOf = g => G1[g] || (G1[g] = g === 'chess' ? Chess() : Xiangqi());
const GTm = {}; const goT = n => GTm[n] || (GTm[n] = goTactic(n));
const St = {
  make(g, o) { o = o || {}; if (g === 'go') return {g, init: {n: o.n || 19, b: o.b || [], w: o.w || [], stm: o.stm || 1, komi: o.komi == null ? 7.5 : o.komi, hc: o.hc || 0}, mv: [], i: 0}; return {g, init: {fen: o.fen || CL0[g]}, mv: [], i: 0}; },
  /* 取得第 i 手之後的局面物件（GoBoard 或規則物件） */
  pos(s, i) { i = i == null ? s.i : i; if (s.g === 'go') { const I = s.init, B = GoBoard(I.n); I.b.forEach(p => B.set(B.parse(p), 1)); I.w.forEach(p => B.set(B.parse(p), 2)); B.M[1] = I.stm; B.M[6] = 0; B.M[4] = B.M[5] = 0; for (let k = 0; k < i; k++) { const p = B.parse(s.mv[k]); B.play(p > 0 ? p : 0, B.M[1]); } return B; }
    const G = rulesOf(s.g); G.setFen(s.init.fen); for (let k = 0; k < i; k++) { const m = G.fromUci(s.mv[k]); if (!m || !G.make(m)) throw new Error('第 ' + (k + 1) + ' 手不合規則'); } return G; },
  /* 0＝先手方（黑／紅／白）、1＝後手方 */
  turn(s, i) { const P = St.pos(s, i); return s.g === 'go' ? P.M[1] - 1 : P.P.stm > 0 ? 0 : 1; },
  legal(s, mv) { const P = St.pos(s); if (s.g === 'go') { if (mv === '虛手') return true; const p = P.parse(mv); if (!(p > 0) || !P.legal(p, P.M[1])) return false; const X = P.clone(); X.play(p, P.M[1]); /* 全局同形 */ const k = X.key(); for (let j = s.i - 1; j >= Math.max(0, s.i - 8); j--) if (St.pos(s, j).key() === k && s.mv[s.i - 1] !== '虛手') return false; return true; } return !!P.fromUci(mv); },
  play(s, mv) { s.mv.length = s.i; s.mv.push(mv); s.i++; return s; },
  text(s, i) { const mv = s.mv[i]; if (s.g === 'go') return mv; const G = St.pos(s, i); return G.san(G.fromUci(mv)); },
  /* 一串後續變化轉成文字 */
  pvText(s, pv, i) { if (s.g === 'go') return pv.slice(); const G = St.pos(s, i), o = []; let k = 0; for (const u of pv) { const m = G.fromUci(u); if (!m) break; o.push(G.san(m)); G.make(m); k++; } return o; },
  over(s) { if (s.g === 'go') return s.i > 1 && s.mv[s.i - 1] === '虛手' && s.mv[s.i - 2] === '虛手' ? {w: null, r: '雙方虛手，終局數子'} : null; const r = St.pos(s).over(); return r ? {w: r.w === 0 ? -1 : r.w > 0 ? 0 : 1, r: r.r} : null; },
  side: (s, t) => GAMES[s.g].s[t] + '方', clone: s => JSON.parse(JSON.stringify(s)),
  draw(s, i) { const P = St.pos(s, i), L = (i == null ? s.i : i) ? s.mv[(i == null ? s.i : i) - 1] : null; if (s.g === 'go') { const B = P; return {g: 'go', n: B.n, b: B.pts.map(p => B.c[p]), last: L && L !== '虛手' ? St.ix(s, L) : null, turn: B.M[1] - 1}; }
    return {g: s.g, b: Array.from(P.b), last: L ? [St.sqIx(s.g, L.slice(0, 2)), St.sqIx(s.g, L.slice(2, 4))] : null, turn: P.P.stm > 0 ? 0 : 1, check: P.inCheck(P.P.stm) ? P.K[P.P.stm] : null}; },
  ix(s, nm) { const n = s.init.n, B = goNm(n), p = B.parse(nm), [x, y] = B.xy(p); return y * n + x; }, nm(s, ix) { const n = s.init.n, B = goNm(n); return B.name(B.at(ix % n, ix / n | 0)); },
  sqIx: (g, q) => g === 'chess' ? (8 - +q[1]) * 8 + q.charCodeAt(0) - 97 : (9 - +q[1]) * 9 + q.charCodeAt(0) - 97
};
const goNmC = {}; const goNm = n => goNmC[n] || (goNmC[n] = GoBoard(n));
const winPct = s => 1 / (1 + Math.pow(10, -s / 420));
const mateN = s => Math.abs(s) > 29000 ? Math.ceil((30000 - Math.abs(s)) / 2) : 0;
/* ---------- 分析：統一格式 ----------
   {turn, win(先手方勝率 0~1), label, list:[{mv, win(走的人的勝率), label, pv:[mv], …}], threat, own} */
async function analyze(s, o) { o = o || {}; const ms = o.ms || [0, 700, 1500, 3500][S.think || 1], g = s.g, turn = St.turn(s);
  if (g === 'go') { const B = St.pos(s), r = await Eng.call('go', 'go', {n: B.n, buf: B.buf.slice(), komi: s.init.komi, ms, eff: o.eff == null ? 3 : o.eff, multi: 6}); const me = turn ? 1 - r.win : r.win, f = turn ? -1 : 1;
    const n0 = B.n, hotN = r.moves[0] && r.moves[0].hot; if (n0 > 9 && !hotN && !r.eng) { const k = Math.min(1, (s.i + (s.init.b.length + s.init.w.length) + 10) / (n0 * 2.2)); r.moves.forEach(m => { m.win = .5 + (m.win - .5) * k; m.score *= k; }); r.win = .5 + (r.win - .5) * k; r.score *= k; } const v0 = (r.moves.find(m => !m.hot) || {v: 0}).v, list = r.moves.filter((m, i) => !i || m.hot || m.v > v0 * .06).map(m => ({mv: B.name(m.m), win: m.win, sc: m.score * f, label: m.hot ? '死活要點' : (m.win * 100).toFixed(0) + '%', pv: m.pv.map(B.name), v: m.v, eff: m.eff, swing: m.swing, hot: m.hot})); const best = list[0] ? list[0].win : me, sc = r.moves[0] ? r.moves[0].score : r.score, win = turn ? 1 - best : best;
    return {turn, win, score: sc, eng: r.eng, label: n0 > 9 && s.i < n0 * 1.2 && !hotN && !r.eng ? (Math.abs(sc) < 6 ? '布局・大致均勢' : '布局・' + (sc > 0 ? '黑' : '白') + '稍好') : Math.abs(sc) < .8 ? '均勢' : (sc > 0 ? '黑' : '白') + '領先約 ' + Math.abs(sc).toFixed(0) + ' 目', list, own: r.own, sims: r.sims, n: B.n, life: (r.life || []).map(g => ({...g, nm: Ex.goGroupName(B, g.h), m: g.m.map(B.name)}))}; }
  const r = await Eng.call(g, 'cl', {g, fen: s.init.fen, moves: s.mv.slice(0, s.i), ms, multi: o.multi || 3, threat: o.threat !== false}); if (!r.list.length) return {turn, win: .5, label: '', list: []};
  const lab = v => { const m = mateN(v); return m ? (v > 0 ? m + ' 步殺' : '被 ' + m + ' 步殺') : (v >= 0 ? '+' : '−') + (Math.abs(v) / 100).toFixed(1); }; const list = r.list.map(m => ({mv: m.mv, win: winPct(m.s), s: m.s, label: lab(m.s), pv: m.pv, d: m.d})); const b = r.list[0].s, F = turn ? -b : b, mt = mateN(b), N = GAMES[g].s;
  return {turn, win: winPct(F), s: F, label: mt ? N[F > 0 ? 0 : 1] + '方 ' + mt + ' 步內將死' : Math.abs(F) < 45 ? '均勢' : N[F > 0 ? 0 : 1] + '方' + (Math.abs(F) < 130 ? '稍優' : Math.abs(F) < 320 ? '優勢' : '勝勢') + '（' + (Math.abs(F) / 100).toFixed(1) + ' 兵）', list, threat: r.threat, nodes: r.nodes, eng: r.eng}; }
/* 電腦要下哪一手；lv 1~4 */
async function aiMove(s, lv) { const g = s.g; if (g === 'go') { const B = St.pos(s), n = B.n, sims = [0, 60, 500, 4000, 60000][lv], ms = [0, 400, 900, 2200, [0, 3000, 5000, 8000][S.think || 1]][lv], r = await Eng.call('go', 'go', {n, buf: B.buf.slice(), komi: s.init.komi, ms, sims, eff: 0, multi: 8, life: lv > 1, self: lv < 3, visits: lv === 3 ? 6 : 0}); let m = r.moves[0]; const passed = s.i && s.mv[s.i - 1] === '虛手'; if (lv === 1 && r.moves[1] && Math.random() < .35) m = r.moves[Math.min(r.moves.length - 1, 1 + (Math.random() * 3 | 0))];
    if (passed && s.i > n * n * .3) { const o = await Eng.call('go', 'own', {n, buf: B.buf.slice(), k: 200}); const lead = (o.score - s.init.komi) * (B.M[1] === 1 ? 1 : -1); if (lead > 0) return '虛手'; } const X = B.clone(); if (m.m && X.legal(m.m, B.M[1])) return St.legal(s, B.name(m.m)) ? B.name(m.m) : (r.moves.map(q => B.name(q.m)).find(q => St.legal(s, q)) || '虛手'); return '虛手'; }
  const P = {1: {ms: 250, depth: 2, multi: 5, T: 110}, 2: {ms: 400, depth: 4, multi: 3, T: 45}, 3: {ms: 900, depth: 7, multi: 1}, 4: {ms: [0, 1800, 3500, 7000][S.think || 1], multi: 1}}[lv], r = await Eng.call(g, 'cl', {g, fen: s.init.fen, moves: s.mv.slice(0, s.i), ...P, self: lv < 4}), L = r.list; if (!L.length) return null;
  if (P.T && Math.abs(L[0].s) < 29000) { const c = L.filter(x => L[0].s - x.s < P.T * 2.2), w = c.map(x => Math.exp((x.s - L[0].s) / P.T)); let q = Math.random() * w.reduce((a, b) => a + b, 0); for (let i = 0; i < c.length; i++) if ((q -= w[i]) <= 0) return c[i].mv; } if (s.i < 4 && lv > 2 && s.init.fen === CL0[g] && Math.random() < .6) { const op = {chess: [['e2e4', 'd2d4', 'c2c4', 'g1f3'], {e2e4: ['e7e5', 'c7c5', 'e7e6', 'c7c6'], d2d4: ['d7d5', 'g8f6'], c2c4: ['e7e5', 'g8f6'], g1f3: ['d7d5', 'g8f6']}], xq: [['h2e2', 'b2e2', 'g3g4', 'c3c4', 'g0e2'], {h2e2: ['h9g7', 'h7e7', 'b9c7'], b2e2: ['b9c7', 'b7e7'], g3g4: ['h7g7', 'g6g5', 'g9e7'], c3c4: ['b7c7'], g0e2: ['h7f7', 'c6c5']}]}[g], c = s.i === 0 ? op[0] : s.i === 1 ? op[1][s.mv[0]] : null; if (c) return c[Math.random() * c.length | 0]; } return L[0].mv; }
