"""災後地貌靜態檢查：scar.py <crater|rift|volc|flood|crop|mud> [地圖] [時間] → /tmp/s_c.png"""
from vt import *; from hud import MK; import sys
kd=sys.argv[1]; mp=sys.argv[2] if len(sys.argv)>2 else 'jp'; dn=float(sys.argv[3]) if len(sys.argv)>3 else .18; a=VA(); a.ev("S.voice=false;0"); a.ev(MK,[mp,dn,'']); a.wait(3000); a.on()
P={'crater':'r:1.5','rift':'L:6','volc':'r:2.1,h:1.7,n:5,L:4.6','flood':'r:2.2','crop':'r:1.2','mud':'lv:.62'}[kd]
print(a.ev("(()=>{const p=MO.mapPt(MO.g.T.findIndex(x=>x.t==='prop'&&x.lv>2),1.5),e={k:'%s',x:p[0],z:p[1],s:77,%s};const t=performance.now();const o=MO.scar(e);window.__e=e;return [p,!!o]})()"%(kd,P)))
R=float(sys.argv[4]) if len(sys.argv)>4 else 2.4
a.ev("MO.shot(MO.gL().W(__e.x,__e.z),%f,60000);0"%R); a.step(2600,60); F=[a.pic('f0')]; a.ev("MO.shot(MO.gL().W(__e.x,__e.z),%f,60000,{el:.5});0"%(R*2.4)); a.step(2600,60); F.append(a.pic('f1'))
sheet(F,'/tmp/s_c.png',2,560); print([e for e in a.err if 'GL Driver' not in e][:5]); a.close()
