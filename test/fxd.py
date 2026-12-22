"""天災動畫分格檢查：fxd.py <quake|wind|meteor|ufo|crash|wave|lava|comet> [地圖] [時間] [分格毫秒,逗號] → /tmp/s_c.png"""
from vt import *; from hud import MK; import sys,time
kd=sys.argv[1]; mp=sys.argv[2] if len(sys.argv)>2 else 'jp'; dn=float(sys.argv[3]) if len(sys.argv)>3 else .18; T=[int(v) for v in sys.argv[4].split(',')]; W=(732,356) if len(sys.argv)>5 else (356,732)
a=VA(*W,scale=1.5); a.ev("S.voice=false;S.sound=false;0"); a.ev(MK,[mp,dn,'']); a.wait(3000); a.on(); a.step(1200,60); t=time.time()
js="MO.view='f';window.__d=0;(async()=>{await MO.disaster('%s',MO.g.P[1]);window.__d=1})()"%kd if kd in ('quake','wind','meteor','ufo','crash') else "window.__d=0;(async()=>{await MO.doomFx('%s');window.__d=1})()"%kd
F=a.go(js,T,'d',40); print('秒',round(time.time()-t),'完成',a.ev("__d"),'粒子批',a.ev("(MO.Z.em3||[]).length"),a.ev("JSON.stringify(MO.g.sc||[])")); sheet(F,'/tmp/s_c.png',4 if W[0]<W[1] else 3,440 if W[0]<W[1] else 600); print([e[:300] for e in a.err if 'GL Driver' not in e][:5]); a.close()
