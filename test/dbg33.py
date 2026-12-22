import sys
from h import App
a=App(412,892,scale=1)
F="2bak2h1/4a2Cr/4b1c2/p1R1C1p1p/9/P1c1P3P/Nr4N2/9/9/2BAKAB1R w - - 0 1"
a.ev("setGame('xq');S.drop='%s'"%sys.argv[1]); a.wait(500)
a.ev("const p={id:'tq1',g:'xq',lv:2,cat:'t',name:'t',init:{fen:'%s'},type:'win',s:300,sol:['i0i1']};PZ.open(p)"%F); a.wait(2500)
r=a.ev("(()=>{const c=document.querySelector('#pzB canvas').getBoundingClientRect();return [c.x,c.y,c.width,c.height]})()"); print(r)
x,y,w,h=r
cell=w/9.6
def pt(col,row): return (x+w/2+(col-5)*cell*1.0, y+h/2+(row-5.5)*cell)
import time
for c,rw in [(9,10),(8,10)]:
    px,py=pt(c,rw); a.pg.mouse.click(px,py); a.wait(600)
a.shot('xq3')
if sys.argv[1]!='single':
    px,py=pt(8,10); a.pg.mouse.click(px,py); a.wait(1500)
a.shot('xq4')
print(a.ev("[PZ.cur.s.i, PZ.tb.pend||null]"))
print([e for e in a.err if 'GL Driver' not in e][:5]); a.close()
