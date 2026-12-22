from h import App
a=App(412,892,scale=2); cdp=a.c.new_cdp_session(a.pg); cdp.send('Emulation.setCPUThrottlingRate',{'rate':4}); a.ev("setGame('go');0")
for r in range(2):
    for t in ['Home','Learn','Play','Ana','Pz','Set']:
        d=a.ev("""async t=>{const t0=performance.now();showTab(t);const js=performance.now()-t0;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));const p=performance.now()-t0;let long=0,l=performance.now();for(let i=0;i<30;i++){await new Promise(r=>requestAnimationFrame(r));const n=performance.now();long=Math.max(long,n-l);l=n}return [Math.round(js),Math.round(p),Math.round(long),document.querySelectorAll('#pg'+t+' *').length]}""",t); print(r,t,d)
d=a.ev("async()=>{const o=[];for(const f of [()=>menu('go'),()=>PL.setup(),()=>MO.setup(),()=>Cast.pick()]){const t0=performance.now();f();const js=performance.now()-t0;let long=0,l=performance.now(),n0=0;for(let i=0;i<24;i++){await new Promise(r=>requestAnimationFrame(r));const n=performance.now();long=Math.max(long,n-l);l=n}o.push([Math.round(js),Math.round(long)]);sheets.slice().forEach(x=>x.close());await new Promise(r=>setTimeout(r,500))}return o}"); print('sheets',d)
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
