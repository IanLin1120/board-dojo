"""小遊戲名次表、收購升級等選單的排版。evb.py"""
from vt import VA; from hud import MK
from PIL import Image
F=[]
for W,H in ((356,732),(732,356)):
    a=VA(W,H,scale=2); a.ev("S.voice=false;S.sound=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if W>H else "")); a.ev(MK,['tw',.18,'']); a.wait(3500)
    J=lambda n: (a.wait(900),a.pg.screenshot(path=f'/tmp/s_{n}{W}.png'),F.append(f'/tmp/s_{n}{W}.png'))
    a.ev("()=>{const S0=window.setTimeout;window.setTimeout=(f,d,...z)=>d===4200?0:S0(f,d,...z);window.__L=%d;MO.g.o.lap=25;const g=MO.g;g.P.forEach(p=>p.laps=5);MO.draw();MO.evBoard('夜市套圈','🎯',MG.rank(g.P.map((q,i)=>({q,s:[100,100,72,38][i],t:[14.2,12.9,27,25.3][i]}))).map(r=>({...r,w:r.r===0,v:MG.prize(g,r.r)})));0}".replace('%d',__import__('sys').argv[1] if len(__import__('sys').argv)>1 else '9')); J('b0')
    a.ev("()=>{window.__cs=()=>{const t=sheets[sheets.length-1];if(t&&t!==MO.me)t.close()};__cs();const g=MO.g,p=g.P[0],x=g.T.find(t=>t.t==='prop'&&t.own<0);p.cash=180000;p.laps=__L;MO.prop(p,x);0}"); a.wait(400); J('b1')
    a.ev("()=>{__cs();const g=MO.g,p=g.P[0],x=g.T.find(t=>t.t==='prop'&&t.own===0&&t.lv<4)||g.T.find(t=>t.t==='prop'&&t.own<0);x.own=0;x.lv=0;p.cash=180000;p.laps=__L;MO.prop(p,x);0}"); a.wait(400); J('b2')
    a.ev("()=>{__cs();MO.buildDay(MO.g.P[0]);0}"); a.wait(400); J('b3')
    print([e[:240] for e in a.err if 'GL Driver' not in e][:4]); a.close()
c=Image.new('RGB',(356*4+20,732+356*2+10))
for i in range(4): c.paste(Image.open(F[i]).convert('RGB').resize((356,732)),(i*360,0)); c.paste(Image.open(F[4+i]).convert('RGB').resize((712,346)),((i%2)*720,740+(i//2)*350))
c.save('/tmp/s_evb.jpg',quality=88)
