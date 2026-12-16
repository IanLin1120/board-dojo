import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from h import *
a=App(eng=True)
for g,k in (('chess','sf'),('xq','pika'),('chess','fairy'),('xq','fairy'),('go','kata10'),('go','kata6')):
    r=a.ev('''async([g,k])=>{S.eng={[g]:k};const t=Date.now();const s=St.make(g,g==='go'?{n:19}:{});if(g==='go'){St.play(s,'Q16');St.play(s,'D4')}else if(g==='xq'){St.play(s,'h2e2')}else St.play(s,'e2e4');const a=await analyze(s);return [k,a.eng,a.label,a.list.slice(0,3).map(m=>[m.mv,m.label,m.pv.length,m.swing]),a.threat&&a.threat.mv,a.sims||a.nodes,Date.now()-t,Ex.why(s,a.list[0],a).map(x=>x.t)]}''',[g,k]); print(json.dumps(r,ensure_ascii=False)[:700])
# 取消與連續分析
print(a.ev('''async()=>{S.eng={go:'kata10'};const s=St.make('go',{n:9});const p=analyze(s,{ms:4000}).catch(e=>e.message);await sleep(300);Eng.stop('go');const r=await p;const t=Date.now();const b=await analyze(s,{ms:500});return [r,b.eng,Date.now()-t]}'''))
print(a.ev('''async()=>{S.eng={};return [await aiMove(St.make('go',{n:19}),4),await aiMove(St.make('xq'),4),await aiMove(St.make('chess'),4),await aiMove(St.make('go',{n:19}),3)]}'''))
print('life',a.ev('''async()=>{const s=St.make('go',{n:9,b:'D3 E3 F4 G4 G3 G2 H2 H1'.split(' '),w:'C4 D4 E4 F5 G5 H6 H4 H3 J2 C3 C2 C1'.split(' '),stm:1,komi:7.5});const r=await analyze(s);return [r.label,r.list.slice(0,3).map(m=>m.mv),r.life.map(g=>[g.st,g.m])]}'''))
print(a.err[:8]); a.close()
