"""只靠震動玩小遊戲：收到提示後 170～330 毫秒才反應（跟真人差不多），看能拿幾分。cue.py [代號,代號] [場數]"""
import sys
from h import App; from hud import MK
ks=sys.argv[1].split(',') if len(sys.argv)>1 else 'tw,tpe,kr,eu,us,af'.split(','); N=int(sys.argv[2]) if len(sys.argv)>2 else 3
a=App(356,732,scale=1); a.ev("S.voice=false;S.sound=false;0"); a.ev(MK,['tw',.18,'']); a.wait(3500)
a.ev("""()=>{const PE=(t,x,y)=>{const cv=document.querySelector('.mgC canvas');if(!cv)return;const r=cv.getBoundingClientRect();cv.dispatchEvent(new PointerEvent(t,{pointerId:1,bubbles:true,cancelable:true,clientX:r.left+r.width*x,clientY:r.top+r.height*y}))};
window.__cue=[];const late=f=>setTimeout(f,170+Math.random()*160),dn=()=>PE('pointerdown',.5,.6),up=()=>PE('pointerup',.5,.6);let lw=0;
thud=ms=>{const k=window.__k,t=performance.now();__cue.push([Math.round(t-window.__t0),ms]);
 if(ms===38){if(k==='tpe'){late(()=>{up();setTimeout(dn,1300)})}else if(k!=='kr')late(()=>{dn();setTimeout(up,60)})}
 if(ms===26&&k==='kr'&&t-lw>500){lw=t;late(up)} if(ms===16&&k==='kr')late(dn)};
window.__play=(k,sd)=>{window.__k=k;MO.g.o.map=k;window.__s=null;__cue.length=0;window.__t0=performance.now();MG.run(k,sd).then(s=>window.__s=s);if(k==='kr'||k==='tpe')setTimeout(dn,3700)}}""")
for k in ks:
    R=[]
    for i in range(N):
        a.ev("a=>__play(a[0],a[1])",[k,1000+i*77]); 
        for _ in range(180):
            a.wait(500)
            if a.ev("__s")!=None: break
        R.append(a.ev("__s")); C=a.ev("__cue.filter(c=>c[1]===38||c[1]===26||c[1]===16).length")
    print(k,R,'平均',round(sum(R)/len(R)),'提示次數',C)
print([e[:260] for e in a.err if 'GL Driver' not in e][:4]); a.close()
