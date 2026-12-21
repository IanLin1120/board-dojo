import sys; from h import App
a=App(900,600,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false")
for mp in ['tw','jp','kr','cn','eu','us','sea']:
    a.ev(f"MO.el&&MO.close();MO.mount((()=>{{const g=MOD.make({{map:'{mp}',sz:'s',lap:20}},[0,1,2,3].map(Cast.at),Math.random);g.o.dice=2;g.o.catch=true;g.o.lv=2;g.turn=1;g.started=1;g.first=1;let k=0;g.T.forEach((x,i)=>{{if(x.t==='prop'&&i<8){{k++;x.own=k%4;x.lv=k;}}}});g.P.forEach(p=>p.skip=9);return g}})())"); a.wait(4500)
    a.ev("MO.cam=()=>{const Z=MO.Z,[x,z]=MO.at(4,0,0);Z.cam.fov=34;Z.cam.clearViewOffset();Z.cam.updateProjectionMatrix();Z.cam.position.set(x-.6,3.0,z+5.2);Z.cam.lookAt(x-.6,.5,z-.6)}"); a.wait(800)
    a.pg.screenshot(path=f'/tmp/bd_{mp}.png')
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
