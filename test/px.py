"""物價：換圈後格子上的價格、上方漲幅、公告有沒有跟著變。px.py [l] [時間]"""
import sys
from vt import VA, sheet; from hud import MK
land='l' in sys.argv; W,H=(732,356) if land else (356,732); dn=float(sys.argv[2]) if len(sys.argv)>2 else .18
a=VA(W,H,scale=2); a.ev("S.voice=false;S.sound=false;0"); a.ev(MK,['tw',dn,'']); a.wait(3500); a.on(); a.step(1500)
F=[]
def st(n,l):
    a.ev("l=>{const g=MO.g;g.P.forEach(p=>p.laps=l);MO.draw();0}",l); a.step(400); F.append(a.pic(n) or f'/tmp/s_{n}.jpg'); print(l,a.ev("[MOD.pxT(MO.g),MO.Z.atl.pk,document.querySelector('#moS').innerText,MO.Z.r.getContext().getError(),MO.g.T.filter(x=>x.t==='prop').slice(0,4).map(x=>x.n+' '+x.price+' '+MOD.mk(x)+' 升 '+MOD.bcost(MO.g,x)+' 過路 '+MOD.rent(MO.g,{...x,own:0,lv:1}))]"))
st('px0',0); st('px1',5); st('px2',21)
print([e[:240] for e in a.err if 'GL Driver' not in e][:4]); a.close(); sheet(F,'/tmp/s_px.jpg',3 if not land else 1,480 if not land else 900)
