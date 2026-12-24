"""語音 v5／v6：ZipVoice（Apache 2.0）。每個角色、每種情緒先做一段「參考音」，ZipVoice 照著它的語氣說台詞，
輸出直接使用，不再經過變聲後製（少掉電子雜音）；每句試說幾次，用語音辨識和雜訊、語調起伏挑最好的。
用法：python3 gen5.py <角色,角色> [只做符合的代號]；輸出資料夾 $OUT"""
import sys, os, re, glob, zlib, difflib, subprocess, numpy as np, sherpa_onnx, soundfile as sf, pyworld as pw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lines import *; import taiwan
from pypinyin import lazy_pinyin
W = os.environ.get('TTS', '/home/claude/tts/'); O = os.environ.get('OUT', W + 'out5/'); os.makedirs(O + 'ref', exist_ok=True); NT = int(os.environ.get('NT', '2'))
K = W + 'kokoro-multi-lang-v1_1/'; Z = glob.glob(W + 'sherpa-onnx-zipvoice-distill-fp32*/')[0]; D = glob.glob(W + 'sherpa-onnx-sense-voice*/')[0]
M = sherpa_onnx.OfflineTtsModelConfig; C = lambda m: sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=m))
taiwan.make(K + 'lexicon-zh.txt', W + 'lexicon-tw.txt'); taiwan.zip_make(Z + 'lexicon.txt', W + 'lexicon-ztw.txt', Z + 'tokens.txt')
ko = C(M(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=K + 'model.onnx', voices=K + 'voices.bin', tokens=K + 'tokens.txt', data_dir=K + 'espeak-ng-data', dict_dir=K + 'dict', lexicon=K + 'lexicon-us-en.txt,' + W + 'lexicon-tw.txt'), num_threads=NT))
zv = C(M(zipvoice=sherpa_onnx.OfflineTtsZipvoiceModelConfig(tokens=Z + 'tokens.txt', encoder=Z + 'encoder.onnx', decoder=Z + 'decoder.onnx', vocoder=W + 'vocos_24khz.onnx', data_dir=Z + 'espeak-ng-data', lexicon=W + 'lexicon-ztw.txt', guidance_scale=2.0), num_threads=NT))
rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(model=[f for f in glob.glob(D + '*.onnx') if 'int8' in f][0], tokens=D + 'tokens.txt', num_threads=NT, language='zh', use_itn=False)
py = lambda t: ''.join(lazy_pinyin(re.sub(r'[^一-鿿A-Za-z]', '', t))).lower()
# 比對用的標準讀音：照我們自己的發音表（破音字才不會比錯），聲調也算分
_LX = {}
for _l in open(W + 'lexicon-ztw.txt', encoding='utf-8'): _w, _p = _l.rstrip('\n').split(' ', 1); _LX[_w] = re.findall(r'(?:\S+0 )?\S+[1-5](?= |$)', _p)
_LX = {w: [x.strip().replace('0 ', '').replace(' ', '') for x in p] for w, p in _LX.items() if len(p) == len(w)}; _MX = max(map(len, _LX))
def want_py(t):
    o, i = [], 0
    while i < len(t):
        for n in range(min(_MX, len(t) - i), 0, -1):
            if t[i:i + n] in _LX: o += _LX[t[i:i + n]]; i += n; break
        else: i += 1
    return o
def tone_ok(t, g):
    from pypinyin import Style
    a, b = want_py(t), lazy_pinyin(re.sub(r'[^一-鿿]', '', g), style=Style.TONE3, neutral_tone_with_five=True); return difflib.SequenceMatcher(None, a, b).ratio() if a else 1
def sim(x, sr, t):
    s = rec.create_stream(); z = np.zeros(int(sr * .3), np.float32); s.accept_waveform(sr, np.concatenate([z, np.asarray(x, np.float32), z])); rec.decode_stream(s); g = s.result.text; a = ''.join(x[:-1] for x in want_py(t)); return .7 * difflib.SequenceMatcher(None, a, py(g)).ratio() + .3 * tone_ok(t, g)
def stat(x, sr):
    x = np.asarray(x, np.float64); f0, t = pw.harvest(x, sr, f0_floor=60, f0_ceil=700); u = f0 > 0
    if u.sum() < 8: return 0, 1, 0
    ap = pw.d4c(x, f0, t, sr); st = 12 * np.log2(f0[u] / np.exp(np.log(f0[u]).mean())); return float(st.std()), float(ap[u].mean()), float(np.exp(np.log(f0[u]).mean()))
