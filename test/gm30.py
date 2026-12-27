"""歡樂牌桌每個遊戲的實際畫面（自動代打幾手之後）。gm30.py 前綴 [寬x高] [遊戲,…] [秒數]；會量牌面白色的數值"""
import sys, time
from h import App; from PIL import Image
import numpy as np
pre=sys.argv[1]; W,H=map(int,(sys.argv[2] if len(sys.argv)>2 else '412x892').split('x')); ks=(sys.argv[3] if len(sys.argv)>3 and sys.argv[3]!='all' else 'dk,te,gm,mj,xm,b2,s7,bj,n9,ht,cc,om,lb').split(','); sec=float(sys.argv[4]) if len(sys.argv)>4 else 14
a=App(W,H,scale=2); a.ev("S.voice=false;S.sound=false;S.nxSec='0';S.gq={};S.cast=['man','wu','ala','gin'];S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));S.ori={};if(innerWidth>innerHeight)S.oriAll=1;0"); F=[]
for k in ks:
    a.ev("""async k=>{sheets.slice().forEach(x=>x.close());PT.el&&PT.close();PT.open(k,{lv:2});await sleep(900);for(let i=0;i<4;i++){const b=[...document.querySelectorAll('.sheet button')].find(x=>/^(開始|知道了|開始玩)/.test(x.textContent.trim()));b&&b.click();await sleep(150)}for(let i=0;i<50&&!PT.v;i++)await sleep(100);PT.afk=1;return 0}""",k)
    t=time.time()
    while time.time()-t<sec: a.wait(400)
    a.ev("PT.afk=0;0")
    for _ in range(30):
        a.wait(300)
        if a.ev("!!PT.done||PT.v&&(PT.v.turn===0||PT.v.act)"): break
    a.wait(1200); f=f'/tmp/v28/{pre}_{k}_{W}.png'; a.pg.screenshot(path=f); F.append(f)
    i=np.asarray(Image.open(f).convert('RGB')).astype(int); mn=i.min(2); mx=i.max(2); q=(mn>205)&(mx-mn<34); c=i[q]; print(k,'亮白像素',f'{q.mean():.1%}','平均色',c.mean(0).round().tolist() if len(c) else '-', '純白>=253',f'{(mn>=253).mean():.2%}','品質',a.ev("T3.R&&T3.R.pc?[T3.R.pc.q,T3.R.r.getPixelRatio()]:0"),flush=True)
print([e[:200] for e in a.err if 'GL Driver' not in e and 'willRead' not in e][:4]); a.close()
n=5 if W<H else 3; w=356 if W<H else 640; h=int(w*H/W); c=Image.new('RGB',(w*n,h*((len(F)+n-1)//n)))
for j,f in enumerate(F): c.paste(Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS),(j%n*w,j//n*h))
c.save(f'/tmp/v28/{pre}_{W}.jpg',quality=88)
