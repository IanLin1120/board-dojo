"""十一種小遊戲：每種開起來玩幾下，拍照、檢查有沒有錯誤、分數在 0～100。用法 mg.py [代號,代號] [l=橫式]"""
import sys,random
from h import App; from hud import MK
from PIL import Image
ks=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1]!='all' else 'tw,tpe,jp,kr,cn,eu,us,sea,af,au,vc'.split(',')
land=len(sys.argv)>2; W,H=(732,356) if land else (356,732); F=[]
a=App(W,H,scale=1.5); a.ev("S.voice=false;S.sound=false;0"); a.ev(MK,['tw',.18,'']); a.wait(4500)
for k in ks:
    a.ev("k=>{MO.g.o.map=k;window.__s=null;MG.run(k,12345).then(s=>window.__s=s)}",k); a.wait(3600)
    r=a.ev("(()=>{const b=document.querySelector('.mgC canvas').getBoundingClientRect();return [b.left,b.top,b.width,b.height]})()")
    for i in range(6):
        x=r[0]+r[2]*random.uniform(.15,.85); y=r[1]+r[3]*random.uniform(.2,.9); a.pg.mouse.move(x,y); a.pg.mouse.down(); a.wait(260); a.pg.mouse.up(); a.wait(240)
    a.shot('mg_'+k); F.append('/tmp/s_mg_%s.png'%k); m=a.ev("[document.querySelector('.mgS em').textContent,document.querySelector('.mgC').clientHeight]"); a.ev("sheets[sheets.length-1].close();0"); a.wait(500); print(k,m,a.ev("__s"),a.ev("document.querySelectorAll('.mgO').length"))
print([e[:260] for e in a.err if 'GL Driver' not in e][:6]); a.close()
cw=250 if not land else 480; ch=int(cw*H/W); cl=6 if not land else 3; c=Image.new('RGB',(cw*cl,ch*((len(F)+cl-1)//cl)))
for i,f in enumerate(F): c.paste(Image.open(f).convert('RGB').resize((cw,ch)),(i%cl*cw,i//cl*ch))
c.save('/tmp/s_c.jpg',quality=88)
