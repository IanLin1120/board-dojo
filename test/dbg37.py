import sys
from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false")
mp=sys.argv[1]; L=sys.argv[2].split(',')
a.ev("MO.start({map:'"+mp+"',lap:15,dice:2,np:4,lv:2,catch:1})")
for i in range(40):
    a.wait(500)
    if a.ev("!!MO.rq"): break
a.ev("clearInterval(MO.nxI);sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close())")
a.ev("const g=MO.g;g.T.filter(x=>x.t==='prop').slice(0,7).forEach((x,i)=>{x.n=%s[i%%%d];x.own=0;x.lv=5;MO.build(x)})"%(str(L),len(L))); a.wait(2500)
a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close())"); a.wait(500)
a.shot('lm_'+mp)
a.ev("MO.view='a'"); a.wait(2500); a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close())"); a.wait(400); a.shot('ov_'+mp)
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
