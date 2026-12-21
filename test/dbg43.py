from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.nxSec='0'")
a.ev("MO.start({map:'tw',lap:15,dice:2,np:4,lv:2,catch:1})")
for i in range(60):
    a.wait(500)
    if a.ev("!!MO.rq"): break
a.ev("clearInterval(MO.rq&&MO.rq.ti);MO.w=()=>new Promise(()=>{})"); a.wait(1500); a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close())")
for k,st in [('rail',8),('hsr',15),('air',0)]:
    a.ev("setTimeout(()=>{const p=MO.g.P[0];window.RD=0;MO.rideFx(p,p.pos,(p.pos+%d)%%MO.g.T.length,'%s').then(()=>window.RD=1)},50)"%(st if st else 18,k))
    for j in range(3):
        a.wait(900 if k!='air' else 1100); a.shot(f'ride_{k}{j}')
    for j in range(20):
        if a.ev("window.RD"): break
        a.wait(300)
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
