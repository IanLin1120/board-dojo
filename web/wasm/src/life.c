/* 圍棋死活解題：把目標棋子圍住的整個範圍（包含會被提掉的子留下的空點、外圍氣緊的地方）窮舉到底。
   判定活棋用 Benson 定理（無條件活）＋「自己放棄一手對方也吃不掉」（雙活也算活）；劫分成「沒有劫材」「對方劫材無限」兩種算法 */
#ifndef __wasm__
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#else
void *memset(void *d, int v, unsigned long n) { unsigned char *p = d; while (n--) *p++ = v; return d; }
void *memcpy(void *d, const void *s, unsigned long n) { unsigned char *p = d; const unsigned char *q = s; while (n--) *p++ = *q++; return d; }
#endif
#define X(f) __attribute__((export_name(#f)))
#define MX 441
#define MP 64
#define MD 90
typedef unsigned long long u64; typedef unsigned char u8;
static int n, W, NB[4]; static u8 c[MX], inP[MX], inner[MX]; static int P[MP], np, tgt, dc, ac, km; static u64 Z[MX][3], Hs; static long nodes, lim; static int over;
u8 io[2048]; X(buf) u8 *buf(void) { return io; }
static u64 rs = 88172645463325252ULL; static u64 rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
#ifdef __wasm__
#define TB 18
#else
#define TB 22
#endif
typedef struct { u64 k; short mv; signed char v; signed char dep; } TE; static TE T[1 << TB];
static int mark[MX], mk; static int st[MX];
/* 有幾口氣（數到 k 就停），順便回傳第一口氣 */ static int libs(int p, int k, int *l1) { int col = c[p], q = 0, e = 0, L = 0; mk++; st[e++] = p; mark[p] = mk; while (q < e) { int s = st[q++]; for (int i = 0; i < 4; i++) { int r = s + NB[i]; if (mark[r] == mk) continue; if (!c[r]) { mark[r] = mk; if (!L && l1) *l1 = r; if (++L >= k) return L; } else if (c[r] == col) { mark[r] = mk; st[e++] = r; } } } return L; }
static int rmv(int p, int *cp) { int col = c[p], q = 0, e = 0; cp[e++] = p; c[p] = 0; Hs ^= Z[p][col]; while (q < e) { int s = cp[q++]; for (int i = 0; i < 4; i++) { int r = s + NB[i]; if (c[r] == col) { c[r] = 0; Hs ^= Z[r][col]; cp[e++] = r; } } } return e; }
/* 落子：回傳提子數，-1＝不合法；cp 存被提的點，ko 存劫點 */ static int put(int p, int col, int *cp, int *ko) { int op = 3 - col, k = 0; c[p] = col; Hs ^= Z[p][col]; for (int i = 0; i < 4; i++) { int r = p + NB[i]; if (c[r] == op && !libs(r, 1, 0)) k += rmv(r, cp + k); } int l1 = 0, L = libs(p, 2, &l1); if (!L) { c[p] = 0; Hs ^= Z[p][col]; return -1; } *ko = 0; if (k == 1 && L == 1) { int a = 1; for (int i = 0; i < 4; i++) if (c[p + NB[i]] == col) a = 0; if (a) *ko = cp[0]; } return k; }
static void undo(int p, int col, int *cp, int k) { c[p] = 0; Hs ^= Z[p][col]; for (int i = 0; i < k; i++) { c[cp[i]] = 3 - col; Hs ^= Z[cp[i]][3 - col]; } }
/* ---------- Benson：目標是不是怎樣都不會死 ---------- */
static int cid[MX], rid[MX], nc, nr; static u64 vit[64], bor[64]; static int stk[MX];
static int benson(void) { nc = nr = 0; for (int i = 0; i < n * W + W; i++) cid[i] = rid[i] = 0; /* 目標附近的守方棋子編號 */
  for (int a = 0; a < np; a++) { int p = P[a]; if (c[p] == dc && !cid[p]) { if (nc >= 60) return 0; int e = 0; nc++; stk[e++] = p; cid[p] = nc; for (int q = 0; q < e; q++) for (int i = 0; i < 4; i++) { int r = stk[q] + NB[i]; if (c[r] == dc && !cid[r]) { cid[r] = nc; stk[e++] = r; } } } }
  if (!cid[tgt]) return 0; for (int a = 0; a < np; a++) { int p = P[a]; if (c[p] == dc || rid[p]) continue; if (nr >= 60) return 0; int e = 0, bad = 0; nr++; stk[e++] = p; rid[p] = nr; u64 v = ~0ULL, b = 0; for (int q = 0; q < e; q++) { int s = stk[q]; u64 ad = 0; if (!inP[s]) bad = 1; for (int i = 0; i < 4; i++) { int r = s + NB[i]; if (c[r] == 3) continue; if (c[r] == dc) { if (!cid[r]) bad = 1; else ad |= 1ULL << cid[r]; } else if (!rid[r]) { if (!inP[r]) { bad = 1; continue; } rid[r] = nr; stk[e++] = r; } } if (!c[s]) v &= ad; b |= ad; } vit[nr] = bad ? 0 : v; bor[nr] = bad ? ~0ULL : b; }
  u64 A = 0; for (int i = 1; i <= nc; i++) A |= 1ULL << i; u64 R = 0; for (int i = 1; i <= nr; i++) if (vit[i]) R |= 1ULL << i;
  for (;;) { u64 A2 = A; for (int i = 1; i <= nc; i++) if (A >> i & 1) { int k = 0; for (int r = 1; r <= nr; r++) if ((R >> r & 1) && (vit[r] >> i & 1)) k++; if (k < 2) A2 &= ~(1ULL << i); } u64 R2 = R; for (int r = 1; r <= nr; r++) if ((R >> r & 1) && (bor[r] & ~A2)) R2 &= ~(1ULL << r); if (!(A2 >> cid[tgt] & 1)) return 0; if (A2 == A && R2 == R) return 1; A = A2; R = R2; } }
