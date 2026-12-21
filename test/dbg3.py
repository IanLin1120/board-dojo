from h import App
a=App(900,600,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moZm=.8;S.moSp='mid'")
a.ev("MO.mount((()=>{const g=MOD.make({map:'tw',lap:20,np:2},MO.ids(),Math.random);g.o.dice=2;g.o.catch=true;g.o.lv=2;g.turn=0;g.started=1;g.first=0;g.P.forEach(p=>{p.pos=13;p.skip=0});return g})())"); a.wait(5000)
a.ev("MO.tok++"); a.wait(300)
for m,f,t in (('train',13,14),('boat',18,19),('mrt',1,2),('plane',13,14)):
    a.ev(f"setTimeout(()=>{{MO.Z.D[0].G.position.set(...(()=>{{const[x,z]=MO.spot(0,{f});return[x,MO.gy({f}),z]}})());MO.ride(0,{f},{t},'{m}')}})"); a.wait(450); a.pg.screenshot(path=f'/tmp/v_{m}.png'); a.wait(2500)
a.close()
