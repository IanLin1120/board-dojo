"""語音包：每個角色一個檔 voices/v4/<角色>.bin（ogg/opus 接在一起），位置表在 voices/v4/index.json；字幕寫進 web/voice.json 打包進網頁"""
import os, sys, json, soundfile as sf
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here); from lines import *
root=os.path.join(here,'..','..'); O=sys.argv[1] if len(sys.argv)>1 else '/home/claude/tts/out4/'
T={'L':{c:{e:[t[0] if isinstance(t,tuple) else t for t in A] for e,A in L[c].items()} for c in L},'C':cards,
   'N':{c:'*' if V[c].get('nan') else [f'{e}{j}' for e,A in L[c].items() for j,t in enumerate(A) if isinstance(t,tuple)] for c in L}}   # N：講台語的句子，一定用語音包
T['N']={c:x for c,x in T['N'].items() if x}
json.dump(T,open(os.path.join(root,'web','voice.json'),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
if '--text' in sys.argv: sys.exit()
D=os.path.join(root,'voices','v4'); os.makedirs(D,exist_ok=True); ix={}; miss=[]; n=0
for c in L:
    X=ix[c]={}
    with open(os.path.join(D,c+'.bin'),'wb') as f:
        for k in [f'{e}{j}' for e,A in L[c].items() for j in range(len(A))]+list(cards):
            p=os.path.join(O,f'{c}_{k}.ogg')
            if not os.path.exists(p): miss.append(c+'_'+k); continue
            b=open(p,'rb').read(); X[k]=[f.tell(),len(b)]; f.write(b); n+=1
json.dump(ix,open(os.path.join(D,'index.json'),'w'),separators=(',',':')); print(n,'段，缺',len(miss),miss[:5],{c:os.path.getsize(os.path.join(D,c+'.bin'))>>10 for c in L})
