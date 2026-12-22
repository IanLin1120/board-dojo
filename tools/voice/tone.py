"""用音高曲線粗略檢查短詞每個字的聲調（台灣華語：一聲高平、二聲上揚、三聲低降、四聲高降）"""
import re, numpy as np, pyworld as pw
from pypinyin import lazy_pinyin, Style
def tones(t): return [int(x[-1]) for x in lazy_pinyin(re.sub(r'[^一-鿿]', '', t), style=Style.TONE3, neutral_tone_with_five=True)]
def score(x, sr, t):
    T = tones(t); x = np.asarray(x, np.float64); f0, tt = pw.harvest(x, sr, f0_floor=70, f0_ceil=700, frame_period=5); u = np.where(f0 > 0)[0]
    if len(u) < 10 or not T: return 0.0
    st = 12 * np.log2(f0[u] / np.median(f0[u])); n = len(T); seg = np.array_split(np.arange(len(u)), n); ok = 0
    for k, (tn, s) in enumerate(zip(T, seg)):
        y = st[s]
        if len(y) < 4: continue
        m = y.mean(); a = y[:max(2, len(y) // 3)].mean(); b = y[-max(2, len(y) // 3):].mean(); d = b - a
        if tn == 1: ok += (m > -1.5 and abs(d) < 2.5)
        elif tn == 2: ok += d > 1.0
        elif tn == 3: ok += (m < -.5 and d < 1.5) or (k == n - 1 and m < 0 and d > 1.5 and a < -1)
        elif tn == 4: ok += d < -1.5
        else: ok += 1
    return ok / n
