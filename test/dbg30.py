import sys
from h import App
mp=sys.argv[1]; k=sys.argv[2] if len(sys.argv)>2 else ''
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.nxSec='0'")
a.ev("MO.start({map:'"+mp+"',lap:15,dice:2,np:4,lv:2,catch:1})"); a.wait(5000); a.ev("MO.sp=()=>1")
a.shot(mp+'_0')
if k:
    a.ev("const g=MO.g;g.T.filter(x=>x.t==='prop').slice(0,16).forEach((x,i)=>{x.own=i%4;x.lv=1+i%4;MO.build(x)});g.dm={ok:1,done:0};MO.rnd0=MO.rnd;MO.rnd=()=>"+{'wave':'0.1','lava':'0.4','comet':'0.8'}[k]+";setTimeout(()=>{const r=MO.rnd0;MO.doom();setTimeout(()=>MO.rnd=r,50)},300)")
    for i,t in enumerate([900,900,900,900,900,900,900,900,2500]):
        a.wait(t); a.shot(f'{mp}_{k}{i}')
    print(a.ev("[MO.g.P.map(p=>p.cash),MO.g.T.filter(x=>x.lv>0).length,MO.g.log.slice(-6).map(x=>x.t)]"))
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
