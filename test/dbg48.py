import sys
from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false")
mp=sys.argv[1]; L=sys.argv[2].split(',')
a.ev("MO.start({map:'"+mp+"',lap:15,dice:2,np:2,lv:2,catch:1})"); a.wait(3000)
a.ev("MO.turn=async()=>{await new Promise(r=>setTimeout(r,90000))}"); a.wait(2500); a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close())")
for n in L:
    a.ev("const g=MO.g;const x=g.T.find(y=>y.t==='prop'&&y.own<0)||g.T.find(y=>y.t==='prop');x.n='%s';x.own=1;x.lv=5;MO.build(x);window.X=x.i"%n); a.wait(1500)
    a.ev("MO.ry=(MO.ry||0)+Math.PI;MO.zm=.35;MO.pk3={t:performance.now()+60000,v:MO.tpos(window.X)}"); a.wait(2500); a.shot('bd_'+n)
    a.ev("const x=MO.g.T[window.X];x.lv=0;x.own=-1;MO.build(x,'down')"); a.wait(800)
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
