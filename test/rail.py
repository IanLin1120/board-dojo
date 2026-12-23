"""火車、高鐵跟車視角：車頭在畫面哪裡、鏡頭方向和車頭差幾度、時速。rail.py [地圖] [格數] [形狀] [l] [時間]"""
import sys,math
from vt import VA,sheet; from hud import MK
A=[x for x in sys.argv[1:] if x!='l']; mp=A[0] if A else 'tw'; bz=int(A[1]) if len(A)>1 else 28; sh=A[2] if len(A)>2 else ''; dn=float(A[3]) if len(A)>3 else .18; land='l' in sys.argv; W,H=(732,356) if land else (356,732)
a=VA(W,H,scale=1.5); a.ev("S.voice=false;S.sound=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if land else ""))
a.ev("([m,b,s])=>{const mk=MOD.make;MOD.make=(o,...r)=>mk({...o,bz:b,sh:s},...r);window.__mk0=mk;0}",[mp,bz,sh]); a.ev(MK,[mp,dn,'']); a.wait(3500); a.on(); a.step(1200); F=[]
for k,far in (('hsr',20),('rail',10)):
    a.ev("([k,far])=>{const g=MO.g,p=g.P[0];g.P.forEach(q=>{delete q.cell;q.skip=0;q.out=false});p.pos=2;g.P[1].pos=6;g.P[2].pos=9;g.P[3].pos=9;MO.focus(0);MO.home();window.__dn=0;0}",[k,far]); a.step(1500)
    a.ev("([k,far])=>{(async()=>{const g=MO.g,p=g.P[0],to=(p.pos+far)%g.T.length;await MO.rideFx(p,p.pos,to,k);p.pos=to;MO.focus(0);window.__dn=1})();0}",[k,far]); t=0; L=[]; px=None; n=0
    while not a.ev("__dn") and t<20000:
        a.step(100,33); t+=100
        s=a.ev("()=>{const Z=MO.Z,d=Z.D[0].G,c=Z.cam,v=d.position.clone().setY(d.position.y+.5).project(c),f=new THREE.Vector3();c.getWorldDirection(f);return [d.position.x,d.position.z,v.x,v.y,Math.atan2(f.x,f.z),d.rotation.y,Z.D[1].dy||0,Z.D[2].dy||0]}")
        w=math.degrees((s[4]-s[5]+math.pi)%(2*math.pi)-math.pi); sp=math.hypot(s[0]-px[0],s[1]-px[1])*10 if px else 0; px=s; L.append((t,round(sp,1),round(s[2],2),round(s[3],2),round(w),round(s[6],1),round(s[7],1)))
        if t%700==0 and n<9: F.append(a.pic(f'rl{k}{n}')); n+=1
    print(k,'總共',t,'ms 最高速',max(x[1] for x in L),'車頭偏離畫面中心最大',max(abs(x[2]) for x in L[8:]),max(abs(x[3]) for x in L[8:]),'角度差最大',max(abs(x[4]) for x in L[8:]),'角度差平均',round(sum(abs(x[4]) for x in L[8:])/len(L[8:])))
    print(L[::5]); a.step(900); F.append(a.pic(f'rl{k}z'))
print([e[:240] for e in a.err if 'GL Driver' not in e][:4]); a.close(); sheet(F,'/tmp/s_rail.jpg',7 if not land else 4,280 if not land else 480)