static int escaped(void) { int q = 0, e = 0; mk++; st[e++] = tgt; mark[tgt] = mk; while (q < e) { int s = st[q++]; for (int i = 0; i < 4; i++) { int r = s + NB[i]; if (mark[r] == mk) continue; if (!c[r]) { if (!inP[r]) return 1; } else if (c[r] == dc) { mark[r] = mk; st[e++] = r; } } } return 0; }
static u64 path[MD + 4]; static int ply;
/* 1＝吃得掉，-1＝活，0＝這個深度還看不出來。rep：這個結果依賴到路徑上第幾層（重複局面） */
static int rec(int col, int d, int ko, int ps, int *rep) { *rep = 99; if (c[tgt] != dc) return 1; if (++nodes > lim) { over = 1; return 0; } if (escaped()) return -1; int at = 0; { int l; at = libs(tgt, 2, &l) < 2; } if (col == ac && at) { int l1 = 0; libs(tgt, 1, &l1); if (l1 != ko || km == ac) return 1; } if (benson()) return -1; if (d <= 0 || ply >= MD) return 0;
  u64 key = Hs ^ (col == 1 ? 0x9e3779b97f4a7c15ULL : 0) ^ (ko ? Z[ko][0] : 0) ^ (ps ? 0xc2b2ae3d27d4eb4fULL : 0) ^ ((u64)km * 0x165667b19e3779f9ULL); TE *t = &T[key & ((1 << TB) - 1)]; int hm = 0; if (t->k == key) { if (t->v) return t->v; if (t->dep >= d) return 0; hm = t->mv; }
  int att = col == ac, sc[MP], mv[MP], m = 0; for (int i = 0; i < np; i++) { int p = P[i]; if (c[p]) continue; if (p == ko && km != col) continue; int s = 0, own = 0, opp = 0, emp = 0; for (int j = 0; j < 4; j++) { int r = p + NB[j], v = c[r]; if (!v) emp++; else if (v == 3) own++; else { int L = libs(r, 3, 0); if (v == col) { own++; if (L == 1) s += 14; else if (L == 2) s += 3; } else { opp++; if (L == 1) s += 26; else if (L == 2) s += 9; } } }
    /* 守方不填自己的真眼（除非被叫吃） */ if (!att && !emp && !opp && !at) { int f = 0, ed = 0, W1[4] = {-W - 1, -W + 1, W - 1, W + 1}, same = 1; for (int j = 0; j < 4; j++) { int v = c[p + W1[j]]; if (v == 3) ed = 1; else if (v != dc) f++; } if (f + ed < 2) { int id = 0; for (int j = 0; j < 4; j++) { int r = p + NB[j]; if (c[r] == dc && libs(r, 2, 0) < 2) same = 0; (void) id; } if (same) continue; } } s += emp * 2 + (inner[p] ? 6 : 0); if (p == hm) s += 1000; sc[m] = s; mv[m++] = p; }
  int best = 0, all = 1, res = att ? -1 : 1, r1 = 99, rr; path[ply++] = key;
  /* 守方先試「不下」：不下都活，就一定活 */ if (!att && !ps && !at) { u64 h0 = Hs; int v = rec(ac, d - 1, 0, 1, &rr); Hs = h0; if (rr < r1) r1 = rr; if (over) { ply--; return 0; } if (v < 0) { res = -1; best = -1; goto done; } if (!v) all = 0; }
  for (int i = 0; i < m; i++) { int b = i; for (int j = i + 1; j < m; j++) if (sc[j] > sc[b]) b = j; int p = mv[b], x = sc[b]; mv[b] = mv[i]; sc[b] = sc[i]; mv[i] = p; sc[i] = x; int cp[MX > 200 ? 200 : MX], k2, k = put(p, col, cp, &k2); if (k < 0) continue; u64 kk = Hs ^ (3 - col == 1 ? 0x9e3779b97f4a7c15ULL : 0) ^ (k2 ? Z[k2][0] : 0) ^ ((u64)km * 0x165667b19e3779f9ULL); int dup = -1; for (int j = 0; j < ply; j++) if (path[j] == kk) { dup = j; break; } if (dup >= 0) { undo(p, col, cp, k); if (dup < r1) r1 = dup; continue; }
    int v = rec(3 - col, d - 1, k2, 0, &rr); undo(p, col, cp, k); if (rr < r1) r1 = rr; if (over) { ply--; return 0; } if (att ? v > 0 : v < 0) { res = v; best = p; r1 = rr; goto done; } if (!v) all = 0; }
  if (!all) res = 0;
done: ply--; if (r1 < ply) *rep = r1; if (r1 >= ply || !res) { if (t->k != key || !t->v) { t->k = key; t->mv = best > 0 ? best : 0; t->v = r1 >= ply ? res : 0; t->dep = d; } } return res; }
static int dep; static int solve(int col, int ko) { int rep; for (dep = 2; dep <= 60; dep += 2) { ply = 0; int v = rec(col, dep, ko, 0, &rep); if (over) return 0; if (v) return v; } return 0; }
/* ---------- 範圍 ---------- 從目標往外淹：空點、守方的子、被包在裡面的攻方子；外圍的攻方棋如果外面氣很少，那幾口氣也算進來 */
static int build(int ext) { static u8 I[MX]; memset(I, 0, sizeof I); int e = 0; stk[e++] = tgt; I[tgt] = 1; int emp = 0; for (int q = 0; q < e; q++) for (int i = 0; i < 4; i++) { int r = stk[q] + NB[i]; if (c[r] == 3 || c[r] == ac || I[r]) continue; if (!c[r] && ++emp > 34) return -1; I[r] = 1; stk[e++] = r; }
  for (;;) { int ch = 0; for (int p = W; p < n * W + W; p++) if (c[p] == ac && !I[p]) { int nb = 0; for (int i = 0; i < 4; i++) if (I[p + NB[i]]) nb = 1; if (!nb) continue; /* 這串攻方子的氣是不是全在裡面 */ int q = 0, f = 0, out = 0; mk++; st[f++] = p; mark[p] = mk; while (q < f) { int s = st[q++]; for (int i = 0; i < 4; i++) { int r = s + NB[i]; if (mark[r] == mk) continue; if (!c[r]) { if (!I[r]) out = 1; } else if (c[r] == ac) { mark[r] = mk; st[f++] = r; } } } if (!out) { for (int i = 0; i < f; i++) I[st[i]] = 1; for (int j = 0; j < f; j++) for (int i = 0; i < 4; i++) { int r = st[j] + NB[i]; if (c[r] == dc && !I[r]) { I[r] = 1; } } ch = 1; } } if (!ch) break; /* 新併進來的守方子再往外淹 */ e = 0; for (int p = W; p < n * W + W; p++) if (I[p] && c[p] != ac) stk[e++] = p; for (int q = 0; q < e; q++) for (int i = 0; i < 4; i++) { int r = stk[q] + NB[i]; if (c[r] == 3 || c[r] == ac || I[r]) continue; if (!c[r] && ++emp > 34) return -1; I[r] = 1; stk[e++] = r; } }
  np = 0; memset(inP, 0, sizeof inP); memset(inner, 0, sizeof inner); for (int p = W; p < n * W + W; p++) if (I[p]) { if (np >= MP) return -1; P[np++] = p; inP[p] = 1; inner[p] = 1; }
  if (ext) { static u8 E[MX]; memset(E, 0, sizeof E); for (int p = W; p < n * W + W; p++) if (c[p] == ac && !I[p]) { int nb = 0; for (int i = 0; i < 4; i++) if (I[p + NB[i]]) nb = 1; if (!nb) continue; int q = 0, f = 0, o[4], no = 0; mk++; st[f++] = p; mark[p] = mk; while (q < f && no < 4) { int s = st[q++]; for (int i = 0; i < 4 && no < 4; i++) { int r = s + NB[i]; if (mark[r] == mk) continue; if (!c[r]) { mark[r] = mk; if (!I[r]) o[no++] = r; } else if (c[r] == ac) { mark[r] = mk; st[f++] = r; } } } if (no <= ext) for (int i = 0; i < no; i++) { E[o[i]] = 1; for (int j = 0; j < 4; j++) if (!c[o[i] + NB[j]]) E[o[i] + NB[j]] = 1; } } for (int p = W; p < n * W + W; p++) if (E[p] && !inP[p] && np < MP) { P[np++] = p; inP[p] = 1; } }
  return np; }
