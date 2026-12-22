"""合成角色語音。華語用 Kokoro（台灣讀音表）、台語用 MMS；逐小句合成，
用 WORLD 加上語調起伏、小句之間的輕重快慢、語尾助詞拉長上揚。可重跑續作"""
import sys, os, subprocess, numpy as np, sherpa_onnx, soundfile as sf, pyworld as pw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lines import *; import taiwan
W='/home/claude/tts/'; O=W+'out4/'; os.makedirs(O,exist_ok=True); K=W+'kokoro-multi-lang-v1_1/'; N=W+'vits-mms-nan/'; M=sherpa_onnx.OfflineTtsModelConfig; C=lambda m: sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=m))
taiwan.make(K+'lexicon-zh.txt',W+'lexicon-tw.txt');
mk=lambda lx: C(M(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=K+'model.onnx',voices=K+'voices.bin',tokens=K+'tokens.txt',data_dir=K+'espeak-ng-data',dict_dir=K+'dict',lexicon=K+'lexicon-us-en.txt,'+W+lx),num_threads=1)); ko=mk('lexicon-tw.txt'); na=C(M(vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=N+'model.onnx',lexicon='',tokens=N+'tokens.txt'),num_threads=1))
# 情緒：(語調起伏倍率, 平均音高倍率, 語速倍率)
EM=dict(hu=(1.35,1.06,1.04),zimo=(1.35,1.06,1.04),pon=(1.3,1.05,1.05),kong=(1.35,1.06,1),call=(1.35,1.05,1.05),start=(1.2,1.02,1),nice=(1.25,1.04,1),safe=(1.25,1.04,1),laugh=(1.45,1.08,1.08),taunt=(1.4,1.02,.95),cry=(1.3,1.1,.85),mad=(1.45,1.07,1.1),flip=(1.6,1.12,1.12),regret=(1.25,.96,.88),lose=(1.1,.95,.9),gun=(1.35,1.04,1),think=(1,.98,.92),eat=(1.35,1.04,1.05),combo=(1.45,1.08,1.1),flop=(1.2,1.02,1),oops=(1.3,1,.95),ting=(1.3,1.05,1),last=(1.3,1.05,1),bust=(1.3,.98,.95),lie=(1.3,1.02,1),cover=(1.1,.95,.92))
EM.update(rob=(1.5,1.1,1.1),slap=(1.4,1.08,1.1),slow=(1.35,1,.95),zero=(1.3,1.05,1),full=(1.4,1.06,1.02),out=(1.2,.96,.92),jump=(1.35,1.07,1.08),idle=(1.25,.99,.94),chi=(1.3,1.04,1.04))
# 語尾：每個人的尾音習慣（拉長倍率, 上揚半音）
TL=dict(man=(1.55,2.6),mi=(1.6,3.2),yue=(1.6,2.0),yo=(1.6,-1.2),jun=(1.2,.5),jiao=(1.25,-2.2),gin=(1.35,1.2),bao=(1.7,3.4),pri=(1.5,2.4),jie=(1.45,-1.4),stu=(1.35,2.0),dj=(1.4,1.6),cai=(1.35,1.0),wang=(1.4,2.0),lulu=(1.45,2.2),bo=(1.4,-.6),shi=(1.5,2.8),gu=(1.6,1.2)); PT=set('啦嘛喔耶捏囉吼呢吧呀欸喵嗎啊了')
PA=dict(man=.07,mi=.07,yue=.14,yo=.22,jun=.13,jiao=.04,gin=.12,niu=.08,bao=.2,pri=.12,jie=.2,stu=.08,dj=.06,ma=.14,cai=.05,wang=.05,lulu=.06,bo=.2,shi=.06,gu=.16)
import re, zlib
def raw(v,text,sp):
    a=na.generate(text,sid=0,speed=sp) if v.get('nan') else ko.generate(text,sid=v['sid'],speed=sp); return np.array(a.samples,dtype=np.float64),a.sample_rate
def trim(x,sr):
    e=np.abs(x)
    if not len(x) or e.max()<1e-4: return x[:0]
    i=np.where(e>max(.012,e.max()*.03))[0]; return x[max(0,i[0]-int(sr*.02)):min(len(x),i[-1]+int(sr*.07))]
