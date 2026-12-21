import sys; from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moZm=1")
a.ev("MO.sp=()=>1;MO.mount((()=>{const g=MOD.make({map:'tw',lap:20,np:4},MO.ids(),Math.random);g.o.dice=2;g.o.catch=true;g.o.lv=2;g.turn=0;g.started=1;g.first=0;g.P.forEach(p=>p.pos=13);g.T.forEach((x,k)=>{if(x.t==='prop'&&k>14&&k<22){x.own=k%4;x.lv=k%6;}});return g})())"); a.wait(6000)
a.shot('tw_follow')
a.ev("MO.rq=null;MO.ride(0,13,14,'train')"); a.wait(1100); a.shot('tw_train')
a.wait(2500); a.ev("MO.dice([5,5])"); a.wait(500); a.shot('tw_dice')
a.wait(2000); a.ev("MO.ride(0,18,19,'boat')"); a.wait(900); a.shot('tw_boat')
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
