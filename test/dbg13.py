from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.nxSec='0'")
a.ev("MO.sp=()=>.05;MO.mount((()=>{const g=MOD.make({map:'tw',sz:'m',lap:20},[0,1,2,3].map(Cast.at),Math.random);g.o.dice=2;g.o.catch=true;g.o.lv=3;g.turn=1;g.started=1;g.first=1;let k=0;g.T.forEach(x=>{if(x.t==='prop'){x.own=k%4;x.lv=k%5;k++;}});g.P.forEach(p=>p.skip=99);return g})())"); a.wait(4500)
print(a.ev("[MO.g.P.map(p=>p.id), MO.g.T.filter(x=>x.t==='prop').map(x=>x.own).join('')]"))
print([e for e in a.err if 'GL' not in e][:3]); a.close()
