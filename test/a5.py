import sys; sys.path.insert(0,'/home/claude/bd/test'); from h import *
from a2 import tap
a=App(); a.click('[data-a=go]'); a.w(300)
def closeall(): a.ev("sheets.slice().forEach(s=>s.close())"); a.w(320)
def tab(g,t): closeall(); a.ev(f"setGame('{g}');showTab('{t}')"); a.w(400)
# 殘局：故意下錯 → 繼續 → 退回 → 答對
tab('go','Pz'); a.w(800); a.shot('z0'); a.ev("PZ.open(PZD.go.find(p=>p.type==='life'&&p.first==='live'&&p.lv===3))"); a.w(300)
w=a.ev("(()=>{const p=PZ.cur.p;return p.reg.filter(x=>x!==p.sol[0]).map(x=>St.ix(PZ.cur.s,x)).filter(i=>!St.draw(PZ.cur.s).b[i]&&St.legal(PZ.cur.s,St.nm(PZ.cur.s,i)))[0]})()")
tap(a,'PZ.tb',w); a.until("PZ.cur.msg",20000); a.w(300); a.shot('z1'); print(a.ev("document.querySelector('#pzC').innerText")[:500]); a.click('[data-z=cont]'); a.until("!PZ.cur.busy",20000); a.w(400); print('繼續:',a.ev("PZ.cur.msg&&PZ.cur.msg.t+PZ.cur.msg.d"))
for _ in range(6):
    if a.ev("PZ.cur.st")=='done': break
    i=a.ev("(()=>{const c=PZ.cur;return c.p.reg.map(x=>St.ix(c.s,x)).filter(i=>!St.draw(c.s).b[i]&&St.legal(c.s,St.nm(c.s,i)))[0]})()")
    if i is None: break
    tap(a,'PZ.tb',i); a.w(100); a.until("!PZ.cur.busy",20000); a.w(200)
print('結局:',a.ev("JSON.stringify(PZ.cur.msg)")[:300]); a.shot('z2')
a.click('#pzTools [data-z=again]'); a.w(300); a.click('#pzTools [data-z=ai]'); a.until("PZ.cur.rec&&PZ.cur.rec.all",30000); a.w(300); a.shot('z3'); a.ev("document.querySelector('#pgPz .pgBody').scrollTop=420"); a.w(200); a.shot('z4'); print(a.ev("document.querySelector('#pzC').innerText")[:500]); a.click('.varL button.no'); a.w(500); a.click('.shFoot [data-v="+"]'); a.w(400); a.shot('z5'); closeall()
# 西洋棋殘局下錯
tab('chess','Pz'); a.ev("PZ.open(PZD.chess.find(p=>p.name.includes('菲利多遺產')))"); a.w(300); a.ev("PZ.play('h6f7')"); a.until("!PZ.cur.busy",20000); a.w(300); print(a.ev("document.querySelector('#pzC').innerText")[:600]); a.shot('z6')
# 自製：用題圖
tab('go','Pz'); a.ev("PZ.setup('go',{n:9,b:'D3 E3 F4 G4 G3 G2 H2 H1'.split(' '),w:'C4 D4 E4 F5 G5 H6 H4 H3 J2 C3 C2 C1'.split(' '),stm:1,komi:7.5})"); a.w(600)
p=a.ev("(()=>{const c=document.querySelector('.shBody canvas').getBoundingClientRect();return [c.left,c.top,c.width]})()"); n=9; co=.62+.55*.75; cell=p[2]/(8+co*2); a.pg.mouse.click(p[0]+co*cell+6*cell,p[1]+co*cell+6*cell); a.w(300); a.pg.fill('#pzN','我的第一題'); a.click('.shFoot [data-a=ai]'); a.until("document.querySelector('#pzR .callout')",40000); a.w(300); print('自製:',a.ev("document.querySelector('#pzR').innerText")[:200]); a.shot('z7'); a.click('.shFoot [data-a=save]'); a.until("DB.my.length",30000); a.w(600); print(a.ev("JSON.stringify([DB.my[0].name,DB.my[0].sol,curTab,PZ.cur&&PZ.cur.p.id])"))
code=a.ev("PZ.code(DB.my[0])"); print('代碼長',len(code)); closeall()
for g in ('xq','chess'): 
    tab(g,'Pz'); a.ev(f"PZ.edit({{g:'{g}'}})"); a.w(600); a.shot('e_'+g); a.click('.shFoot [data-e=ok]'); a.w(600); a.click('.shFoot [data-a=ai]'); a.until("document.querySelector('#pzR .callout')",40000); closeall()
print(a.err); sheet(['z0','z1','z2','z3','z4'],'/tmp/o1.png'); sheet(['z5','z6','z7','e_xq','e_chess'],'/tmp/o2.png')
