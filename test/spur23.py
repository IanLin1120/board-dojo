"""監獄、醫院在棋盤外面，平常沒有路；車子來才畫出整條虛擬道路，從哪裡載都直直對著大門開進去，出來載回入口；探監／探病費。spur23.py [地圖] [l]"""
import sys,math
from vt import VA,sheet; from hud import MK
A=[x for x in sys.argv[1:] if x!='l']; mp=A[0] if A else 'tw'; land='l' in sys.argv; W,H=(732,356) if land else (356,732); bad=0; F=[]
a=VA(W,H,scale=1.4); a.ev("S.voice=false;S.sound=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if land else "")); a.ev(MK,[mp,.18,'']); a.wait(3500); a.on(); a.step(1200)
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,x if not c else '',flush=True); bad+=not c
N=a.ev("MO.g.T.length"); Q="""k=>{const S=MO.L.spur[k],P=MO.L.P[S.i],D=MO.Z.D[0],p=D.G.position,x=p.x-P[0],z=p.z-P[1],f=new THREE.Vector3();MO.Z.cam.getWorldDirection(f);const w=a=>Math.abs((((a+Math.PI)%6.2832)+6.2832)%6.2832-Math.PI)*57.3,v=p.clone().setY(p.y+.3).project(MO.Z.cam);let ro=0,rg=9,re=9;MO.Z.s.traverse(o=>{if(o.name==='vroad'){ro=o.material.opacity;const A=o.geometry.attributes.position,c=S.c;for(let i=0;i<A.count;i+=2){const mx=(A.getX(i)+A.getX(i+1))/2,mz=(A.getZ(i)+A.getZ(i+1))/2;rg=Math.min(rg,Math.hypot(mx-c[0],mz-c[1]));re=Math.min(re,Math.hypot(mx-P[0],mz-P[1]))}}});return {ro,rg,re,al:x*S.u[0]+z*S.u[1],la:x*-S.u[1]+z*S.u[0],D:S.D,hd:w(D.G.rotation.y-Math.atan2(S.u[0],S.u[1])),rd:D.ride||0,sx:v.x,sy:v.y,x:p.x,z:p.z}}"""
def run(js,k,shots=None):
    a.ev("()=>{window.__dn=0;(async()=>{const g=MO.g,p=g.P[0];try{%s}catch(e){console.error('直路',e.stack||e)}window.__dn=1})()}"%js); t=0; L=[]
    while not a.ev("__dn") and t<30000:
        a.step(100,33); t+=100; L.append(a.ev(Q,k))
        if shots and t%600==0 and len(F)<48: F.append(a.pic(f'sp{len(F)}'))
    return L,t
