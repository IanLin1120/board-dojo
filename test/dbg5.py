from h import App
a=App(600,600,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moZm=.6;S.moSp='mid'")
a.ev("MO.mount((()=>{const g=MOD.make({map:'tw',lap:20,np:2},MO.ids(),Math.random);g.o.dice=2;g.turn=0;g.started=1;g.first=0;g.P.forEach(p=>{p.pos=18;p.skip=0});return g})())"); a.wait(5000); a.ev("MO.tok++")
print(a.ev("(async()=>{const t0=performance.now();let st=[];const f=MO.anim;MO.anim=(ms,cb)=>{st.push(ms);return f(ms,k=>{try{cb(k)}catch(e){st.push('ERR '+e.message)}})};try{await MO.ride(0,18,19,'boat')}catch(e){st.push('X '+e.message)}MO.anim=f;return [performance.now()-t0,st.slice(0,5)]})()"))
print([e for e in a.err if 'GL' not in e][:3]); a.close()
