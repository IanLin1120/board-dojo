"""合成角色語音。華語用 Kokoro（台灣讀音表）、台語用 MMS；情緒句用 WORLD 放大語調起伏。可重跑續作"""
import sys, os, subprocess, numpy as np, sherpa_onnx, soundfile as sf, pyworld as pw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lines import *; import taiwan
W='/home/claude/tts/'; O=W+'out2/'; os.makedirs(O,exist_ok=True); K=W+'kokoro-multi-lang-v1_1/'; N=W+'vits-mms-nan/'; M=sherpa_onnx.OfflineTtsModelConfig; C=lambda m: sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=m))
taiwan.make(K+'lexicon-zh.txt',W+'lexicon-tw.txt')
ko=C(M(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=K+'model.onnx',voices=K+'voices.bin',tokens=K+'tokens.txt',data_dir=K+'espeak-ng-data',dict_dir=K+'dict',lexicon=K+'lexicon-us-en.txt,'+W+'lexicon-tw.txt'),num_threads=2)); na=C(M(vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=N+'model.onnx',lexicon='',tokens=N+'tokens.txt'),num_threads=2))
# 情緒：(語調起伏倍率, 平均音高倍率, 語速倍率)
EM=dict(hu=(1.35,1.06,1.04),zimo=(1.35,1.06,1.04),pon=(1.3,1.05,1.05),kong=(1.35,1.06,1),call=(1.35,1.05,1.05),start=(1.2,1.02,1),nice=(1.25,1.04,1),safe=(1.25,1.04,1),laugh=(1.45,1.08,1.08),taunt=(1.4,1.02,.95),cry=(1.3,1.1,.85),mad=(1.45,1.07,1.1),flip=(1.6,1.12,1.12),regret=(1.25,.96,.88),lose=(1.1,.95,.9),gun=(1.35,1.04,1),think=(1,.98,.92),eat=(1.35,1.04,1.05),combo=(1.45,1.08,1.1),flop=(1.2,1.02,1),oops=(1.3,1,.95),ting=(1.3,1.05,1),last=(1.3,1.05,1),bust=(1.3,.98,.95),lie=(1.3,1.02,1),cover=(1.1,.95,.92))
def make(ch,key,text,ev=None):
    f=f'{O}{ch}_{key}.ogg'
    if os.path.exists(f): return
    v=V[ch]; R,P,S=EM.get(ev,(1.08,1,1)); P*=v['pitch']; sp=v['speed']*S*(.88 if key[0]=='x' else 1)
    a=na.generate(text,sid=0,speed=sp) if v.get('nan') else ko.generate(text,sid=v['sid'],speed=sp); x=np.array(a.samples,dtype=np.float64); sr=a.sample_rate
    if not len(x): print('空',ch,key,text); return
    e=np.abs(x); i=np.where(e>max(.012,e.max()*.03))[0]; x=x[max(0,i[0]-int(sr*.02)):min(len(x),i[-1]+int(sr*.08))]
    f0,t=pw.harvest(x,sr,f0_floor=65,f0_ceil=620); sp_=pw.cheaptrick(x,f0,t,sr); ap=pw.d4c(x,f0,t,sr); u=f0>0
    if u.sum()>6:
        m=np.exp(np.log(f0[u]).mean()); r=min(R,1.15) if v.get('nan') else R; f0[u]=np.clip(m*P*(f0[u]/m)**r,60,620)
        if v.get('nan') and P<.95:  # 長者：聲道略長
            n=sp_.shape[1]; q=np.minimum(np.arange(n)/.95,n-1); sp_=np.array([np.interp(q,np.arange(n),s) for s in sp_])
        x=pw.synthesize(f0,np.ascontiguousarray(sp_),ap,sr)
    sf.write('/tmp/a.wav',x.astype(np.float32),sr)
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/a.wav','-af','aresample=24000,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=4:release=80:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=8,afade=t=in:d=0.008','-ac','1','-ar','24000','-c:a','libopus','-b:a','24k','-application','voip',f],check=True)
if __name__=='__main__':
    for ch in V:
        tn=V[ch].get('nan')
        for ev,A in L[ch].items():
            for j,t in enumerate(A): make(ch,f'{ev}{j}',t[1] if tn else t,ev)
    for ch in V:
        for k,t in cards.items(): make(ch,k,tw[k] if V[ch].get('nan') else t)
    print('完成',len(os.listdir(O)))