for k in ('jail','hosp'):
    e=a.ev("k=>MO.L.spur[k].i",k); nm={'jail':'監獄','hosp':'醫院'}[k]
    for j,f in enumerate([0,N//4,N//2,3*N//4]):
        if f==e: f=(f+1)%N
        a.ev("f=>{const g=MO.g,p=g.P[0];g.turn=0;g.P.forEach((q,i)=>{delete q.cell;q.skip=0;delete q.at;q.out=false;if(i)q.pos=(f+3+i)%g.T.length});p.pos=f;const d=MO.Z.D[0],s=MO.spot(0,f);d.G.position.x=s[0];d.G.position.z=s[1];d.y0=MO.gy(f);MO.focus(0);MO.home()}",f); a.step(1500)
        L,t=run("p.pos=MO.L.spur.%s.i;p.skip=1;p.at='%s';p.cell='%s';await MO.jump(0,p.pos,'%s')"%(k,k,k,'🚓' if k=='jail' else '🚑'),k,j==0)
        on=[x for x in L if x['rd'] and 2.3<x['al']<x['D']-2.35]; w=[x for x in L if x['rd']]
        ok(f'{nm} 從第 {f} 格載：在直路上不偏',len(on)>=3 and max(abs(x['la']) for x in on)<.12,[round(x['la'],2) for x in on])
        # 坐在後座面向車頭
        ok(f'{nm}　 車頭正對大門',len(on)>=3 and max(min(x['hd'],180-x['hd']) for x in on)<4,[round(x['hd']) for x in on])
        ok(f'{nm}　 坐車時整條虛擬道路都在、直通大門',all(x['ro']>.5 and x['rg']<1.1 and x['re']<1.2 for x in w),[(round(x['ro'],2),round(x['rg'],1),round(x['re'],1)) for x in w][::6])
        ok(f'{nm}　 人都在畫面裡（{t/1000:.1f} 秒）',all(abs(x['sx'])<.95 and abs(x['sy'])<.95 for x in w),[(round(x['sx'],2),round(x['sy'],2)) for x in w if abs(x['sx'])>=.95 or abs(x['sy'])>=.95][:4])
        e1=a.ev("()=>{const d=MO.Z.D[0].G.position,c=MO.spot(0,MO.g.P[0].pos);return Math.hypot(d.x-c[0],d.z-c[1])}"); ok(f'{nm}　 停在裡面自己的位置',e1<.05,e1); a.step(1300); ok(f'{nm}　 車子走了，道路整條消失',a.ev(Q,k)['ro']==0 and a.ev("()=>{let n=0;MO.Z.s.traverse(o=>{if(o.name==='vroad')n++});return n}")==0)
    L,t=run("p.skip=0;delete p.cell;delete p.at;await MO.jump(0,p.pos,'%s')"%('🔓' if k=='jail' else '💚'),k,True)
    on=[x for x in L if x['rd'] and 2.3<x['al']<x['D']-2.35]; ok(f'{nm} 出來：沿直路開回入口（{t/1000:.1f} 秒）',len(on)>=3 and max(abs(x['la']) for x in on)<.12,[round(x['la'],2) for x in on])
    e2=a.ev("()=>{const d=MO.Z.D[0].G.position,c=MO.L.P[MO.g.P[0].pos];return Math.hypot(d.x-c[0],d.z-c[1])}"); ok(f'{nm} 出來：站在入口那一格',e2<.9,e2); a.step(1500); F.append(a.pic(f'sp{k}z')); ok('出來時也有整條虛擬道路',all(x['ro']>.5 and x['rg']<1.1 and x['re']<1.2 for x in L if x['rd'] and x['al']<x['D']-2.4),[round(x['ro'],2) for x in L][::5]); ok('車子和道路都收走了',a.ev(Q,k)['ro']==0 and a.ev("()=>{let n=0;MO.Z.s.traverse(o=>{if(o.userData&&o.userData.seat)n++});return n}")==0)
# 探監、探病：裡面兩個人，各拿 2,000
for k,t in (('jail','jx'),('hosp','hx')):
    r=a.ev("""([k,t])=>{const g=MO.g,i=MO.L.spur[k].i;window.__dn=0;g.P.forEach(q=>{delete q.cell;q.skip=0;delete q.at;q.cash=50000});for(const j of [1,2]){const q=g.P[j];q.cell=k;q.at=k;q.skip=1;q.pos=i}g.P[0].pos=i;g.P[3].pos=2;g.turn=0;MO.focus(0);(async()=>{try{await MO.land(g.P[0])}catch(e){console.error('探',e.stack||e)}window.__dn=1})();return g.T[i].t}""",[k,t])
    ok('入口格的種類',r==t,r); a.step(1500); F.append(a.pic(f'vi{k}')); n=0
    while not a.ev("__dn") and n<200: a.step(100); n+=1
    c=a.ev("MO.g.P.map(p=>p.cash)"); ok({'jail':'探監','hosp':'探病'}[k]+'：裡面每個人各拿 $2,000',c==[46000,52000,52000,50000],c)
    a.ev("()=>{window.__dn=0;MO.g.P.forEach(q=>{delete q.cell;q.skip=0;q.cash=50000});(async()=>{await MO.land(MO.g.P[0]);window.__dn=1})()}"); n=0
    while not a.ev("__dn") and n<200: a.step(100); n+=1
    c=a.ev("MO.g.P.map(p=>p.cash)"); ok('　沒人在裡面就不用付',c==[50000]*4,c)
print('問題',bad,[e[:300] for e in a.err if 'GL Driver' not in e and 'willRead' not in e][:5]); a.close(); sheet(F,'/tmp/s_spur.jpg',10 if not land else 5,190 if not land else 380)
