"""大廳能容納多少人：造 N 個假身分，量收訊息、驗章、重畫畫面要多久，和每秒流量。cap.py"""
from h import App
a=App(356,732,scale=1); a.ev("()=>{S.nick='因因';S.lbOk=1;S.sound=false;S.voice=false;saveS();window.Mqtt0=Mqtt;0}")
a.ev("async()=>{await LB.load();LB.on=true;LB.C=[{up:true,M:{send(){return true},close(){}}}];0}"); a.ev("()=>{LB.open2('room');0}"); a.wait(800); a.ev("()=>{LB.C=[{up:true,M:{send(){return true},close(){}}}];0}")
J="""async N=>{const X=crypto.subtle,A={name:'ECDSA',namedCurve:'P-256'},B={name:'ECDH',namedCurve:'P-256'},L=window.__L=window.__L||[];
while(L.length<N){const a=await X.generateKey(A,true,['sign','verify']),b=await X.generateKey(B,true,['deriveKey']);L.push({s:a.privateKey,k:[b64.e(await X.exportKey('raw',a.publicKey)),b64.e(await X.exportKey('raw',b.publicKey))]})}
const mk=async(z,i,o)=>{const b=JSON.stringify({...o,id:'x'+Math.random().toString(36).slice(2,10),at:Date.now()}),s=b64.e(await X.sign({name:'ECDSA',hash:'SHA-256'},z.s,new TextEncoder().encode(LB.T+'\\n'+b)));return new TextEncoder().encode(JSON.stringify({b,s,k:z.k}))};
const M=await Promise.all(L.slice(0,N).map((z,i)=>mk(z,i,{t:'p',n:'棋友'+i,c:'man',rm:i%4?null:{c:'1ABCDE',k:'te',n:2,m:4,s:1,st:0},iv:25000})));const by=M.reduce((a,m)=>a+m.length,0)/N;
let t=performance.now();for(const m of M)await LB.rx(m,LB.T);const first=performance.now()-t;
const M2=await Promise.all(L.slice(0,Math.min(N,60)).map((z,i)=>mk(z,i,{t:'p',n:'棋友'+i,c:'man',rm:null,iv:25000})));t=performance.now();for(const m of M2)await LB.rx(m,LB.T);const upd=(performance.now()-t)/M2.length;
t=performance.now();LB.sh.body.querySelector('.lbB')._h='';LB.ui();const ui=performance.now()-t;return {N:Object.keys(LB.P).length,by:Math.round(by),first:Math.round(first),upd:+upd.toFixed(2),ui:+ui.toFixed(1),iv:Math.round(LB.iv())}}"""
for n in (30,100,200,360,600):
    r=a.ev(J,n); iv=r['iv']/1000; print(n,r,f"平常每秒 {n/iv:.1f} 則、{n/iv*r['by']*3/1024:.1f} KB（3 個中繼站）；有人進來時瞬間 {n*3} 則 {n*3*r['by']/1024:.0f} KB",flush=True)
a.close()
