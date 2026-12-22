"""報牌重做：牌名、數字很短，模型常唸錯聲調（五筒→梧桐）。每張牌試說幾次（加句尾語氣、放慢一點），
用語音辨識比對「含聲調」的拼音挑最清楚的；舊的 v6 聲音也一起比，比較好才換。輸出 $OUT/<角色>_<代號>.ogg"""
import sys, os, re, json, difflib, subprocess, numpy as np
os.environ.setdefault('OUT', '/home/claude/tts/out6/')
import gen5 as G, tone, pyworld as _pw
_h = _pw.harvest
def _fast(x, fs, f0_floor=71.0, f0_ceil=800.0, frame_period=5.0):
    f0, t = _pw.dio(x, fs, f0_floor=f0_floor, f0_ceil=f0_ceil, frame_period=frame_period); return _pw.stonemask(x, f0, t, fs), t
_pw.harvest = _fast
from pypinyin import lazy_pinyin, Style
O = os.environ['OUT']; V6 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'voices', 'v6/'); I = json.load(open(V6 + 'index.json'))
p3 = lambda t: lazy_pinyin(re.sub(r'[^一-鿿]', '', t), style=Style.TONE3, neutral_tone_with_five=True)
def asr(x, sr):
    s = G.rec.create_stream(); z = np.zeros(int(sr * .3), np.float32); s.accept_waveform(sr, np.concatenate([z, np.asarray(x, np.float32), z])); G.rec.decode_stream(s); return s.result.text
def tsim(x, sr, t):
    g = asr(x, sr); r0 = difflib.SequenceMatcher(None, G.py(t), G.py(g)).ratio(); return tone.score(x, sr, t) + .6 * r0, g
def oldclip(c, k):
    q = I.get(c, {}).get(k)
    if not q: return None
    with open(V6 + c + '.bin', 'rb') as f: f.seek(q[0]); b = f.read(q[1])
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'pipe:0', '-ar', '24000', '-ac', '1', '-f', 'f32le', '-'], input=b, capture_output=True).stdout, dtype=np.float32); return x, b
def one(c, k, t):
    f = f'{O}{c}_{k}.ogg'
    if os.path.exists(f) or os.path.exists(f + '.keep'): return
    oc = oldclip(c, k); s0 = tsim(oc[0], 24000, t)[0] if oc is not None and len(oc[0]) else 0
    if s0 >= 1.55: open(f + '.keep', 'w').close(); return
    B = (s0, None, None, '舊'); sid, p, spd, fm = G.CH[c]
    for tx, sp in [(t, .9), (t, .8), (t, 1.0)]:
        k2 = G.ko.generate(tx, sid=sid, speed=spd * sp); x = np.array(k2.samples, np.float32)
        if len(x) < 1200 or np.abs(x).max() < .02: continue
        x = G.shape(x, k2.sample_rate, 1.15, p, .3, fm).astype(np.float32); q, g = tsim(x, k2.sample_rate, t)
        if q > B[0] + (.15 if B[1] is None else .01): B = (q, x, k2.sample_rate, g)
        if B[0] >= 1.5: break
    if B[1] is None: open(f + '.keep', 'w').close(); print(c, k, t, '保留舊的', round(s0, 2), flush=True); return
    G.save(B[1], B[2], f); print(c, k, t, round(s0, 2), '→', round(B[0], 2), B[3], flush=True)
if __name__ == '__main__':
    os.makedirs(O, exist_ok=True); pat = re.compile(sys.argv[2]) if len(sys.argv) > 2 else None
    for c in sys.argv[1].split(','):
        if G.V[c].get('nan'): continue
        for k, t in G.cards.items():
            if not pat or pat.search(k): one(c, k, t)
