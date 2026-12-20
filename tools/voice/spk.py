"""挑說話者：算 Kokoro 每位說話者的音高與聲紋，選出彼此差異最大的一組。python3 spk.py；模型放 /tmp/spk"""
import sherpa_onnx,numpy as np,soundfile as sf,pyworld as pw,json,sys
W='/home/claude/tts/';K=W+'kokoro-multi-lang-v1_1/';M=sherpa_onnx.OfflineTtsModelConfig
ko=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=M(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=K+'model.onnx',voices=K+'voices.bin',tokens=K+'tokens.txt',data_dir=K+'espeak-ng-data',dict_dir=K+'dict',lexicon=K+'lexicon-us-en.txt,'+W+'lexicon-tw.txt'),num_threads=2)))
ex=sherpa_onnx.SpeakerEmbeddingExtractor(sherpa_onnx.SpeakerEmbeddingExtractorConfig(model='/tmp/spk/3dspeaker_speech_campplus_sv_zh-cn_16k-common.onnx',num_threads=2))
def emb(x,sr):
    s=ex.create_stream(); s.accept_waveform(sr,np.asarray(x,np.float32)); s.input_finished(); e=np.array(ex.compute(s)); return e/np.linalg.norm(e)
if __name__=='__main__':
    print(ko.num_speakers); E={};F={}
    for i in range(3,ko.num_speakers):
        E2=[];f=[]
        for t in ('大家好，今天一起來玩牌，我先想一下喔。',):
            a=ko.generate(t,sid=i,speed=1.0); x=np.array(a.samples,np.float32); E2.append(emb(x,a.sample_rate)); f0,_=pw.harvest(x.astype(np.float64),a.sample_rate,f0_floor=60,f0_ceil=600,frame_period=10); u=f0[f0>0]; f.append(float(np.median(u)))
            sdv=float((12*np.log2(u/np.median(u))).std())
        e=sum(E2); E[i]=(e/np.linalg.norm(e)).tolist(); F[i]=(np.mean(f),sdv,0.); print(i,[round(v,2) for v in F[i]],flush=True)
    json.dump({'E':E,'F':F},open('/tmp/spk/spk.json','w'))

    import json,numpy as np,random
    d=json.load(open('/tmp/spk/spk.json')); E={int(k):np.array(v) for k,v in d['E'].items()}; F={int(k):v for k,v in d['F'].items()}
    W=[k for k in E if k<=57]; Mn=[k for k in E if k>=58]
    print('女',sorted((round(F[k][0]),k) for k in W)); print('男',sorted((round(F[k][0]),k) for k in Mn))
    S=lambda a,b: float(E[a]@E[b])
    def sel(P,n,seed):
        r=random.Random(seed); best=None
        for t in range(400):
            C=r.sample(P,n)
            for it in range(60):
                m=[(max(S(a,b) for b in C if b!=a),i) for i,a in enumerate(C)]; v,i=max(m); rest=[c for j,c in enumerate(C) if j!=i]; z=min((max(S(p,c) for c in rest),p) for p in P if p not in rest)
                if z[0]>=v-1e-9: break
                C[i]=z[1]
            v=max(S(a,b) for i,a in enumerate(C) for b in C[:i]); avg=np.mean([S(a,b) for i,a in enumerate(C) for b in C[:i]])
            if best is None or (v,avg)<best[:2]: best=(v,avg,C)
        return best
    for P,n in ((W,12),(Mn,8)):
        v,a,C=sel(P,n,1); print(round(v,2),round(a,2),sorted((round(F[c][0]),round(F[c][1],1),c) for c in C))
    print('舊',{(a,b):round(S(a,b),2) for a in (43,45,8,41) for b in (43,45,8,41) if a<b})
