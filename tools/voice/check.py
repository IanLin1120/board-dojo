"""用語音辨識聽一遍華語語音，和台詞比對拼音（不管聲調），列出差異大的。python3 check.py"""
import sys, os, glob, json, re, difflib, subprocess, numpy as np, sherpa_onnx
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lines import *
from pypinyin import lazy_pinyin
D=glob.glob('/home/claude/tts/sherpa-onnx-sense-voice*/')[0]; M=[f for f in glob.glob(D+'*.onnx')]; m=[x for x in M if 'int8' in x] or M
R=sherpa_onnx.OfflineRecognizer.from_sense_voice(model=m[0],tokens=D+'tokens.txt',num_threads=2,language='zh',use_itn=False); O='/home/claude/tts/out3/'; bad=[]; n=0; tot=0
py=lambda t: ''.join(lazy_pinyin(re.sub(r'[^一-鿿A-Za-z]','',t))).lower()
for c in V:
    if V[c].get('nan'): continue
    J=[(f'{e}{j}',t) for e,A in L[c].items() for j,t in enumerate(A)]+list(cards.items())
    for k,t in J:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{O}{c}_{k}.ogg','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,dtype=np.float32); s=R.create_stream(); s.accept_waveform(16000,np.concatenate([np.zeros(4800,np.float32),x,np.zeros(4800,np.float32)])); R.decode_stream(s); g=s.result.text; r=difflib.SequenceMatcher(None,py(t),py(g)).ratio(); n+=1; tot+=r
        if r<.6: bad.append((c,k,t,g,round(r,2)))
print(n,'句 平均相似',round(tot/n,3),'低於 .6：',len(bad)); [print(*b) for b in bad]
