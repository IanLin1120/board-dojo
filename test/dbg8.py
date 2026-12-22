from h import App
a=App(600,900,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moZm=1;S.moSp='mid'")
a.ev("MO.mount((()=>{const g=MOD.make({map:'tw',lap:20,np:4,veh:'pumpkin'},MO.ids(),Math.random);g.o.dice=2;g.o.lv=2;g.turn=0;g.started=1;g.first=0;let k=0;g.T.forEach(x=>{if(x.t==='prop'&&k++%2){x.own=k%4;x.lv=1+k%5;}});g.P.forEach((p,i)=>{p.pos=[1,1,3,2][i];p.skip=0});g.P[2].cell='jail';g.P[2].skip=1;g.P[2].pos=g.T.findIndex(x=>x.t==='jx');return g})())"); a.wait(5000); a.ev("MO.tok++")
a.pg.screenshot(path='/tmp/f1.png')
print(a.ev("MO.g.P.map(p=>p.veh)"))
a.ev("MO.move(MO.g.P[0],4)"); a.wait(500); a.pg.screenshot(path='/tmp/f2.png'); a.wait(2500); a.pg.screenshot(path='/tmp/f3.png')
a.ev("MO.focus(2,true)"); a.wait(1500); a.pg.screenshot(path='/tmp/f4.png')
print([e for e in a.err if 'GL Driver' not in e][:3]); a.close()
