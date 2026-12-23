"""大富翁對話與天神惡魔的語音。用法：gen_talk.py <角色|god>；輸出 $OUT/<角色>_<代號>.ogg
華語用 ZipVoice（gen5），鐵牛、春嬌嬤講台語（nan6），天神惡魔先合成乾淨的聲音，再加上教堂回音與和聲，或低沉的疊音與轟鳴"""
import os, sys, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lines, talk
L = lines.L; lines.cards.clear()
for c in list(L):
    L[c].clear()
    for k in talk.CAT: L[c][k] = [(x.split('#')[0], x.split('#')[1]) if '#' in x else x for x in talk.T[c].get(k, '').split('|') if x]
who = sys.argv[1]
import gen5; gen5.E2.update(talk.EM_OF); NC = int(os.environ.get('NC', '5'))
def shift(x, sr, st, fm=1): return gen5.shape(x, sr, 1.0, 2 ** (st / 12), 0, fm)
def ir(sr, sec, dark, seed):
    from scipy.signal import butter, lfilter
    r = np.random.default_rng(seed); n = int(sr * sec); t = np.arange(n) / sr; h = r.standard_normal(n) * np.exp(-t * 6.9 / sec) * np.minimum(1, t / .02); b, a = butter(2, (1500 if dark else 5200) / (sr / 2)); h = lfilter(b, a, h); return h / np.sqrt((h ** 2).sum())
def fx(x, sr, kind):
    """holy：原聲＋很輕的高八度和微微走音的兩層（像合唱）＋大教堂回音；evil：壓低、疊上低八度、一點破音、暗回音和低頻轟鳴"""
    from scipy.signal import fftconvolve, butter, lfilter
    x = np.asarray(x, np.float64); x = x / (np.abs(x).max() + 1e-9) * .7; pad = lambda y, n: np.pad(y, (0, max(0, n - len(y))))[:n]
    if kind == 'holy':
        n = len(x); d = lambda y, ms: pad(np.concatenate([np.zeros(int(sr * ms / 1000)), y]), n); y = x + .2 * pad(shift(x, sr, 12), n) + .28 * d(pad(shift(x, sr, .18), n), 17) + .28 * d(pad(shift(x, sr, -.2), n), 26); T = 2.6; w = fftconvolve(y, ir(sr, T, 0, 5)); dry, wet = .95, .5
    else:
        lo = shift(x, sr, -3.5, .94); n = len(lo); y = lo + .75 * pad(shift(x, sr, -12, .86), n) + .3 * pad(shift(x, sr, -8, .9), n); y = np.tanh(y * 1.9) * .62; T = 2.0; w = fftconvolve(y, ir(sr, T, 1, 9)); dry, wet = 1.0, .42
    m = len(w); o = dry * pad(y, m) + wet * w * (np.abs(y).max() / (np.abs(w).max() + 1e-9)) * 1.1
    if kind == 'evil':
        r = np.random.default_rng(3).standard_normal(m); b, a = butter(2, [38 / (sr / 2), 95 / (sr / 2)], 'band'); g = lfilter(b, a, r); t = np.arange(m) / m; o += g / (np.abs(g).max() + 1e-9) * .22 * np.sin(np.pi * np.clip(t, 0, 1)) ** .6
    e = np.abs(o); i = np.where(e > e.max() * .012)[0]; o = o[:min(m, i[-1] + int(sr * .1))]; f = int(sr * .35); o[-f:] *= np.linspace(1, 0, f); return (o / np.abs(o).max() * .9).astype(np.float32)
def enc(x, sr, f):
    import soundfile as sf; w = f'/tmp/g{os.getpid()}.wav'; sf.write(w, x, sr); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w, '-af', 'highpass=f=32,loudnorm=I=-14:TP=-1.2:LRA=12', '-ac', '1', '-ar', '24000', '-c:a', 'libopus', '-b:a', '40k', f], check=True)
if who == 'god':
    for g, q in talk.GOD.items():
        gen5.CH[g] = (q['sid'], q['pitch'], q['speed'], 1.0)
        for j, t in enumerate(q['L'].split('|')):
            f = f'{gen5.O}{g}_say{j}.ogg'
            if os.path.exists(f): continue
            em = 'n' if q['fx'] == 'holy' else 'sly'; r, rt, sr = gen5.ref(g, em); B = gen5.best(t, r, rt, sr, q['speed'], NC, 3)
            if not B or B[3] < .8: B = gen5.plain(g, t) or B
            enc(fx(B[1], B[2], q['fx']), B[2], f); print(g, f'say{j}', t, '相似', round(B[3], 2), flush=True)
    gen5.CH['sys'] = (43, 1.05, 1.02, 1.0)
    for j, t in enumerate(talk.SYS.split('|')): gen5.make('sys', f'say{j}', t, 'joy', NC)
elif lines.V[who].get('nan'):
    import nan6; nan6.main([who])
else:
    for ev, A in L[who].items():
        for j, t in enumerate(A): gen5.make(who, f'{ev}{j}', t, gen5.E2.get(ev, 'n'), NC)
