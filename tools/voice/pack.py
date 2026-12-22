"""語音包：每個角色一個檔 voices/v8/<角色>.bin（ogg/opus 接在一起），位置表在 voices/v8/index.json；字幕寫進 web/voice.json 打包進網頁"""
import os, sys, json, soundfile as sf
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here); from lines import *
root=os.path.join(here,'..','..'); O=sys.argv[1] if len(sys.argv)>1 else '/home/claude/tts/out4/'
T={'L':{c:{e:[t[0] if isinstance(t,tuple) else t for t in A] for e,A in L[c].items()} for c in L},'C':cards,
   'N':{c:'*' if V[c].get('nan') else [f'{e}{j}' for e,A in L[c].items() for j,t in enumerate(A) if isinstance(t,tuple)] for c in L}}   # N：講台語的句子，一定用語音包
T['N']={c:x for c,x in T['N'].items() if x}
json.dump(T,open(os.path.join(root,'web','voice.json'),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
if '--text' in sys.argv: sys.exit()
V4=os.path.join(root,'voices','v4'); I4=json.load(open(os.path.join(V4,'index.json')))
def old(c,k):   # 萬一有沒合成成功的，才沿用 v4
    q=I4.get(c,{}).get(k)
    if not q: return None
    with open(os.path.join(V4,c+'.bin'),'rb') as f: f.seek(q[0]); return f.read(q[1])
D=os.path.join(root,'voices','v8'); os.makedirs(D,exist_ok=True)
P=os.path.join(root,'voices','v7')   # 上一版
I6=json.load(open(os.path.join(P,'index.json'))) if os.path.exists(os.path.join(P,'index.json')) else {}
B6={c:open(os.path.join(P,c+'.bin'),'rb').read() for c in I6 if os.path.exists(os.path.join(P,c+'.bin'))}
def prev(c,k):   # 沒有重做的句子沿用目前 v6
    q=I6.get(c,{}).get(k); return B6[c][q[0]:q[0]+q[1]] if q and c in B6 else None
ix={}; miss=[]; n=new=0
for c in L:
    X=ix[c]={}
    with open(os.path.join(D,c+'.bin'),'wb') as f:
        for k in [f'{e}{j}' for e,A in L[c].items() for j in range(len(A))]+list(cards):
            p=os.path.join(O,f'{c}_{k}.ogg')
            b=open(p,'rb').read() if os.path.exists(p) else (prev(c,k) or old(c,k))
            if not b: miss.append(c+'_'+k); continue
            new+=os.path.exists(p)
            X[k]=[f.tell(),len(b)]; f.write(b); n+=1
json.dump(ix,open(os.path.join(D,'index.json'),'w'),separators=(',',':')); need=[int(a[7:]) for a in sys.argv if a.startswith('--need=')]; print('新合成',new,'段')
if need and new<need[0]: sys.exit(f'新合成的聲音只有 {new} 段，少於 {need[0]}，不打包')
print(n,'段，缺',len(miss),miss[:5],{c:os.path.getsize(os.path.join(D,c+'.bin'))>>10 for c in L})
