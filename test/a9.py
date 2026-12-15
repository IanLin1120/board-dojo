import sys; sys.path.insert(0,'/home/claude/bd/test'); from h import *
a=App(); a.click('[data-a=go]'); a.w(300)
def closeall(): a.ev("sheets.slice().forEach(s=>s.close())"); a.w(320)
for g in ('xq','chess'):
    closeall(); a.ev(f"setGame('{g}');showTab('Ana')"); a.w(300); a.ev(f"AN.load(St.make('{g}'),'x')"); a.w(400); a.ev("AN.cur().hide=true;AN.tb.draw()"); a.pg.locator('#anB canvas').screenshot(path=f'/tmp/c_{g}.png')
    with a.pg.expect_file_chooser() as fc: a.click('#anaTools [data-n=img]')
    fc.value.set_files(f'/tmp/c_{g}.png'); a.until("document.querySelector('.visW canvas')"); a.w(500); print(g,a.ev("document.querySelector('.shBody .callout').innerText")[:16])
    if g=='chess':
        r=a.ev("(()=>{const c=document.querySelector('.visW canvas').getBoundingClientRect();return [c.left,c.top,c.width,c.height]})()"); 
        for (u,v),(x,y) in zip([(.06,.06),(.94,.06),(.94,.94),(.06,.94)],[(.0555,.0555),(.9445,.0555),(.9445,.9445),(.0555,.9445)]):
            a.ev("document.querySelector('.shBody').scrollTop=999"); r=a.ev("(()=>{const c=document.querySelector('.visW canvas').getBoundingClientRect();return [c.left,c.top,c.width,c.height]})()"); a.pg.mouse.move(r[0]+u*r[2],r[1]+v*r[3]); a.pg.mouse.down(); a.pg.mouse.move(r[0]+x*r[2],r[1]+y*r[3]); a.pg.mouse.up()
    b=a.pg.evaluate("g=>{window.__b=null;const o=Edit.open;Edit.open=(q,I,x)=>{window.__b=I;Edit.open=o;return o(q,I,x)}}",g); a.click('.shFoot [data-a=ok]'); a.w(500); B=a.ev("__b.b"); T=a.ev(f"(()=>{{const G=rulesOf('{g}');G.setFen(CL0['{g}']);return Array.from(G.b)}})()"); print('  位置/顏色正確',sum((x>0)==(y>0) and (x<0)==(y<0) for x,y in zip(B,T)),'/',len(T)); closeall()
a.ev("setGame('chess');PL.start(PL.fresh('chess',{lv:1}))"); closeall(); a.ev("PL.user('e2e4')"); a.until("PL.can()&&PL.cur().s.i==2",20000); a.w(500); a.pg.reload(); a.until('window.__ready'); a.ev("showTab('Play')"); a.w(300); print('重開續局',a.ev("PL.cur().s.mv.join()"))
a.ev("setGame('mj');showTab('Pz');PZ.save('mj',{type:'mj',cat:'打哪一張',v:{hand:MJ.parse('123萬 456萬 789筒 東東東 45條 8條 中中'),melds:[],seen:Array(34).fill(0),turn:5,seat:1,round:0,recent:[],opp:[]}})"); a.w(400); print('自製麻將',a.ev("MJ.name(PZ.cur.p.ans)")); print(a.err)
