import sys
from h import App
mp=sys.argv[1]; k=sys.argv[2]; W,H=(412,892) if len(sys.argv)<4 else (892,412)
a=App(W,H,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.nxSec='0'")
a.ev("MO.start({map:'"+mp+"',lap:15,dice:2,np:4,lv:2,catch:1})")
for i in range(60):
    a.wait(500)
    if a.ev("!!MO.rq"): break
a.ev("clearInterval(MO.nxI);const g=MO.g;g.T.filter(x=>x.t==='prop').slice(0,16).forEach((x,i)=>{x.own=i%4;x.lv=1+i%4;MO.build(x)});g.P.forEach(p=>p.laps=13);g.dm={ok:1,done:0};MO.doomK='"+k+"';MO.dmS=3;MO.afk=0"); a.wait(1500)
a.ev("setTimeout(async()=>{window.DS=performance.now();await MO.doom();window.DE=performance.now()},50)")
for i in range(int(sys.argv[4]) if len(sys.argv)>4 else 8):
    a.wait(1500); a.shot(f'{mp}_{k}{i}')
a.wait(5000)
print(a.ev("[(window.DE-window.DS)|0,MO.g.P.map(p=>p.cash),MO.g.log.slice(-6).map(x=>x.t)]"))
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
