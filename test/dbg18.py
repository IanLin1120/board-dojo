from h import App
a=App(412,892,scale=2); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moZm=1")
a.ev("MO.sp=()=>.15;MO.start({map:'tw',lap:20,dice:2,np:4,lv:2,catch:1,veh:'car'})")
for i in range(60):
    a.wait(1000)
    if a.ev("!!MO.rq"): break
a.ev("const g=MO.g;g.T.forEach((x,i)=>{if(x.t==='prop'&&x.own<0&&Math.abs(i-g.P[0].pos)<12&&i%2){x.own=(i%3)+1;x.lv=1}});MO.bar()"); a.wait(3500); a.shot('m1')
a.ev("$('[data-nd=\"1\"]').click()"); a.wait(400); a.shot('m2')
a.wait(8000); print('auto', a.ev("!MO.rq||MO.rq.left"))
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