def voice(ch,v,x,sr,R,P,last,end,q,rng,line):
    f0,t=pw.harvest(x,sr,f0_floor=60,f0_ceil=620); s=pw.cheaptrick(x,f0,t,sr); ap=pw.d4c(x,f0,t,sr); u=f0>0
    if u.sum()<=6: return x
    n=len(f0); m=np.exp(np.log(f0[u]).mean()); r=min(R,1.15) if v.get('nan') else R; g=np.zeros(n); g[u]=m*P*(f0[u]/m)**r; idx=np.where(u)[0]; step=np.ones(n)
    if line and not v.get('nan'):
        k=np.arange(n)/n; g[u]*=2**((.9-1.8*k[u])*(.5 if q else 1)/12)            # 一句話由高往低
        if last:
            w=min(int(.2/.005),len(idx)//2); z=idx[-w:]; L,up=TL.get(ch,(1.2,0))
            if end not in PT: L=1+(L-1)*.35; up*=.3
            if q: up=max(up,0)+2.5
            c=np.linspace(0,1,w)**1.4; g[z]*=2**(up*c/12); step[z[0]:z[-1]+1]=1/L
    if v.get('fm'):                                                                     # 聲道長短：小孩、女生短一點（共鳴往上移）
        b=s.shape[1]; qx=np.minimum(np.arange(b)/v['fm'],b-1); s=np.array([np.interp(qx,np.arange(b),y) for y in s])
    pos=[]; p=0.
    while p<n-1: pos.append(p); p+=step[int(p)]
    i=np.array(pos); j=i.astype(int); g=g[j]; g[g>0]=np.clip(g[g>0],55,640)
    return pw.synthesize(np.ascontiguousarray(g),np.ascontiguousarray(s[j]),np.ascontiguousarray(ap[j]),sr)
NV=dict(gin=dict(pitch=.9,speed=1.0),dj=dict(pitch=1.5,speed=1.15,fm=1.15),cai=dict(pitch=1.04,speed=1.2),wang=dict(pitch=1.0,speed=1.22),lulu=dict(pitch=1.5,speed=1.12,fm=1.15),bo=dict(pitch=.82,speed=.9,fm=.96),gu=dict(pitch=1.36,speed=.96,fm=1.12))   # 國台語夾雜的角色講台語時的聲音
def make(ch,key,text,ev=None):
    nan=isinstance(text,tuple); text=text[1] if nan else text
    f=f'{O}{ch}_{key}.ogg'
    if os.path.exists(f): return
    v=dict(NV[ch],nan=1) if nan and ch in NV else V[ch]; R,P,S=EM.get(ev,(1.08,1,1)); P*=v['pitch']; sp=v['speed']*S*(.88 if key[0]=='x' else 1); rng=np.random.default_rng(zlib.crc32((ch+key).encode()))
    if ev and not v.get('nan'):
        C_=[]
        for w,pn in re.findall(r'([^，。！？…]+)([，。！？…]*)',text):
            if C_ and len(C_[-1][0])<2: C_[-1]=(C_[-1][0]+'，'+w,pn)
            else: C_.append((w,pn))
    else: C_=[(text,'')]
    out=[]
    for i,(w,pn) in enumerate(C_):
        ex='！' in pn; k=1+(rng.uniform(-.05,.07) if len(C_)>1 else 0); x,sr=raw(v,w+(pn[:1] if pn and not v.get('nan') else ''),sp*k); x=trim(x,sr)
        if not len(x): print('空',ch,key,w); continue
        x=voice(ch,v,x,sr,R*(1.08 if ex and ev else 1),P*((1.05 if ex else .98) if len(C_)>1 else 1)*rng.uniform(.985,1.015),i==len(C_)-1 or '！' in pn,w[-1],'？' in pn,rng,bool(ev))
        x=x*((1.1 if ex else .92) if len(C_)>1 else 1); out.append(x)
        if i<len(C_)-1: out.append(np.zeros(int(sr*PA[ch]*(1.6 if pn[:1] in '…。' else 1)*rng.uniform(.7,1.3))))
    if not out: return
    x=np.concatenate(out); wv=f'/tmp/a{os.getpid()}.wav'; sf.write(wv,x.astype(np.float32),sr)
    subprocess.run(['ffmpeg','-v','error','-y','-i',wv,'-af','aresample=24000,highpass=f=70,acompressor=threshold=-20dB:ratio=2.2:attack=4:release=80:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=8,afade=t=in:d=0.008','-ac','1','-ar','24000','-c:a','libopus','-b:a','24k','-application','voip',f],check=True)
# 報牌：新角色直接拿聲音相近的角色來轉換（音高倍率、聲道倍率），不重新合成
BASE=dict(pri=('man',1.07,1.04),stu=('jiao',1.05,1.04),jie=('yue',.88,.97),bao=('mi',1.18,1.14),dj=('jiao',.98,1.0),cai=('yo',.98,1.02),gin=('jun',.88,.97),ma=('niu',1.45,1.13))
def derive(ch,k):
    f=f'{O}{ch}_{k}.ogg'; b,P,F=BASE[ch]; src=f'{O}{b}_{k}.ogg'
    if os.path.exists(f) or not os.path.exists(src): return
    wv=f'/tmp/d{os.getpid()}.wav'; subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-ar','24000',wv],check=True); x,sr=sf.read(wv); x=x.astype(np.float64)
    f0,t=pw.dio(x,sr,f0_floor=70,f0_ceil=600); f0=pw.stonemask(x,f0,t,sr); s=pw.cheaptrick(x,f0,t,sr); ap=pw.d4c(x,f0,t,sr); n=s.shape[1]; q=np.minimum(np.arange(n)/F,n-1); s=np.ascontiguousarray([np.interp(q,np.arange(n),y) for y in s])
    sf.write(wv,pw.synthesize(f0*P,s,ap,sr).astype(np.float32),sr); subprocess.run(['ffmpeg','-v','error','-y','-i',wv,'-af','loudnorm=I=-15:TP=-1.5:LRA=8','-ac','1','-ar','24000','-c:a','libopus','-b:a','24k','-application','voip',f],check=True)
if __name__=='__main__':
    G=sys.argv[1].split(',') if len(sys.argv)>1 else list(V)
    for ch in G:
        tn=V[ch].get('nan')
        for ev,A in L[ch].items():
            for j,t in enumerate(A): make(ch,f'{ev}{j}',t,ev)
    for ch in G:
        for k,t in cards.items(): derive(ch,k) if ch in BASE else make(ch,k,tw[k] if V[ch].get('nan') else t)
    print('完成',len(os.listdir(O)))
