import sys; from h import App
W,H=(int(sys.argv[1]),int(sys.argv[2]))
a=App(W,H,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moZm=1")
for mp in sys.argv[3:]:
    a.ev(f"MO.el&&MO.close();MO.mount((()=>{{const g=MOD.make({{map:'{mp}',lap:20,np:4}},MO.ids(),Math.random);g.o.dice=2;g.o.catch=true;g.o.lv=2;g.turn=1;g.started=1;g.first=1;let k=0;g.T.forEach(x=>{{if(x.t==='prop'&&k++%2){{x.own=k%4;x.lv=k%6;}}}});g.P.forEach(p=>p.skip=99);return g}})())"); a.wait(6000)
    a.ev("MO.view='a'"); a.wait(1800); a.pg.screenshot(path=f'/tmp/mp_{mp}.png')
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
