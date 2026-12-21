import sys
from h import App
mk=sys.argv[1] if len(sys.argv)>1 else 'tw'
a=App(412,892,scale=2); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moZm=1;S.moSp='mid'")
a.ev("MO.mount((()=>{const g=MOD.make({map:'MAPK',lap:20,np:4,veh:'rick'},MO.ids(),Math.random);g.o.dice=2;g.o.lv=2;g.turn=0;g.started=1;g.first=0;let k=0;g.T.forEach(x=>{if(x.t==='prop'&&k++%2){x.own=k%4;x.lv=1+k%5;}});g.P.forEach((p,i)=>{p.pos=[1,2,3,1][i];p.skip=0;p.veh=['rick','pumpkin','car','bike'][i]});return g})())".replace('MAPK',mk)); a.wait(6000); a.ev("MO.tok++")
a.shot('h1')
a.ev("MO.view='a';MO.btns&&MO.btns()"); a.wait(2500); a.shot('h2')
a.ev("MO.view='f';MO.disaster('quake',MO.g.P[1])"); a.wait(1500); a.shot('h3'); a.wait(4000)
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
