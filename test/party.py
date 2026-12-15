import sys; sys.path.insert(0,'/home/claude/board-dojo/test')
from h import *
a=App(360,780,eng=False,scale=1.5)
a.ev("()=>{for(const k in PGS)(S.ptSeen=S.ptSeen||{})[k]=1;showTab('Home');$('#pgHome .pgBody').scrollTop=430}"); a.wait(400); a.shot('p0')
for i,k in enumerate(('b2','s7','bj','om','lb','xm')):
    a.ev(f"()=>PT.open('{k}')"); a.wait(700)
    if k=='bj': a.tap('[data-x=bet]')
    if k=='xm': a.wait(4200)
    a.wait(2600); a.shot(f'p{i+1}'); a.ev("()=>PT.close()"); a.wait(300)
a.ev("()=>{setGame('mj');showTab('Play');MjUI.lv=2;const g=MjGame({base:3,per:1,seed:9});g.dealer=0;g.deal();MjUI.g=g;MjUI.rec=false;MjUI.hist=[];(async()=>{for(let i=0;i<240&&g.phase!=='end';i++){if(g.phase==='draw')g.draw();else if(g.phase==='act')g.discard(mjAiDiscard(g,g.turn,2));else{const A=[1,2,3].map(j=>(g.last.p+j)%4).map(q=>{const c=mjClaims(g.hands[q],g.melds[q],g.last.k,q===(g.last.p+1)%4).filter(x=>x.a!=='hu');const r=c.length&&mjAiClaim(g,q,c,2);return r&&r.a!=='hu'?[q,r]:null}).filter(Boolean);if(A[0])g.claim(A[0][0],A[0][1]);else g.pass()}if(g.disc[0].length>9&&g.turn===0&&g.phase==='act')break}MjUI.run()})()}"); a.wait(900); a.shot('p7')
a.ev("()=>MJT.fx(1,'pon')"); a.wait(330); a.shot('p8'); a.wait(1200); a.ev("()=>MJT.fx(0,'zimo')"); a.wait(650); a.shot('p9'); a.wait(1500); a.ev("()=>Cast.pick()"); a.wait(500); a.shot('p10')
a.ev("()=>{sheets.slice().forEach(x=>x.close());MjUI.setup()}"); a.wait(500); a.shot('p11'); print(a.err); a.close()
from PIL import Image
W=Image.new('RGB',(6*300+50,2*650+10),'#777')
for i in range(12): W.paste(Image.open(f'/tmp/s_p{i}.png').convert('RGB').resize((300,650)),((i%6)*310,(i//6)*660))
W.save('/tmp/sheet.png')
