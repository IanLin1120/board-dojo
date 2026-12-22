import sys; from h import App
a=App(900,560,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moZm=1.7")
for mp in sys.argv[1:]:
    a.ev(f"MO.el&&MO.close();MO.mount((()=>{{const g=MOD.make({{map:'{mp}',sz:'m',lap:20}},MO.ids(),Math.random);g.o.dice=2;g.o.catch=true;g.o.lv=2;g.turn=1;g.started=1;g.first=1;let k=0;g.T.forEach(x=>{{if(x.t==='prop'){{x.own=k%4;x.lv=(k*7)%6;k++;}}}});g.P.forEach(p=>p.skip=99);return g}})())"); a.wait(4500)
    a.ev("MO.view='a';MO.el.querySelector('.moB').style.display='none';MO.el.querySelector('.moPs').style.display='none'"); a.wait(1800); a.pg.screenshot(path=f'/tmp/tr_{mp}.png')
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