/* io：棋盤（n+2 見方，含邊）；target；給了 regN 就用指定的範圍（io+1024 起，每點兩位元組） */
X(setup) int setup(int sz, int t, int ext, int regN) { if (n != sz || !Z[0][1]) { n = sz; W = n + 2; NB[0] = -W; NB[1] = -1; NB[2] = 1; NB[3] = W; for (int i = 0; i < MX; i++) for (int j = 0; j < 3; j++) Z[i][j] = rnd(); } memcpy(c, io, W * W); for (int i = 0; i < W * W; i++) mark[i] = 0; mk = 0; tgt = t; dc = c[t]; ac = 3 - dc; Hs = 0; for (int i = 0; i < W * W; i++) if (c[i] == 1 || c[i] == 2) Hs ^= Z[i][c[i]]; memset(T, 0, sizeof T); if (regN) { np = 0; memset(inP, 0, sizeof inP); memset(inner, 0, sizeof inner); for (int i = 0; i < regN && np < MP; i++) { int p = io[1024 + i * 2] | io[1025 + i * 2] << 8; if (!inP[p]) { P[np++] = p; inP[p] = inner[p] = 1; } } for (int p = W; p < n * W + W; p++) if (c[p] == dc && !inP[p] && np < MP) { P[np++] = p; inP[p] = inner[p] = 1; } return np; } return build(ext); }
/* 換成下到一半的局面，範圍沿用題目一開始圈的 */ X(load) void load(void) { memcpy(c, io, W * W); Hs = 0; for (int i = 0; i < W * W; i++) if (c[i] == 1 || c[i] == 2) Hs ^= Z[i][c[i]]; }
X(pts) int pts(int i) { return i < np ? P[i] : 0; }
/* 誰先、劫材給誰（0 沒有、1 攻方無限、2 守方無限）；回傳 1 吃得掉、-1 活、0 沒算完 */ X(run) int run(int kill, int m, int ko, int limit) { km = m == 1 ? ac : m == 2 ? dc : 0; nodes = 0; lim = limit; over = 0; return solve(kill ? ac : dc, ko); }
X(cnt) int cnt(void) { return (int) nodes; }
/* 先走一步 p 之後輪到對方，結果如何 */ X(after) int after(int p, int kill, int m, int limit) { km = m == 1 ? ac : m == 2 ? dc : 0; int col = kill ? ac : dc, cp[400], ko, k; if (c[p]) return 2; k = put(p, col, cp, &ko); if (k < 0) return 2; nodes = 0; lim = limit; over = 0; int v = solve(3 - col, ko); undo(p, col, cp, k); return v; }
X(depth) int depth(void) { return dep; }
static int kmo(int m) { return m == 1 ? ac : m == 2 ? dc : 0; }
/* 輪到 col，目前局面（劫點 ko）最好的一手：做得到自己的目標就下能成的那手；做不到就選撐最久的。
   回傳點（0＝不用下、或沒有地方下）；*val＝結果（1 吃得掉／-1 活／0 沒算完） */
