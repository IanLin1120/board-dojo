"""台語句子 v6：MMS 唸台語（只有一個人的聲音）→ 調成角色的音高與快慢 → OpenVoice（MIT）換成這個角色自己的音色，
所以同一個角色講國語和台語是同一個聲音，鐵牛、春嬌嬤也各有各的聲音。
用法：python3 nan6.py <角色,角色>；輸出 $OUT；需要 $OV（OpenVoice 原始碼）、$OVC（converter 的 config.json、checkpoint.pth）"""
import sys, os, zlib, subprocess, types, numpy as np, torch, librosa, soundfile as sf, pyworld as pw, sherpa_onnx
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import gen5; from gen5 import CH, EM, E2, shape, ko, AF, K
from lines import *
sys.path.insert(0, os.environ['OV']); from openvoice.models import SynthesizerTrn; from openvoice.mel_processing import spectrogram_torch; from openvoice import utils
W, O = gen5.W, gen5.O; M = sherpa_onnx.OfflineTtsModelConfig; N = W + 'vits-mms-nan/'
na = sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=M(vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=N + 'model.onnx', lexicon='', tokens=N + 'tokens.txt'), num_threads=2)))
hp = utils.get_hparams_from_file(os.environ['OVC'] + '/config.json'); net = SynthesizerTrn(len(getattr(hp, 'symbols', [])), hp.data.filter_length // 2 + 1, n_speakers=hp.data.n_speakers, **hp.model).eval()
net.load_state_dict(torch.load(os.environ['OVC'] + '/checkpoint.pth', map_location='cpu')['model'], strict=False); SR = hp.data.sampling_rate
def spec(x): y = torch.FloatTensor(np.asarray(x, np.float32))[None]; return spectrogram_torch(y, hp.data.filter_length, SR, hp.data.hop_length, hp.data.win_length, center=False)
def se(x):
    with torch.no_grad(): return net.ref_enc(spec(x).transpose(1, 2)).unsqueeze(-1)
def conv(x, a, b, tau=.3):
    with torch.no_grad(): s = spec(x); return net.voice_conversion(s, torch.LongTensor([s.size(-1)]), sid_src=a, sid_tgt=b, tau=tau)[0][0, 0].numpy()
rs = lambda x, a: librosa.resample(np.asarray(x, np.float32), orig_sr=a, target_sr=SR)
REF = ['大家好，今天我們一起來玩牌，輸的人要請喝珍珠奶茶喔。', '等一下，讓我想一想，這一步到底要怎麼走才會贏呢？', '好啊，那我們就開始吧，等一下輪到你的時候，我再跟你說。']
def f0m(x, sr): f, _ = pw.harvest(np.asarray(x, np.float64), sr, f0_floor=60, f0_ceil=700); u = f[f > 0]; return float(np.exp(np.log(u).mean())) if len(u) > 8 else 0
def trim(x, sr): e = np.abs(x); i = np.where(e > max(.01, e.max() * .03))[0]; return x[max(0, i[0] - int(sr * .02)):i[-1] + int(sr * .07)] if len(i) else x[:0]
def main(chs):
    srcs = None
    for c in chs:
        sid, p, sp, fm = CH[c]; R = []
        for t in REF: k = ko.generate(t, sid=sid, speed=sp); R.append(rs(shape(k.samples, k.sample_rate, 1.2, p, .3, fm), k.sample_rate))
        tgt = se(np.concatenate(R)); F = f0m(np.concatenate(R), SR); n = 0; speed = {'ma': .93, 'bo': .88, 'gu': .95, 'niu': 1.08}.get(c, min(1.18, sp * 1.06))
        J = [(f'{e}{j}', t[1], e) for e, A in L[c].items() for j, t in enumerate(A) if isinstance(t, tuple)] + ([(k, tw[k], None) for k in cards] if V[c].get('nan') else [])
        for k, t, e in J:
            f = f'{O}{c}_{k}.ogg'
            if os.path.exists(f): continue
            try:
                r, pe, se_, arc, _ = EM[E2.get(e, 'n')] if e else EM['n']; a = na.generate(t, sid=0, speed=speed * (1 + (se_ - 1) * .7) * (1 if e else .92)); x = trim(np.array(a.samples, np.float64), a.sample_rate)
                if len(x) < 1200: print(c, k, '沒有聲音', flush=True); continue
                m = f0m(x, a.sample_rate) or F; fx = 1.1 if F / m > 1.3 else 1; y = rs(shape(x, a.sample_rate, 1 + (r - 1) * .3, F * (1 + (pe - 1) * .7) / m, arc * .5, fx), a.sample_rate); y = np.pad(y, (int(SR * .1), int(SR * .1))); z = trim(conv(y, se(np.tile(y, 3)), tgt), SR)
                if len(z) < 1200 or np.abs(z).max() < .02: print(c, k, '沒有聲音', flush=True); continue
                gen5.save(z, SR, f); n += 1; print(c, k, '台語 音高', round(m), '→', round(f0m(z, SR)), '目標', round(F), '秒', round(len(z) / SR, 2), flush=True)
            except Exception as q: print(c, k, '失敗', repr(q), flush=True)
        print(c, '完成', n, '/', len(J), flush=True)
if __name__ == '__main__': main(sys.argv[1].split(','))
