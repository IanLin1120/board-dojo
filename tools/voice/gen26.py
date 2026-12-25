"""v3.26 語音 v9：牌類、棋類的台詞和報牌全部重錄，聲音和讀音跟大富翁同一套。
・提示音直接拿這位角色在大富翁講過、辨識最清楚的一句，所以是同一個人的聲音
・短句（數字、牌名）先算好該講多長再合成：模型照字數估長度，一兩個字會被壓到 0.2 秒，聽起來含糊，這是以前不準的主因
・每張牌的讀音逐字寫好（含變調：九筒 ㄐㄧㄡˊ ㄊㄨㄥˇ、一萬 ㄧˊ ㄨㄢˋ），不靠模型猜
・每句試好幾次，用語音辨識逐字比對、看聲調曲線、音高是不是同一個人，挑最好的
用法：gen26.py <角色> <cards|lines|all> [只做符合的代號]；輸出 $OUT/<角色>_<代號>.ogg 和 $OUT/<角色>.json（新舊分數）"""
import os, sys, re, json, glob, time, difflib, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..', '..') + '/'; sys.path.insert(0, H)
import taiwan
# ---- 每張牌的讀音 ----
D = {'零': 'ling2', '一': 'yi1', '二': 'er4', '三': 'san1', '四': 'si4', '五': 'wu3', '六': 'liu4', '七': 'qi1', '八': 'ba1', '九': 'jiu3', '十': 'shi2'}
RK = {'欸斯': 'ei1 si1', '勾': 'gou1', '皮蛋': 'pi2 dan4', '老剋': 'lao3 kei1', **D}
HAND = {'梅花': 'mei2 hua1', '方塊': 'fang1 kuai4', '紅心': 'hong2 xin1', '黑桃': 'hei1 tao2', '東風': 'dong1 feng1', '南風': 'nan2 feng1', '西風': 'xi1 feng1', '北風': 'bei3 feng1', '紅中': 'hong2 zhong1', '發財': 'fa1 cai2', '白板': 'bai2 ban3', '補花': 'bu3 hua1',
        '順子': 'shun4 zi5', '葫蘆': 'hu2 lu2', '鐵支': 'tie3 zhi1', '同花順': 'tong2 hua1 shun4', '紅帥': 'hong2 shuai4', '紅仕': 'hong2 shi4', '紅相': 'hong2 xiang4', '紅車': 'hong2 ju1', '紅馬': 'hong2 ma3', '紅炮': 'hong2 pao4', '紅兵': 'hong2 bing1',
        '黑將': 'hei1 jiang4', '黑士': 'hei1 shi4', '黑象': 'hei1 xiang4', '黑車': 'hei1 ju1', '黑馬': 'hei1 ma3', '黑包': 'hei1 pao4', '黑卒': 'hei1 zu2', '要牌': 'yao4 pai2', '停牌': 'ting2 pai2', '加倍': 'jia1 bei4', '抽一張': 'chou1 yi4 zhang1', '二十一點': 'er4 shi2 yi4 dian3'}
def say(t):
    """報牌文字 → (合成用的字, 拼音)"""
    w = re.sub(r'[^一-鿿K]', '', t).replace('老K', '老剋')
    if w in HAND: return w, HAND[w]
    for s in ('梅花', '方塊', '紅心', '黑桃'):
        if w.startswith(s): return w, HAND[s] + ' ' + RK[w[2:]]
    if w.startswith('一對'): return w, 'yi2 dui4 ' + RK[w[2:]]
    if len(w) > 2 and w[1] == '張': return w, {'一': 'yi4', '兩': 'liang3'}.get(w[0], D.get(w[0])) + ' zhang1 ' + RK[w[2:]]
    if len(w) == 2 and w[1] in '萬筒條' and w[0] in D: z = {'萬': 'wan4', '筒': 'tong3', '條': 'tiao2'}[w[1]]; a = D[w[0]]; a = ('yi2' if w[1] == '萬' else 'yi4') if w[0] == '一' else a[:-1] + '2' if a[-1] == '3' and z[-1] == '3' else a; return w, a + ' ' + z
    p = [D[c] for c in w]; return w, ' '.join(p)
import lines; CARDS = dict(lines.cards); SAY = {k: say(t) for k, t in CARDS.items()}
taiwan.FIX.update({w: p for w, p in SAY.values()}); _sm = taiwan.sylmap
def sylmap(one):
    S = _sm(one); S.setdefault('kei1', 'k0 ei1' if ' ' in one.get('睡', '') and 'ui' in one['睡'] else 'ㄎ ㄟ 1'); S.setdefault('ei1', 'ei1')
    for q in {x for _, p in SAY.values() for x in p.split()}:   # 這份表沒有的聲調（ㄐㄧㄡˊ）：拿同一個音的別的聲調改
        if q not in S: a = next((S[q[:-1] + t] for t in '3412' if q[:-1] + t in S), None); S[q] = a and a[:-1] + q[-1]
    return S
