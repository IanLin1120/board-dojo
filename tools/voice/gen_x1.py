"""錄 x1：gen_x1.py <神靈代號|角色>；輸出 $OUT/<代號>_say0a.ogg …、$OUT/<角色>_qc0.ogg …"""
import os, sys, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import x1, lines
who = sys.argv[1]; NC = int(os.environ.get('NC', '6'))
if who in x1.NN:
    lines.cards.clear(); L = lines.L
    for c in list(L): L[c].clear()
    for k in 'jmsywn': L[who]['q' + k] = []
    # 台語合成要照情緒分組，先分組再改回順序編號
    MP = {}
    for j, (t, p, e) in enumerate(zip(x1.QC, x1.NAN, x1.QE)): MP[f'q{e}{len(L[who]["q" + e])}'] = j; L[who]['q' + e].append((t, p))
    import gen5; gen5.E2.update({'q' + k: v for k, v in x1.E.items()}); import nan6; nan6.main([who]); O = gen5.O
    for k, j in MP.items():
        if os.path.exists(f'{O}{who}_{k}.ogg'): os.replace(f'{O}{who}_{k}.ogg', f'{O}{who}_qc{j}.ogg')
    sys.exit()
import gen5, soundfile as sf
from scipy.signal import fftconvolve, butter, lfilter
def pauses(x, sr):
    """句子中間的停頓：[(開始秒, 結束秒)]"""
    n = int(sr * .01); e = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in range(0, len(x) - n, n)]); m = e > e.max() * .035; i = np.where(m)[0]; o = []; s = None
    for k in range(i[0], i[-1] + 1):
        if not m[k] and s is None: s = k
        elif m[k] and s is not None:
            if k - s >= 9: o.append((s * .01, k * .01))
            s = None
    return o, i[0] * .01, i[-1] * .01
def where(t):
    """逗號在整句的哪個位置（0～1）"""
    w = [c for c in t if c not in '。！？']; k = [i for i, c in enumerate(w) if c == '，']; n = len(w) - len(k); return [(i - j) / n for j, i in enumerate(k)]
def marks(x, sr, t):
    """每個逗號對到最近的一個停頓，其他停頓都算停錯地方"""
    P, a, b = pauses(x, sr); ok = set()
    for w in where(t):
        C = [(abs(((s + e) / 2 - a) / max(.1, b - a) - w), i) for i, (s, e) in enumerate(P)]
        if C and min(C)[0] < .2: ok.add(min(C)[1])
    return P, ok
def odd(x, sr, t): P, ok = marks(x, sr, t); return sum(e - s for i, (s, e) in enumerate(P) if i not in ok)
def tighten(x, sr, t):
    """不該停的地方把空白收短；逗號只留 0.2 秒左右"""
    P, ok = marks(x, sr, t); o = []; p = 0; f = int(sr * .008)
    for n, (s, e) in enumerate(P):
        keep = .2 if n in ok else .05
        if e - s <= keep: continue
        i, j = int((s + keep / 2) * sr), int((e - keep / 2) * sr); q = x[p:i].copy()
        if len(q) > f: q[-f:] *= np.linspace(1, 0, f)
        o.append(q); y = x[j:j + f] * np.linspace(0, 1, f); x[j:j + f] = y; p = j
    o.append(x[p:]); return np.concatenate(o)
def ir(sr, sec, dark, seed):
    r = np.random.default_rng(seed); n = int(sr * sec); t = np.arange(n) / sr; h = r.standard_normal(n) * np.exp(-t * 6.9 / sec) * np.minimum(1, t / .015); b, a = butter(2, (2200 if dark else 5600) / (sr / 2)); h = lfilter(b, a, h); return h / np.sqrt((h ** 2).sum())
def det(x, st):
    """重新取樣差一點點音高，疊起來像好幾個人一起說"""
    k = 2 ** (st / 12); n = int(len(x) / k); return np.interp(np.arange(n) * k, np.arange(len(x)), x)