# 角色：說話者、音高、語速、聲道（>1 比較像小孩）
# v6：二十位各用不同的說話者（tools/voice/spk.py 用聲紋挑過，任兩位的相似度都在 0.42 以下）
CH = dict(man=(43, 1.03, 1.06, 1), jiao=(21, 1.12, 1.14, 1), yue=(24, 1.06, .97, 1), mi=(41, 1.12, 1.05, 1.03), bao=(23, 1.16, .94, 1.12), pri=(11, 1.06, 1.02, 1.02), jie=(25, .94, .93, .98), stu=(14, 1.08, 1.05, 1), dj=(52, 1.04, 1.14, 1), lulu=(20, 1.04, 1.08, 1), gu=(45, .97, .95, 1), ma=(46, 1.14, .92, 1), jun=(94, 1.0, 1.04, 1), yo=(71, 1.16, .9, 1), gin=(74, .98, 1.0, 1), cai=(102, 1.04, 1.14, 1), wang=(99, 1.0, 1.16, 1), bo=(68, .96, .9, .98), shi=(98, 1.42, 1.08, 1.1), niu=(64, 1.0, 1.06, 1),
          wu=(75, 1.12, 1.12, 1), ala=(65, 1.04, 1.06, 1),
          mer=(7, 1.14, 1.04, 1.03), qian=(9, 1.02, .96, 1),
          fu=(89, 1.36, 1.06, 1.08), hong=(73, 1.12, 1.16, 1), bi=(93, .96, .92, 1), fei=(50, 1.0, .96, 1), hai=(53, 1.08, 1.12, 1), tang=(36, 1.14, 1.0, 1.03))
# v3.24：有些女角聽起來像男生。悠悠換成女聲，薇姐、春嬌嬤把聲音調高；FLOOR 是平均音高的下限，低於這個數字的錄音扣分重錄
CH.update(yo=(28, 1.06, .88, 1), jie=(25, 1.1, .93, 1), ma=(56, 1.08, .92, 1))
FLOOR = dict(man=235, jiao=205, yue=200, mi=250, bao=250, pri=240, jie=192, stu=215, dj=215, lulu=212, gu=195, ma=188, mer=210, qian=198, yo=195, fei=198, hai=212, tang=235)
# v3.9 新角色：和其他人的聲紋相似度都在 0.41 以下
# 台式綜藝類型的原創角色：語調起伏更大、句尾往上揚
SHOW = {'wang', 'lulu', 'gin', 'cai', 'dj'}; SREF = {'joy': '來來來，各位觀眾朋友，今天的節目，真的是太精彩了啦，掌聲在哪裡！', 'n': '好，接下來喔，我們就請這位來賓，來幫我們示範一下啦！'}
# 情緒：(語調起伏, 音高, 語速, 整句弧度, 參考句)
EM = {'joy': (1.75, 1.12, 1.08, 2.0, '哇，真的假的！我居然贏了耶，太開心了啦，哈哈！'), 'mad': (1.6, 1.08, 1.12, 1.0, '喂！你到底在幹嘛啦！我真的快要被你氣死了！'), 'sad': (1.35, .98, .86, -1.0, '嗚，怎麼會這樣啦，人家真的好難過喔。'), 'sly': (1.6, 1.0, .95, 1.5, '喔？就這樣而已喔，看來你今天，是贏不了我的囉。'), 'wow': (1.8, 1.14, 1.04, 2.5, '咦？等一下，怎麼會是這張！也太誇張了吧！'), 'n': (1.3, 1.0, 1.0, .5, '好啊，那我們就開始吧，等一下輪到你的時候，我再跟你說。')}
EV = dict(joy='start chi pon kong hu zimo nice laugh call combo jump full safe ting last eat win', mad='mad flip rob slap', sad='cry lose regret slow out pass', sly='taunt gloat idle', wow='gun oops flop zero')
E2 = {e: k for k, v in EV.items() for e in v.split()}
def shape(x, sr, R, P, arc, fm):
    x = np.asarray(x, np.float64); f0, t = pw.harvest(x, sr, f0_floor=60, f0_ceil=650); s = pw.cheaptrick(x, f0, t, sr); ap = pw.d4c(x, f0, t, sr); u = f0 > 0; m = np.exp(np.log(f0[u]).mean()); g = np.zeros_like(f0); g[u] = m * P * (f0[u] / m) ** R; g[u] *= 2 ** (arc * np.sin(np.arange(len(f0))[u] / len(f0) * 3.1416) / 12); g[u] = np.clip(g[u], 60, 640)
    if fm != 1: b = s.shape[1]; q = np.minimum(np.arange(b) / fm, b - 1); s = np.ascontiguousarray([np.interp(q, np.arange(b), y) for y in s])
    return pw.synthesize(g, s, ap, sr)
