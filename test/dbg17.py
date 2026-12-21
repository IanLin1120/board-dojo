from h import App
a=App(412,892,scale=2); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moZm=1;S.moSp='mid'")
a.ev("MO.start({map:'tw',lap:20,dice:2,np:4,lv:2,catch:1,veh:'rick'})"); a.wait(9000)
a.ev("const g=MO.g;g.T.forEach((x,i)=>{if(x.t==='prop'&&i<14&&i>1){x.own=i%4;x.lv=i%3}});g.P.forEach(p=>p.pos=g.P[0].pos);MO.relay();MO.bar();MO.draw();Object.values(MO.g.T).forEach(x=>x.t==='prop'&&MO.build(x,'init'))"); a.wait(2500); a.shot('k1')
a.ev("MO.view='a'"); a.wait(2500); a.shot('k2')
a.ev("MO.view='f';MO.Z.dn=.5"); a.wait(2500); a.shot('k3')
print(a.ev("!!MO.rq"), [e for e in a.err if 'GL Driver' not in e][:4]); a.close()
