"""飛機、救護車、警車、飛碟的跟車視角：移動方向在畫面上是不是朝上、人有沒有在畫面裡。chase.py [地圖] [air,hosp,jail,ufo,out] [l]"""
import sys,math
from vt import VA,sheet; from hud import MK
A=[x for x in sys.argv[1:] if x!='l']; mp=A[0] if A else 'tw'; KS=(A[1] if len(A)>1 else 'air,hosp,jail,ufo,out').split(','); land='l' in sys.argv; W,H=(732,356) if land else (356,732)
a=VA(W,H,scale=1.4); a.ev("S.voice=false;S.sound=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if land else "")); a.ev(MK,[mp,.18,'']); a.wait(3500); a.on(); a.step(1200); F=[]; bad=0
JS={'air':"const to=(p.pos+15)%g.T.length;await MO.rideFx(p,p.pos,to,'air');p.pos=to;",'hosp':"p.skip=1;p.at='hosp';p.cell='hosp';p.pos=MO.L.hosp!=null?p.pos:p.pos;await MO.jump(0,p.pos,'🚑')",'jail':"p.skip=1;p.at='jail';p.cell='jail';await MO.jump(0,p.pos,'🚓')",'ufo':"await MO.dvUfo(p);p.skip=1;p.at='ufo';await MO.labIn(p)",'out':"p.cell='lab';MO.focus(0);await MO.labOut(p)"}
for k in KS:
    a.ev("k=>{const g=MO.g,p=g.P[0];g.P.forEach((q,i)=>{if(k!=='out'||i)delete q.cell;q.skip=0;q.out=false});p.pos=4;g.P[1].pos=6;g.P[2].pos=9;g.P[3].pos=12;const d=MO.Z.D[0],s=MO.spot(0,k==='out'?p.pos:4);if(k!=='out'){d.G.position.x=s[0];d.G.position.z=s[1];d.y0=MO.gy(4)}MO.focus(0);MO.home();window.__dn=0;0}",k); a.step(1800)
    a.ev("()=>{(async()=>{const g=MO.g,p=g.P[0];try{%s}catch(e){console.error('跟車',e.stack||e)}MO.focus(0);window.__dn=1})();0}"%JS[k]); t=0; L=[]; px=None; n=0; last=-999
    while not a.ev("__dn") and t<26000:
        a.step(100,33); t+=100
        s=a.ev("()=>{const Z=MO.Z,D=Z.D[0],d=D.G,c=Z.cam,v=d.position.clone().setY(d.position.y+.3).project(c),f=new THREE.Vector3();c.getWorldDirection(f);return [d.position.x,d.position.z,v.x,v.y,Math.atan2(f.x,f.z),D.ride||0,Z.cs&&1||0]}")
        if px:
            dx,dz=s[0]-px[0],s[1]-px[1]; sp=math.hypot(dx,dz)*10
            if sp>1.2 and s[5]: w=math.degrees((s[4]-math.atan2(dx,dz)+math.pi)%(2*math.pi)-math.pi); L.append((t,round(sp,1),round(s[2],2),round(s[3],2),round(w)))
        px=s
        if t-last>=800 and n<10: F.append(a.pic(f'ch{k}{n}')); n+=1; last=t
    M=[x for x in L if x[1]>2]; tail=M[len(M)//4:]
    print(k,'總共',t,'ms','移動中',len(M),'格；角度差最大（後段）',max([abs(x[4]) for x in tail] or [0]),'人偏離中心',max([abs(x[2]) for x in tail] or [0]),max([abs(x[3]) for x in tail] or [0])); print('  ',L[::4]); a.step(900); F.append(a.pic(f'ch{k}z'))
    if max([abs(x[4]) for x in tail] or [99])>12: bad+=1
print('問題',bad,[e[:300] for e in a.err if 'GL Driver' not in e][:5]); a.close(); sheet(F,'/tmp/s_chase.jpg',10 if not land else 5,200 if not land else 400)
