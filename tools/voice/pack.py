"""把合成好的語音包成一個檔：voices/v2.bin（ogg/opus 接在一起）＋ voices/v2.json（位置、長度、毫秒）；字幕文字寫進 web/voice.json 打包進網頁"""
import os, sys, json, soundfile as sf
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here); from lines import *
root=os.path.join(here,'..','..'); O=sys.argv[1] if len(sys.argv)>1 else '/home/claude/tts/out2/'
T={'L':{c:{e:[t[0] if isinstance(t,tuple) else t for t in A] for e,A in L[c].items()} for c in L},'C':cards}; json.dump(T,open(os.path.join(root,'web','voice.json'),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
if '--text' in sys.argv: sys.exit()
ix={}; miss=[]; os.makedirs(os.path.join(root,'voices'),exist_ok=True)
with open(os.path.join(root,'voices','v2.bin'),'wb') as f:
    for c in L:
        for k in [f'{e}{j}' for e,A in L[c].items() for j in range(len(A))]+list(cards):
            p=os.path.join(O,f'{c}_{k}.ogg')
            if not os.path.exists(p): miss.append(c+'_'+k); continue
            b=open(p,'rb').read(); i=sf.info(p); ix[c+'_'+k]=[f.tell(),len(b),round(i.frames/i.samplerate*1000)]; f.write(b)
json.dump(ix,open(os.path.join(root,'voices','v2.json'),'w'),separators=(',',':')); print(len(ix),'段，缺',len(miss),miss[:5],os.path.getsize(os.path.join(root,'voices','v2.bin')))
