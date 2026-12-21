from h import App
a=App(600,600,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moZm=1")
a.ev("MO.mount((()=>{const g=MOD.make({map:'tw',lap:20,np:2},MO.ids(),Math.random);g.o.dice=2;g.turn=0;g.started=1;g.first=0;g.P.forEach(p=>{p.pos=13;p.skip=0});return g})())"); a.wait(5000); a.ev("MO.tok++")
print(a.ev("(()=>{try{const V=MO.veh('train','man');return [V.children.length, Object.keys(MO.Z.vc||{})]}catch(e){return 'ERR '+e.message+' '+e.stack.slice(0,400)}})()"))
print(a.ev("[...Array(36).keys()].map(i=>+MO.L.Y[i].toFixed(2)).join(' ')"))
print(a.ev("(()=>{const L=MO.L;const o=[];for(let z=L.b[2];z<L.b[3];z+=1.5){let r='';for(let x=L.b[0];x<L.b[1];x+=1){const h=L.H(x,z);r+=h<0?'.':h<.5?'-':h<1?'+':h<1.6?'*':h<2.2?'#':'@'}o.push(r)}return o.join('\\n')})()"))
a.close()
