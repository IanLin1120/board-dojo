"""定位鍵：背後 ↔ 正面；移動時一律從背後看，走完轉回原本的角度才換人。view64.py [地圖] [l]"""
import sys,math
from vt import VA,sheet; from hud import MK
A=[x for x in sys.argv[1:] if x!='l']; mp=A[0] if A else 'tw'; land='l' in sys.argv; W,H=(732,356) if land else (356,732); bad=0; F=[]
a=VA(W,H,scale=1.4); a.ev("S.voice=false;S.sound=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if land else "")); a.ev(MK,[mp,.18,'']); a.wait(3500); a.on(); a.step(1200)
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,x if not c else '',flush=True); bad+=not c
# 鏡頭方向和角色面向（或移動方向）差幾度：0＝背後、180＝正面
S="""i=>{const Z=MO.Z,d=Z.D[i].G,f=new THREE.Vector3();Z.cam.getWorldDirection(f);const v=d.position.clone().setY(d.position.y+.35).project(Z.cam),w=x=>((x+Math.PI)%6.2832+6.2832)%6.2832-Math.PI,c=Math.atan2(f.x,f.z);return {r:Math.abs(w(c-MO.yawOf(i))*57.3),f:Math.abs(w(c-d.rotation.y)*57.3),c,x:d.position.x,z:d.position.z,sx:v.x,sy:v.y,on:document.querySelector('[data-m=me3]').classList.contains('on'),fr:document.querySelector('[data-m=me3]').dataset.fr}}"""
def st(i=0): return a.ev(S,i)
def tap(): a.ev("()=>{document.querySelector('[data-m=me3]').click()}"); a.step(1500)
def pic(n): F.append(a.pic('v64'+n))
a.ev("()=>{const g=MO.g;g.turn=0;g.P[0].pos=4;g.P[1].pos=9;g.P[2].pos=14;g.P[3].pos=18;const d=MO.Z.D;g.P.forEach((p,i)=>{delete p.cell;p.skip=0;const s=MO.spot(i,p.pos);d[i].G.position.x=s[0];d[i].G.position.z=s[1];d[i].y0=MO.gy(p.pos);d[i].G.rotation.y=MO.yawOf(i)});MO.focus(0);MO.home();MO.vReset()}"); a.step(2000)
s=st(); ok('一開始從背後看',s['r']<12,s); pic('a')
tap(); s=st(); ok('按一下：從正面看',s['r']>168 and s['fr']=='1' and s['on'],s); ok('角色在畫面裡',abs(s['sx'])<.6 and abs(s['sy'])<.8,s); pic('b')
tap(); s=st(); ok('再按一下：回到背後',s['r']<12 and s['fr']=='0' and not s['on'],s)
a.ev("()=>MO.turnBy(1.2)"); a.step(900); ok('手指轉過以後',st()['r']>40); tap(); s=st(); ok('視角被移開時按：先回到背後',s['r']<12 and s['fr']=='0',s)
def walk(js,name,shot=None):
    a.ev("()=>{window.__dn=0;(async()=>{try{%s}catch(e){console.error('走',e.stack||e)}window.__dn=1})()}"%js); t=0; p=None; L=[]
    while not a.ev("__dn") and t<30000:
        a.step(100,33); t+=100; s=st()
        if p:
            dx,dz=s['x']-p['x'],s['z']-p['z']; v=math.hypot(dx,dz)
            if v>.12: L.append(round(abs(math.degrees((s['c']-math.atan2(dx,dz)+math.pi)%(2*math.pi)-math.pi))))
            if shot and len(L)==shot: pic('m'+name)
        p=s
    if name!='搭高鐵': ok(name+'：移動時都從背後看',L and max(L)<62 and sum(L)/len(L)<32,L); return t
for k in (0,1):
    n='正面' if k else '背後'
    if k: tap(); ok('切到正面',st()['r']>168)
    walk("await MO.move(MO.g.P[0],7)",f'{n}時往前走',12 if k else None); a.step(500); s=st(); ok(f'走完是{n}',s['r']>160 if k else s['r']<20,s); 
    if k: pic('c')
    walk("await MO.move(MO.g.P[0],-3)",f'{n}時往後退'); a.step(500); s=st(); ok(f'退完是{n}',s['r']>160 if k else s['r']<20,s)
a.ev("()=>{MO.g.turn=1;MO.focus(1);MO.home()}"); a.step(1800); s=st(1); ok('換下一位：一樣從正面看',s['r']>168 and abs(s['sx'])<.6,s); pic('d')
walk("await MO.jump(1,(MO.g.P[1].pos=16,16),'🌀',9)",'飛過去') if False else a.ev("()=>{window.__dn=0;(async()=>{const p=MO.g.P[1];p.pos=16;await MO.jump(1,16,'🌀',9);window.__dn=1})()}")
a.step(5000); ok('飛過去之後回到正面',a.ev("__dn")==1 and st(1)['r']>160,st(1))
walk("const p=MO.g.P[1],f=p.pos,t=(f+6)%MO.g.T.length;p.pos=t;await MO.rideFx(p,f,t,'hsr')",'搭高鐵'); a.step(600); ok('下車後回到正面',st(1)['r']>160,st(1))
a.ev("()=>{MO.man=MO.Z.tgt.clone();MO.man.x+=3;MO.mY=MO.Z.yaw;MO.btns();window.__dn=0;(async()=>{await MO.move(MO.g.P[1],4);window.__dn=1})()}"); a.step(1200); s=st(1); ok('地圖被拖走時一走路就跟回來',not a.ev("!!MO.man") and abs(s['sx'])<.7,s); a.step(5000); ok('走完回到正面',st(1)['r']>160,st(1))
tap(); ok('最後按一下回到背後',a.ev("MO.fr")==0)
print('問題',bad,[e[:300] for e in a.err if 'GL Driver' not in e][:5]); a.close(); sheet(F,'/tmp/s_v64.jpg',6 if not land else 3,300 if not land else 600)