static int best(int col, int m, int ko, int limit, int *val) { int att = col == ac; km = kmo(m); nodes = 0; lim = limit; over = 0; int v = solve(col, ko), want = att ? 1 : -1; *val = v; int bp = 0, bs = -1; for (int i = 0; i < np; i++) { int p = P[i], cp[400], k2, k; if (c[p] || p == ko && km != col) continue; k = put(p, col, cp, &k2); if (k < 0) continue; int cap = c[tgt] != dc; nodes = 0; lim = limit; over = 0; int u = cap ? 1 : solve(3 - col, k2); long nd = nodes; int L = cap ? 9 : libs(tgt, 9, 0); undo(p, col, cp, k); int sc; if (v == want) { if (u != want) continue; /* 成功的手：越快越好 */ sc = 4000 - dep * 40 - (nd > 3000 ? 39 : (int) (nd / 80)) + (inner[p] ? 2000 : 0); if (cap) sc += 9000; } else { /* 失敗也要撐：對方要算得越深越好，不下填自己氣的廢棋 */ if (u && u != v && v) continue; sc = dep * 100 + (nd > 20000 ? 99 : (int) (nd / 200)) + k * 30 + (att ? -L : L) * 4 + (inner[p] ? 50 : 0); } if (sc > bs) { bs = sc; bp = p; } } return bp; }
/* io+1536：回傳用。解出主要變化 */ X(line) int line(int kill, int m, int ko, int limit, int max) { int col = kill ? ac : dc, k = 0, sv = 0; static u8 b0[MX]; memcpy(b0, c, MX); u64 h0 = Hs; for (; k < max; k++) { int v, p = best(col, m, ko, limit, &v); if (!p) break; int cp[400], k2; if (put(p, col, cp, &k2) < 0) break; io[1536 + k * 2] = p & 255; io[1537 + k * 2] = p >> 8; ko = k2; col = 3 - col; if (c[tgt] != dc) { k++; break; } if (benson()) { k++; break; } sv = v; } (void) sv; memcpy(c, b0, MX); Hs = h0; return k; }
/* 解題的人剛下完，輪到對方（kill＝對方是攻方）。
   回傳 r：1＝目標還守得住、2＝已經塵埃落定（對方連下兩手也翻不了）、3＝只剩打劫、-1＝失敗、0＝沒算完；io[1536] 放對方的應手 */
