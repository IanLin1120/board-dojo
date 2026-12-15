import sys, os, json, io, subprocess, numpy as np, sherpa_onnx, soundfile as sf, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lines import *
W='/home/claude/tts/'; O=W+'out/'; os.makedirs(O,exist_ok=True); K=W+'kokoro-multi-lang-v1_1/'; N=W+'vits-mms-nan/'; M=sherpa_onnx.OfflineTtsModelConfig; C=lambda m: sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=m))
ko=C(M(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=K+'model.onnx',voices=K+'voices.bin',tokens=K+'tokens.txt',data_dir=K+'espeak-ng-data',dict_dir=K+'dict',lexicon=K+'lexicon-us-en.txt,'+K+'lexicon-zh.txt'),num_threads=2)); na=C(M(vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=N+'model.onnx',lexicon='',tokens=N+'tokens.txt'),num_threads=2))
SLOW={'manm29','yom29','yuem34','junm4'}  # 辨識不清楚的，放慢重唸
def make(ch,key,text,bright=False):
    f=f'{O}{ch}_{key}.ogg'
    if os.path.exists(f): return
    v=V[ch]; sp=v['speed']*(1.06 if bright else 1)*(.86 if key[0]=='x' or ch+key in SLOW else 1)/v['pitch']
    if v.get('nan'): a=na.generate(text,sid=0,speed=sp)
    else: a=ko.generate(text,sid=v['sid'],speed=sp)
    x=np.array(a.samples,dtype=np.float32); sr=a.sample_rate
    if not len(x): print('空',ch,key,text); return
    e=np.abs(x); th=max(.012,e.max()*.03); i=np.where(e>th)[0]; x=x[max(0,i[0]-int(sr*.02)):min(len(x),i[-1]+int(sr*.08))]
    sf.write('/tmp/a.wav',x,sr); p=v['pitch']*(1.025 if bright else 1)
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/a.wav','-af',f'asetrate={int(sr*p)},aresample=24000,highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=4:release=80:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=7,afade=t=in:d=0.008','-ac','1','-ar','24000','-c:a','libopus','-b:a','24k','-application','voip',f],check=True)
for ch in V:
    tnan=V[ch].get('nan')
    for ev,A in L[ch].items():
        for j,t in enumerate(A): make(ch,f'{ev}{j}',t[1] if tnan else t,ev in('hu','zimo','pon','kong','call','nice','safe','start'))
    for k,t in cards.items(): make(ch,k,tw[k] if tnan else t)
    print(ch,len([x for x in os.listdir(O) if x.startswith(ch+'_')]),flush=True)