def best(text, ref, rt, sr, sp, n, want, steps=8, lo=0):
    B = None
    for i in range(n):
        a = zv.generate(text, rt, ref, sr, sp, steps); x = np.array(a.samples, np.float32)
        if len(x) < 2400: continue
        sd, ap, f0 = stat(x, a.sample_rate); q = sim(x, a.sample_rate, text); sc = 3 * min(q, .92) - 2.2 * ap + .09 * min(sd, want) - (.6 + (lo - f0) / 40 if f0 < lo else 0)
        if B is None or sc > B[0]: B = (sc, x, a.sample_rate, q, sd, ap, f0)
        if i and B[3] > .85 and B[4] > want * .8 and B[6] >= lo: break
    return B
def ref(c, e):
    f = f'{O}ref/{c}_{e}.wav'; R, P, S, arc, t = EM[e]
    if c in SHOW: R *= 1.12; arc += .8; t = SREF.get(e, t)
    if not os.path.exists(f):
        sid, p, sp, fm = CH[c]; k = ko.generate(t, sid=sid, speed=sp * S); q = shape(k.samples, k.sample_rate, R, p * P, arc, fm); B = best(t, list(map(float, q * .9)), t, k.sample_rate, 1.0, 6, 6, 16, FLOOR.get(c, 0)); sf.write(f, B[1], B[2]); print('參考', c, e, [round(v, 2) for v in B[3:]], flush=True)
    x, sr = sf.read(f, dtype='float32'); return list(map(float, x)), t, sr
AF = 'highpass=f=75,afftdn=nr=8:nf=-42:tn=1,equalizer=f=7500:t=q:w=1.1:g=-2,acompressor=threshold=-20dB:ratio=1.8:attack=8:release=120:makeup=1.5,loudnorm=I=-15:TP=-1.5:LRA=11,afade=t=in:d=0.01'
def save(x, sr, f):
    e = np.abs(x); i = np.where(e > max(.01, e.max() * .025))[0]; x = x[max(0, i[0] - int(sr * .03)):min(len(x), i[-1] + int(sr * .1))]; wv = f'/tmp/v{os.getpid()}.wav'; sf.write(wv, x, sr); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', wv, '-af', AF, '-ac', '1', '-ar', '24000', '-c:a', 'libopus', '-b:a', '32k', f], check=True)
def plain(c, t):
    """備用：很短的字（數字、牌名）ZipVoice 偶爾會唸不清楚或整段空白，改用 Kokoro 直接唸，再套上角色的音高"""
    sid, p, sp, fm = CH[c]; k = ko.generate(t, sid=sid, speed=sp * .95); x = np.array(k.samples, np.float32)
    if len(x) < 1200 or np.abs(x).max() < .02: return None
    x = shape(x, k.sample_rate, 1.15, p, .3, fm).astype(np.float32); sd, ap, _ = stat(x, k.sample_rate); return (0, x, k.sample_rate, sim(x, k.sample_rate, t), sd, ap)
def make(c, k, t, e, n=3):
    f = f'{O}{c}_{k}.ogg'
    if os.path.exists(f): return
    try:
        r, rt, sr = ref(c, e); B = best(t, r, rt, sr, 1.0 if k[0] != 'x' else .95, n, 5 if e != 'n' else 3.5, lo=FLOOR.get(c, 0))
        if B and np.abs(B[1]).max() < .02: B = None
        if not B or B[3] < .82:
            Q = plain(c, t)
            if Q and (not B or Q[3] > B[3] + .03): B = Q
        if B: save(B[1], B[2], f); print(c, k, t, '相似', round(B[3], 2), '起伏', round(B[4], 1), '雜訊', round(B[5], 2), '音高', round(stat(B[1], B[2])[2]), flush=True)
        else: print(c, k, t, '沒有聲音', flush=True)
    except Exception as x: print(c, k, t, '失敗', repr(x), flush=True)
if __name__ == '__main__':
    pat = re.compile(sys.argv[2]) if len(sys.argv) > 2 else None; NC = int(os.environ.get('NC', '3'))
    import json; RD = json.load(open(os.environ['REDO'])) if os.environ.get('REDO') else None
    if RD:   # 只重錄發音有改的句子
        for c in sys.argv[1].split(','):
            T = {f'{ev}{j}': (t, E2.get(ev, 'n')) for ev, A in L[c].items() for j, t in enumerate(A) if isinstance(t, str)}; T.update({k: (t, 'n') for k, t in cards.items()})
            for k in RD.get(c, []): make(c, k, T[k][0], T[k][1], NC)
        sys.exit()
    for c in sys.argv[1].split(','):
        for ev, A in L[c].items():
            for j, t in enumerate(A):
                if isinstance(t, str) and (not pat or pat.search(ev + str(j))): make(c, f'{ev}{j}', t, E2.get(ev, 'n'))
        for k, t in cards.items():
            if not pat or pat.search(k): make(c, k, t, 'n', 2)