X(judge) int judge(int kill, int ko, int limit) { int col = kill ? ac : dc, me = kill ? -1 : 1, v, r, bp = 0; io[1536] = io[1537] = 0; km = 0; nodes = 0; lim = limit; over = 0; v = solve(col, ko); if (!v) return 0; if (v != me) { int x; bp = best(col, 0, ko, limit, &x); io[1536] = bp & 255; io[1537] = bp >> 8; /* 就算對方不應也翻不回來：-2 */ km = 0; nodes = 0; over = 0; if (solve(3 - col, 0) == v) return -2; return -1; }
  km = col; nodes = 0; over = 0; int u = solve(col, ko); r = u == me ? 1 : u ? 3 : 1; if (r == 3) { int x; bp = best(col, kill ? 1 : 2, ko, limit, &x); io[1536] = bp & 255; io[1537] = bp >> 8; return 3; }
  /* 挑一手「不應就會出事」的：對方正確應手越少、要算得越深越好 */ int bs = -1; for (int i = 0; i < np; i++) { int p = P[i], cp[400], k2, k; if (c[p] || p == ko) continue; k = put(p, col, cp, &k2); if (k < 0) continue; if (c[tgt] != dc) { undo(p, col, cp, k); continue; } km = 0; nodes = 0; over = 0; int t = solve(col, 0); if (t == -me) { int good = 0, sc = 0; for (int j = 0; j < np; j++) { int w = after(P[j], !kill, 0, limit); if (w == me) { good++; sc += dep; } } /* after 會把 km 設成 0 */ km = 0; nodes = 0; over = 0; int z = solve(3 - col, k2); (void) z; sc = 3000 / (good ? good : 1) + dep * 60 + (inner[p] ? 200 : 0); if (sc > bs) { bs = sc; bp = p; } } undo(p, col, cp, k); } if (bs < 0) return 2; io[1536] = bp & 255; io[1537] = bp >> 8; return 1; }
