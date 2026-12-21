from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.nxSec='0'")
a.ev("MO.start({map:'tw',lap:15,dice:2,np:2,lv:2,catch:1})"); a.wait(3500)
a.ev("MO.turn=async()=>{await new Promise(r=>setTimeout(r,60000))}")
a.wait(2500)
a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close());MO.rdS=5")
for k in ['rail','hsr','air']:
    a.ev("setTimeout(()=>{const p=MO.g.P[0];MO.focus(0);MO.rideFx(p,p.pos,(p.pos+9)%%MO.g.T.length,'%s')},50)"%k)
    a.wait(1200); a.shot('r_'+k); a.wait(4000)
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
