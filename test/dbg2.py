from h import App
a=App(900,600,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moZm=.7")
a.ev("MO.mount((()=>{const g=MOD.make({map:'tw',lap:20,np:4},MO.ids(),Math.random);g.o.dice=2;g.o.catch=true;g.o.lv=2;g.turn=0;g.started=1;g.first=0;g.P.forEach(p=>{p.pos=13;p.skip=99});return g})())"); a.wait(6000)
print(a.ev("[MO.L.Y[12],MO.L.Y[13],MO.L.Y[14],MO.L.Y[15]]"))
a.ev("MO.ride(0,13,14,'train')")
for i in range(4): a.wait(250); a.pg.screenshot(path=f'/tmp/rd{i}.png')
a.wait(1500); a.ev("MO.dice([6,6])"); a.wait(700); a.pg.screenshot(path='/tmp/rd4.png')
a.wait(1500); a.ev("MO.focus(0);MO.Z.D[0].G.position.set(...MO.spot(0,18).flatMap((v,i)=>i?[MO.gy(18),v]:[v]));MO.ride(0,18,19,'boat')"); a.wait(700); a.pg.screenshot(path='/tmp/rd5.png')
a.close()
