"""說明書：每一頁有沒有塞不下、翻頁動畫的中間畫面。用法 book.py flip｜all [寬x高,…]｜pages 0,1,2"""
import sys; from h import App
from PIL import Image
m=sys.argv[1] if len(sys.argv)>1 else 'all'; SZ=[tuple(map(int,x.split('x'))) for x in (sys.argv[2] if len(sys.argv)>2 and 'x' in sys.argv[2] else '356x732').split(',')]
if m=='flip':
    W,H=SZ[0]; a=App(W,H,scale=1.5); a.ev("S.sound=false;BK.open();0"); a.wait(900); F=[]
    st=int(sys.argv[3]) if len(sys.argv)>3 else 3; a.ev("n=>{BK.i=n;BK.rest()}",st); a.wait(300)
    a.ev("()=>{window.T=BK.grab(1)}")
    for k in (0,.12,.3,.5,.7,.88): a.ev("k=>{const W=BK.w;BK.pose(T,W-2*W*k,T.cy-Math.sin(Math.PI*k)*BK.h*.17)}",k); a.wait(120); a.shot(f'bf{int(k*100)}'); F.append(f'/tmp/s_bf{int(k*100)}.png')
    print([e[:300] for e in a.err if 'GL Driver' not in e][:4]); w=330; h=int(w*H/W); c=Image.new('RGB',(w*6,h))
    for i,f in enumerate(F): c.paste(Image.open(f).convert('RGB').resize((w,h)),(i*w,0))
    c.save('/tmp/s_c.jpg',quality=88); a.close(); sys.exit()
P=None
for W,H in SZ:
    a=App(W,H,scale=1.5 if m=='pages' else 1,p=P); P=a.p; a.ev("S.sound=false;BK.open();0"); a.wait(900); n=a.ev("BK.P.length")
    if m=='pages':
        L=[int(x) for x in sys.argv[3].split(',')]; F=[]
        for i in L: a.ev("n=>{BK.quiet();BK.i=n;BK.rest();BK.live()}",i); a.wait(900); a.shot(f'bp{i}'); F.append(f'/tmp/s_bp{i}.png')
        cl=min(len(L),7 if W<H else 3); w=290 if W<H else 640; h=int(w*H/W); c=Image.new('RGB',(w*cl,h*((len(L)+cl-1)//cl)))
        for i,f in enumerate(F): c.paste(Image.open(f).convert('RGB').resize((w,h)),(i%cl*w,i//cl*h))
        c.save('/tmp/s_c.jpg',quality=88)
    else:
        R=a.ev("""async()=>{const O=[],st=BK.sp?2:1;for(let i=0;i<BK.P.length;i+=st){BK.quiet();BK.i=i;BK.rest();BK.live();await new Promise(r=>setTimeout(r,60));for(const k of BK.sp?[i-1,i]:[i]){const l=BK.L.get(k);if(!l)continue;const n=l.n,p=l.p,fs=+n.style.getPropertyValue('--fs'),b=[];if(n.scrollHeight>n.clientHeight+1)b.push('直向超出'+(n.scrollHeight-n.clientHeight));if(n.scrollWidth>n.clientWidth+1)b.push('橫向超出');if(p.k==='pic'&&!GSH[p.s])b.push('缺圖 '+p.s);const lv=l.n.querySelector('.bkLv');if(lv){const x=lv.firstElementChild;if(x&&x.scrollHeight>lv.clientHeight+2)b.push('示範超出 '+x.scrollHeight+'>'+lv.clientHeight)}const im=l.n.querySelector('.bkm');if(im&&im.clientWidth<l.n.clientWidth*.55&&+im.dataset.r>.9)b.push('圖太小 '+im.clientWidth);n.querySelectorAll('button').forEach(q=>{if(q.scrollWidth>q.clientWidth+1)b.push('按鈕字太長 '+q.textContent)});if(fs<.82&&p.k!=='open')b.push('字太小 '+fs);if(b.length)O.push([k,p.t||p.k,b.join('、')])}}return O}""")
        print(W,H,'共',n,'頁；有問題',len(R)); [print('  ',x) for x in R[:60]]
    print([e[:300] for e in a.err if 'GL Driver' not in e][:4]); a.b.close()
P.stop()
