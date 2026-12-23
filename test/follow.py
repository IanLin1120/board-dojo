"""有人被送進監獄／醫院／外星基地後，下一位的鏡頭多久跟上。follow.py [地圖] [格數]"""
import sys
from vt import VA; from hud import MK
mp=sys.argv[1] if len(sys.argv)>1 else 'tw'
a=VA(356,732,scale=1); a.ev("S.voice=false;S.sound=false;0"+(";S.moSp='fast'" if 'fast' in sys.argv else '')); a.ev(MK,[mp,.18,'']); a.wait(3500); a.on(); a.step(1200)
print('速度',a.ev('[MO.sp(),Object.keys(MO.DZ)]')); a.ev("()=>{window.__st=n=>{const Z=MO.Z,d=Z.D[n].G.position,c=Z.cam,v=d.clone().setY(d.y+.6).project(c);return {tgt:+Math.hypot(Z.tgt.x-d.x,Z.tgt.z-d.z).toFixed(2),ndc:[+v.x.toFixed(2),+v.y.toFixed(2)],cs:MO.cs?Math.round(MO.cs.t-performance.now()):0,pk:MO.pk3?Math.round(MO.pk3.t-performance.now()):0,man:!!MO.man,gc:!!MO.gc,view:MO.view,ride:Z.D.map(d=>d.ride|0).join(''),fp:MO.fp,im:!!(IM.on&&IM.cam)}};0}")
def sc(nm,js,who,nx):
    a.ev("(w)=>{const g=MO.g;g.P.forEach(p=>{p.skip=0;p.items=[];p.out=false;delete p.cell});g.turn=w;MO.focus(w);MO.home();window.__dn=0;0}",who); a.step(1500)
    a.ev("()=>{(async()=>{const p=MO.g.P[%d];try{%s}catch(e){console.error(e)}window.__dn=1})();0}"%(who,js)); t=0
    while not a.ev("__dn") and t<40000: a.step(300,50); t+=300
    a.ev("n=>{MO.focus(n);MO.home();window.__cu=0;const t=performance.now();MO.catchUp(n).then(()=>{__cu=Math.round(performance.now()-t)||1});0}",nx); print(f'== {nm} 用了 {t} ms'); L=[]
    for i in range(24): s=a.ev("n=>__st(n)",nx); L.append((i*100,s['tgt'],s['ndc'],s['cs'],s['pk'],s['gc'],s['ride'],s['man'])); a.step(100)
    print('   擲骰前等',a.ev('__cu'),'ms；到位',next((x[0] for x in L if x[1]<.6),None),'ms',L[:4])
sc('監獄',"await MO.lock(p,'jail')",0,1); sc('醫院',"await MO.lock(p,'hosp')",1,2); sc('外星人',"await MO.disaster('ufo',p)",2,3); sc('車禍',"await MO.disaster('crash',p)",3,0); sc('隕石',"await MO.disaster('meteor',p)",0,2)
print([e[:240] for e in a.err if 'GL Driver' not in e][:4]); a.close()
