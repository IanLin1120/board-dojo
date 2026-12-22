from h import App
a=App(412,892,scale=2); cdp=a.c.new_cdp_session(a.pg); cdp.send('Emulation.setCPUThrottlingRate',{'rate':4}); a.ev("setGame('go');0"); a.wait(1500)
for t in ['Learn','Play','Ana','Pz','Set','Home']: a.ev("t=>{showTab(t)}",t); a.wait(1200)
for r in range(2):
    for t in ['Learn','Play','Ana','Pz','Set','Home']:
        d=a.ev("""async t=>{const t0=performance.now();goTab(t);const js=performance.now()-t0;let fr=[],l=performance.now();for(;performance.now()-t0<900;){await new Promise(r=>requestAnimationFrame(r));const n=performance.now();fr.push(n-l);l=n}let acc=0,in200=0;for(const f of fr){acc+=f;if(acc<210)in200=Math.max(in200,f)}return [Math.round(js),'動畫期間最長格',Math.round(in200),'之後最長',Math.round(Math.max(...fr))]}""",t); print(r,t,d)
print(a.ev("async()=>{const o=[];for(let i=0;i<2;i++){const t0=performance.now();MO.setup();o.push(Math.round(performance.now()-t0));sheets.slice().forEach(x=>x.close());await new Promise(r=>setTimeout(r,600))}const t1=performance.now();for(const k of Object.keys(MMAP))MOD.board(k);o.push('boards',performance.now()-t1);const t2=performance.now();[0,1,2].map(i=>MO.cn(i));o.push(performance.now()-t2);const t3=performance.now();PZ.render();o.push('pz',performance.now()-t3);const t4=performance.now();Home.render();o.push('home',performance.now()-t4);return o}"))
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
