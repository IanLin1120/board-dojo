import sys
from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false")
for n in (4,6):
    a.ev("MO.el&&MO.close&&MO.close();MO.start({map:'af',lap:15,dice:2,np:%d,lv:2,catch:1})"%n); a.wait(5000)
    a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close());const g=MO.g,K=MOD.IT.map(x=>x.id);g.P[0].cash=1234567;g.P[1].cash=245000;g.P[2].cash=8800;g.P[0].items=K.slice(0,4);g.P[0].fx.freeze=2;g.P[0].fx.fortune=2;g.P[0].loan=1;g.P[0].fx.poor=1;g.P[1].items=K.slice(2,4);g.P[3].items=K.slice(5,6);g.P[2].fx.turtle=2;MO.draw();0"); a.wait(600)
    a.shot(f'pc{n}')
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
