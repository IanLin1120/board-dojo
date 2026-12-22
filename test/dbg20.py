from h import App
a=App(412,892,scale=2); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moZm=.8")
a.ev("MO.mount((()=>{const g=MOD.make({map:'tw',lap:20,np:4,veh:'car',dice:2},MO.ids(),Math.random);g.turn=0;g.started=1;g.first=0;g.T.forEach(x=>{if(x.t==='prop'){x.own=x.i%4;x.lv=x.i%6}});g.P.forEach(p=>p.pos=33);return g})())"); a.wait(6000); a.ev("MO.tok++"); a.shot('lm1')
a.ev("MO.g.P.forEach(p=>p.pos=12);MO.relay();MO.focus(0,true)"); a.wait(2500); a.shot('lm2')
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
