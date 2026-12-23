"""車禍的司機：放大看造型，再看整段動畫。drv.py [時間] [l=橫式]"""
import sys
from vt import VA, sheet; from hud import MK
dn=float(sys.argv[1]) if len(sys.argv)>1 else .18; land=len(sys.argv)>2; W,H=(732,356) if land else (356,732); F=[]
a=VA(W,H,scale=2); a.ev("S.voice=true;S.sound=false;window.__say=[];0"); a.ev(MK,['tw',dn,'']); a.wait(4500); a.ev("S.voice=true;Vo.push=(id,k,t)=>{__say.push([id,k,t])};0"); a.on()
a.ev("()=>{MO.drvD=null;window.__done=0;MO.focus(0);MO.dvCrash(MO.g.P[0]).then(()=>window.__done=1)}"); a.wait(1500)
t=0
for k,ms in enumerate([500,500,400,400,700,700,900,900,600]):
    a.step(ms); t+=ms; a.pic(f'drv_c{k}'); a.pg.screenshot(path=f'/tmp/s_drv_c{k}.png'); F.append(f'/tmp/s_drv_c{k}.png')
print('說了',a.ev('__say'),'完成',a.ev('__done'),[e[:220] for e in a.err if 'GL Driver' not in e][:3]); sheet(F,'/tmp/s_drvc.jpg',9 if not land else 3,300 if not land else 620); a.close()
