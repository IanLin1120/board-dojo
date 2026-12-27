"""真的走好幾圈：滑開之後畫面有沒有一直停在原地（包含機會命運、天神、搭車、天災）；按定位鍵回去後會不會又開始跟著人。hold31.py [地圖] [圈數] [寬x高]"""
from vt import *; import sys,time
mp=sys.argv[1] if len(sys.argv)>1 else 'jp'; lap=int(sys.argv[2]) if len(sys.argv)>2 else 5; W,H=map(int,(sys.argv[3] if len(sys.argv)>3 else '412x892').split('x')); bad=0
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,x if x!='' else '',flush=True); bad+=not c
a=VA(W,H,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.sound=false;S.nxSec='0';S.moSp='fast';0"+(";S.ori={mo:'l'};ORI.set(1);0" if W>H else ""))
a.ev("([m,l])=>{MO.start({map:m,lap:l,dice:2,np:4,lv:3,catch:1,bz:28,sh:'star'})}",[mp,lap]); a.wait(5000); a.on()
AF="()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}}"; NR="()=>{const Z=MO.Z;if(Z&&Z.r&&!Z.__s){Z.__s=Z.r.render;Z.r.render=()=>{}}}"
a.ev(NR); a.ev("()=>{const P=MO.L.P[9];MO.man=new THREE.Vector3(P[0],.9,P[1]);MO.mY=MO.Z.yaw;0}"); a.step(1200); p0=a.ev("[MO.Z.tgt.x,MO.Z.tgt.z,MO.hd]"); print('滑開後的位置',p0)
D=[]; T=set(); ex=[]; ev=0; t0=time.time()
while time.time()-t0<130:
    a.ev(NR); a.step(900,60); a.ev(AF); q=a.ev("MO.g?[MO.Z.tgt.x,MO.Z.tgt.z,MO.g.turn,MO.hdBusy(),MO.view,!!(window.MG&&MG.on)||!!document.querySelector('.mgO'),!!MO.g.over,!!MO.man,MO.Z.D.some(d=>d&&d.ride)]:null")
    if not q or q[6]: break
    T.add(q[2]); d=abs(q[0]-p0[0])+abs(q[1]-p0[1]); ev+=bool(q[3])
    if not q[3] and not q[5]: D.append(d); d>1 and ex.append([round(x,1) if isinstance(x,float) else x for x in q])
ok('四個人都走過',len(T)==4,T); print('取樣',len(D),'特別事件',ev); ok('平常時候畫面停在原地',sum(x>1 for x in D)<=len(D)*.05,[sum(x>1 for x in D),ex[:5]])
if a.ev("!!MO.g&&!MO.g.over"):
    a.ev("document.querySelector('.mo [data-m=me3]').click()"); r=[]
    for i in range(14): a.step(900,60); a.ev(AF); r.append(a.ev("[MO.hd,!!MO.man,+((MO.camAim(MO.fp)||{d:99}).d).toFixed(1),MO.hdBusy()]"))
    ok('按定位鍵之後又跟著人走',all(x[0] is None and not x[1] for x in r) and sorted(x[2] for x in r if not x[3])[len([x for x in r if not x[3]])//2]<2.5,r)
print([e[:200] for e in a.err if 'GL Driver' not in e and 'willRead' not in e][:4],'問題',bad); a.close()