taiwan.sylmap = sylmap
import gen5 as G, talk, tone
O = G.O; NC = int(os.environ.get('NC', '6')); SR = 24000
ix = {p: json.load(open(f'{R}voices/{p}/index.json')) for p in ('v8', 't1', 'f2')}; T = json.load(open(R + 'web/talk.json'))['c']
def dec(p, c, k):
    q = ix[p][c][k]; f = open(f'{R}voices/{p}/{c}.bin', 'rb'); f.seek(q[0]); b = f.read(q[1])
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', '-', '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], input=b, capture_output=True).stdout, dtype=np.float32)
def asr(x):
    s = G.rec.create_stream(); z = np.zeros(int(SR * .3), np.float32); s.accept_waveform(SR, np.concatenate([z, np.asarray(x, np.float32), z])); G.rec.decode_stream(s); return s.result.text
HOMO = str.maketrans({'A': '欸', 'a': '欸', 'S': '斯', 's': '斯', 'K': '剋', 'k': '剋', '诶': '欸', '两': '兩'})
def base(p): return [x[:-1] for x in p.split()]
def heard(g):
    from pypinyin import lazy_pinyin, Style
    return lazy_pinyin(re.sub(r'[^一-鿿]', '', g), style=Style.TONE3, neutral_tone_with_five=True)
LOOSE = {'lao': 'lao kei', 'ei': 'ei', 'ai': 'ei'}
def match(g, want):
    """逐字比對：聲母韻母都對才算對；回傳 (音節, 含聲調)"""
    g = g.lower().replace('ace', '欸斯').translate(HOMO); h = heard(g); a = base(want); b = [x[:-1] for x in h]; b = ['ei' if x in ('ai', 'ê', 'yei') and 'ei' in a else x for x in b]; b = ['kei' if x == 'ke' and 'kei' in a else x for x in b]
    if 'kei' in a and 'kei' not in b: a = [x for x in a if x != 'kei']   # 老K 的 K 辨識器常常不寫出來
    t = [x[:-1] + {'2': '3', '5': '4'}.get(x[-1], x[-1]) for x in want.split()]; u = [x[:-1] + {'2': '3', '5': '4'}.get(x[-1], x[-1]) for x in h]
    return difflib.SequenceMatcher(None, a, b).ratio(), difflib.SequenceMatcher(None, t, u).ratio()
def f0m(x): return G.stat(x, SR)[2]
def segs(x, gap=.075):
    e = np.abs(x); w = int(SR * .01); m = np.array([e[i:i + w].max() for i in range(0, max(1, len(e) - w), w)]); on = m > max(.012, m.max() * .045); S = []; i = 0
    while i < len(on):
        if on[i]:
            j = i; q = 0
            while j < len(on) and q < int(gap / .01): q = 0 if on[j] else q + 1; j += 1
            S.append((i, j - q)); i = j
        else: i += 1
    return [x[max(0, a * w - int(SR * .025)):min(len(x), b * w + int(SR * .05))] for a, b in S if b - a > 11]
_P = {}
def prompts(c):
    """每種情緒挑大富翁裡最清楚的幾句當提示音"""
    if c in _P: return _P[c]
    A = {}; F = []
    for ev, L in T[c].items():
        for j, t in enumerate(L):
            k = f'{ev}{j}'; f = 't_' + k in ix['f2'].get(c, {})
            if not f and k not in ix['t1'].get(c, {}) or isinstance(t, (list, tuple)): continue
            x = dec('f2' if f else 't1', c, ('t_' if f else '') + k); n = len(x) / SR
            if not 1.6 < n < 5.5: continue
            sd, ap, f0 = G.stat(x, SR); s = G.sim(x, SR, t); F.append(f0); A.setdefault(talk.EM_OF[ev], []).append((s, ap, f0, k, t, x))
    md = float(np.median(F))
    for e in A: A[e].sort(key=lambda z: -(z[0] * 3 - 1.5 * z[1] - abs(np.log2(z[2] / md)) - .1 * abs(len(z[5]) / SR - 3)))
    _P[c] = (A, md); print(c, '平均音高', round(md), {e: (v[0][3], round(v[0][0], 2)) for e, v in A.items()}, flush=True); return _P[c]
def gen(tx, q, sp, steps=7): a = G.zv.generate(tx, q[4], list(map(float, q[5])), SR, float(sp), steps); return np.array(a.samples, np.float32)
def score_card(y, want, md):
    n = len(want.split()); d = len(y) / SR; g = asr(y); a, b = match(g, want); sd, ap, f0 = G.stat(y, SR); tn = tone.score(y, SR, 'x') if 0 else tones(y, want); dv = abs(np.log2(max(f0, 40) / md)); lo, hi = .15 * n + .1, .36 * n + .34
    return 4 * a + .8 * b + 1.1 * tn - 1.2 * ap - 1.6 * max(0, dv - .16) - 3 * max(0, lo - d) - 1.5 * max(0, d - hi), a, tn, f0, g, d, dv