def fx(x, sr, kind):
    x = np.asarray(x, np.float64); b, a = butter(2, 85 / (sr / 2), 'high'); x = lfilter(b, a, x); x = x / (np.abs(x).max() + 1e-9) * .7; ev = kind == 'evil'
    if ev: x = det(x, -1.1)   # 只低一點點，聽得清楚、不混濁
    T = 1.5 if ev else 2.3; n = len(x) + int(sr * T); y = np.zeros(n); y[:len(x)] += x
    for st, ms, g in ([(-.32, 19, .34), (.24, 33, .22)] if ev else [(.14, 15, .26), (-.16, 27, .26)]):
        z = det(x, st); i = int(sr * ms / 1000); z = z[:n - i]; y[i:i + len(z)] += g * z
    w = fftconvolve(y, ir(sr, T, ev, 9 if ev else 5))[:n]; w *= np.abs(y).max() / (np.abs(w).max() + 1e-9); o = y + (.3 if ev else .36) * w
    if ev:   # 話還沒說完，回音先從背後浮上來（倒放的回音），陰森但是乾淨
        h = ir(sr, .45, 1, 21)[::-1]; q = fftconvolve(y, h); s = len(h); q = q[s:s + n]; q = np.pad(q, (0, n - len(q))); o += .16 * q * np.abs(y).max() / (np.abs(q).max() + 1e-9)
    e = np.abs(o); i = np.where(e > e.max() * .014)[0]; o = o[:min(n, i[-1] + int(sr * .08))]; f = int(sr * .35); o[-f:] *= np.linspace(1, 0, f); return (o / np.abs(o).max() * .9).astype(np.float32)
def enc(x, sr, f): w = f'/tmp/g{os.getpid()}.wav'; sf.write(w, x, sr); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w, '-af', 'highpass=f=75,afftdn=nr=8:nf=-45:tn=1,loudnorm=I=-14:TP=-1.2:LRA=12', '-ac', '1', '-ar', '24000', '-c:a', 'libopus', '-b:a', '40k', f], check=True)
def takes(g, name, t, EM, out):
    """同一句錄兩種語氣，各自從好幾次裡挑最清楚、停頓最自然的"""
    for a, em in zip('ab', EM):
        f = f'{gen5.O}{g}_{name}{a}.ogg'
        if os.path.exists(f): continue
        r, rt, sr = gen5.ref(g, em); B = None
        for _ in range(NC):
            A = gen5.zv.generate(t, rt, r, sr, 1.0, 10); x = np.array(A.samples, np.float32)
            if len(x) < 2400: continue
            sd, ap, f0 = gen5.stat(x, A.sample_rate); s = gen5.sim(x, A.sample_rate, t); bad = odd(x, A.sample_rate, t); sc = 3 * min(s, .95) - 2 * ap + .1 * min(sd, 6) - 2.2 * bad
            if B is None or sc > B[0]: B = (sc, x, A.sample_rate, s, sd, bad, f0)
        out(tighten(B[1], B[2], t), B[2], f); print(g, f'{name}{a}', em, t, '相似', round(B[3], 2), '起伏', round(B[4], 1), '亂停', round(B[5], 2), '音高', round(B[6]), flush=True)
if who in x1.GOD:
    q = x1.GOD[who]; gen5.CH[who] = (q['sid'], q['pitch'], q['speed'], 1.0)
    for j, (t, EM) in enumerate(x1.god(who)): takes(who, f'say{j}', t, EM, lambda x, sr, f: enc(fx(x, sr, q['fx']), sr, f))
elif who == 'drv':
    q = x1.DRV; gen5.CH['drv'] = (q['sid'], q['pitch'], q['speed'], 1.0)
    for k, t, EM in x1.drv(): takes('drv', k, t, EM, gen5.save)
else:
    for j, (t, e) in enumerate(zip(x1.QT, x1.QE)): gen5.make(who, f'qc{j}', t, x1.E[e], NC)
