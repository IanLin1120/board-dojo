"""逐句核對台灣讀音：合成用的發音表（最長詞優先）對照新酷音詞庫（台灣注音、有詞頻，正確斷詞）。
用法：twcheck.py <tsi.csv> <BPMFBase.txt>；兩個檔在 github.com/chewing/libchewing-data、openvanilla/McBopomofo"""
import sys, re, glob, math, collections, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import taiwan, lines, talk, x1
W = '/home/claude/tts/'; Z = glob.glob(W + 'sherpa-onnx-zipvoice-distill-fp32*/')[0]
def load(tsi, base):
    B = {}
    for l in open(base, encoding='utf-8'):
        p = l.split()
        if len(p) > 2: B.setdefault(p[1], p[2])
    def py(z):
        z = z.strip(); n = z.startswith('˙') or z.endswith('˙'); z0 = z.strip('˙'); q = B.get(z0) or B.get(z)
        if not q: return '?' + z
        q = q if q[-1].isdigit() else q + '1'; return q[:-1] + '5' if n else q
    T = collections.defaultdict(list)
    for l in open(tsi, encoding='utf-8'):
        if l[0] == '#': continue
        a = l.rstrip('\n').split(',')
        if len(a) < 3: continue
        s = [py(x) for x in a[2].split()]
        if len(s) == len(a[0]): T[a[0]].append((int(a[1] or 0), s))
    for w in T: T[w].sort(key=lambda x: -x[0])
    return T
def cut(t, T, mx=7):
    n = len(t); S = [(0, 0)] + [None] * n; tot = 1e7
    for i in range(1, n + 1):
        for k in range(1, min(mx, i) + 1):
            w = t[i - k:i]
            if w not in T and k > 1: continue
            f = T[w][0][0] if w in T else 0; c = S[i - k][0] + math.log((f + .5) / tot) + (0 if k > 1 else -2)
            if S[i] is None or c > S[i][0]: S[i] = (c, k)
    o = []; i = n
    while i: k = S[i][1]; o.append(t[i - k:i]); i -= k
    return o[::-1]
def lex():
    taiwan.zip_make(Z + 'lexicon.txt', '/tmp/lx.txt', Z + 'tokens.txt'); LX = {}
    for l in open('/tmp/lx.txt', encoding='utf-8'):
        w, p = l.rstrip('\n').split(' ', 1); LX[w] = [x.strip().replace('0 ', '').replace(' ', '') for x in re.findall(r'(?:\S+0 )?\S+[1-5](?= |$)', p)]
    return LX
def ours(t, LX, mx=10):
    o, i = [], 0
    while i < len(t):
        for n in range(min(mx, len(t) - i), 0, -1):
            w = t[i:i + n]
            if w in LX and (n == 1 or len(LX[w]) == n): o += [(x, w) for x in (LX[w] if len(LX[w]) == n else ['?'])]; i += n; break
        else: o.append(('?', t[i])); i += 1
    return o
def corpus():
    """[(來源, 角色, 代號, 句子)]，只有華語"""
    o = []
    for c, D in lines.L.items():
        if lines.V[c].get('nan'): continue
        for e, A in D.items():
            for j, t in enumerate(A):
                if isinstance(t, str): o.append(('v', c, f'{e}{j}', t))
    for k, t in lines.cards.items(): o.append(('v', '*', k, t[0] if isinstance(t, tuple) else t))
    for c in talk.T:
        for k, t, poj, _ in talk.rows(c):
            if not poj: o.append(('t', c, k, t))
    for j, t in enumerate(talk.SYS.split('|')): o.append(('t', 'sys', f'say{j}', t))
    for g in x1.GOD:
        for j, (t, _) in enumerate(x1.god(g)): o.append(('x', g, f'say{j}', t))
    for j, t in enumerate(x1.QT): o.append(('x', '*', f'qc{j}', t))
    for k, t, _ in x1.drv(): o.append(('x', 'drv', k, t))
    return o
N = lambda s: s.replace('v', 'u').replace('ê', 'e').replace('uen', 'un').replace('iou', 'iu').replace('uei', 'ui')
if __name__ == '__main__':
    T = load(*sys.argv[1:3]); LX = lex(); C = corpus(); D = collections.defaultdict(list); print(len(C), '句', len({x[3] for x in C}), '種')
    for src, c, k, t in C:
        for part in re.findall(r'[一-鿿]+', t):
            a = ours(part, LX); W2 = cut(part, T); b = [(y, w) for w in W2 for y in (T[w][0][1] if w in T else ['?'] * len(w))]
            for i, ch in enumerate(part):
                if N(a[i][0]) != N(b[i][0]): D[(ch, a[i][0], b[i][0], b[i][1])].append((src, c, k, t))
    for (ch, p, q, w), v in sorted(D.items()): print(ch, p, q, w, len(v), '|', ' / '.join(sorted({x[3][:22] for x in v})[:3]))
