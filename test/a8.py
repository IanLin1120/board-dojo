import sys; sys.path.insert(0,'/home/claude/bd/test'); from h import *
import time
a=App(); a.click('[data-a=go]'); a.w(300); a.ev("setGame('go');showTab('Pz')"); a.pg.set_default_timeout(0); n=a.ev("PZD.go.length"); ok=0; slow=[]
for i in range(90,n):
    t=time.time(); r=a.pg.evaluate("""async i=>{const p=PZD.go[i];PZ.open(p);const c=PZ.cur;let n=0,T=[];const lim=new Promise(r=>setTimeout(()=>r('TIME'),25000));const run=(async()=>{while(n++<14&&c.st==='play'){const s=c.s,B=St.pos(s);let mv;const t0=performance.now();if(p.type==='lad')mv=B.name(goT(B.n).capture(B,B.parse(p.tgt)));else{const r=await Eng.call('go','solve',{n:B.n,buf:B.buf.slice(),target:B.parse(p.tgt),region:p.reg.map(B.parse),first:p.first});mv=B.name(r.pv[0]);T.push(Math.round(performance.now()-t0)+'ms/'+r.nodes);}await PZ.play(mv);}return c.st==='done'?c.msg.k:c.st+(c.msg?c.msg.t:'');})();const x=await Promise.race([lim,run]);if(x==='TIME')Eng.stop('go');return [p.id,p.cat,p.lv,p.reg.length,x,c.s.mv.join(' '),T.join(',')];}""",i); d=time.time()-t
    if r[4]=='ok': ok+=1
    if r[4]!='ok' or d>6: print(round(d,1),r,flush=True)
print('go',ok,'/',n,a.err)