def tones(y, want):
    f = tone.tones; tone.tones = lambda t: [int(x[-1]) for x in want.split()]
    try: return float(tone.score(y, SR, want))
    finally: tone.tones = f
def card(c, k):
    w, want = SAY[k]; A, md = prompts(c); q = (A.get('joy') or A.get('n'))[0]; n = len(want.split()); spd = (G.CH[c][2] + 2) / 3; B = None; l1 = {}
    PL = [('！', 1.0), ('。', 1.12), ('！', 1.2), (None, 1.0), ('。', .95), (None, 1.12), ('！', 1.08), ('。', 1.25), (None, 1.2)][:NC + 3]
    for i, (pt, m) in enumerate(PL):
        tx = w + pt if pt else f'{w}，{w}，{w}。'; tg = (.24 + .235 * n) * m / spd if pt else 3 * (.225 * n + .42) * m / spd
        if tx not in l1: l1[tx] = len(gen(tx, q, 1.0, 1)) / SR
        x = gen(tx, q, max(.18, l1[tx] / tg), 7)
        for y in segs(x):
            s = score_card(y, want, md)
            if B is None or s[0] > B[0][0]: B = (s, y)
        if B and i >= 1 and B[0][1] > .995 and B[0][2] > .99 and B[0][6] < .2: break
        if i + 1 >= NC and B and B[0][1] > .995: break
    return B, want
def old(c, k):
    f = 'v_' + k in ix['f2'].get(c, {})
    if not f and k not in ix['v8'].get(c, {}): return None
    return dec('f2' if f else 'v8', c, ('v_' if f else '') + k)
def line(c, k, t, e):
    A, md = prompts(c); P = (A.get(e) or []) + (A.get('joy' if e in ('wow', 'mad') else 'n') or []) + sum(A.values(), []); lo = G.FLOOR.get(c, 0); B = None
    for i in range(NC + 2):
        q = P[0 if i < 4 else min(1, len(P) - 1)]; x = gen(t, q, [1.0, .94, 1.05, .9][i % 4], 8)
        if len(x) < 2400: continue
        sd, ap, f0 = G.stat(x, SR); s = G.sim(x, SR, t); dv = abs(np.log2(max(f0, 40) / md)); sc = 5 * s - 1.8 * ap + .07 * min(sd, 5) - 1.2 * max(0, dv - .25) - (.5 if f0 < lo * .92 else 0)
        if B is None or sc > B[0][0]: B = ((sc, s, sd, f0, asr(x), len(x) / SR, dv), x)
        if i >= 1 and B[0][1] > .985 and B[0][6] < .25: break
    return B
if __name__ == '__main__':
    c, what = sys.argv[1:3]; pat = re.compile(sys.argv[3]) if len(sys.argv) > 3 else None; J = {}; nan = json.load(open(R + 'web/voice.json'))['N'].get(c) or []; t0 = time.time()
    if what != 'lines':
        for k in CARDS:
            if nan == '*' or k in nan or pat and not pat.search(k): continue
            try:
                B, want = card(c, k); ov = old(c, k); os_ = score_card(ov, want, prompts(c)[1]) if ov is not None and len(ov) > 1200 else None
                if not B: print(c, k, '沒有聲音', flush=True); continue
                G.save(B[1], SR, f'{O}{c}_{k}.ogg'); J[k] = [CARDS[k], round(B[0][0], 2), round(B[0][1], 2), round(B[0][2], 2), round(B[0][3]), B[0][4], round(B[0][5], 2), os_ and [round(os_[0], 2), round(os_[1], 2), round(os_[2], 2), os_[4]]]; print(c, k, J[k], flush=True)
            except Exception as x: print(c, k, '失敗', repr(x), flush=True)
    if what != 'cards':
        for ev, L in lines.L[c].items():
            for j, t in enumerate(L):
                k = f'{ev}{j}'
                if not isinstance(t, str) or nan == '*' or k in nan or pat and not pat.search(k): continue
                try:
                    B = line(c, k, t, G.E2.get(ev, 'n')); ov = old(c, k); os_ = round(G.sim(ov, SR, t), 3) if ov is not None else None
                    if not B: print(c, k, '沒有聲音', flush=True); continue
                    G.save(B[1], SR, f'{O}{c}_{k}.ogg'); J[k] = [t, round(B[0][0], 2), round(B[0][1], 3), round(B[0][2], 2), round(B[0][3]), B[0][4], round(B[0][5], 2), os_]; print(c, k, J[k], flush=True)
                except Exception as x: print(c, k, '失敗', repr(x), flush=True)
    json.dump(J, open(f'{O}{c}_{what}_{abs(hash(sys.argv[3] if pat else "")) % 9999}.json', 'w'), ensure_ascii=False); print('用時', round(time.time() - t0), '秒', len(J), '句')
