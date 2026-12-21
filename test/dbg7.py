from h import App
a=App(600,600,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moZm=.8;S.moSp='mid'")
a.ev("MO.mount((()=>{const g=MOD.make({map:'tw',lap:20,np:2},MO.ids(),Math.random);g.o.dice=2;g.turn=0;g.started=1;g.first=0;g.P.forEach(p=>{p.pos=13;p.skip=0});return g})())"); a.wait(5000); a.ev("MO.tok++")
print(a.ev("MO.sp()"))
a.ev("window.__r=MO.ride(0,13,14,'train')")
for i in range(5):
    a.wait(200); print(a.ev("(()=>{const V=MO.Z.s.getObjectByName('veh');return V?[V.position.toArray().map(v=>+v.toFixed(2)),MO.Z.D[0].G.position.toArray().map(v=>+v.toFixed(2))]:'none'})()"))
    if i==1: a.pg.screenshot(path='/tmp/v3.png')
a.close()
