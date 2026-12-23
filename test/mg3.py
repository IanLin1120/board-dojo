"""小遊戲 3D 舞台：每一種開起來，倒數、玩到一半、玩一陣子各拍一張。mg3.py [代號,…] [l=橫式]。會檢查錯誤、公仔有沒有還回棋盤、畫一格要多少個指令"""
import sys, random
from h import App; from hud import MK
from PIL import Image
ks=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1]!='all' else 'tw,tpe,jp,kr,cn,eu,us,sea,af,au,vc'.split(',')
land=len(sys.argv)>2 and sys.argv[2]=='l'; W,H=(732,356) if land else (356,732); F=[]
a=App(W,H,scale=1.5); a.ev("S.voice=false;S.sound=false;0"); a.ev(MK,['tw',.18,'']); a.wait(3500)
ST="MO.Z.D.map(d=>[d.G.parent===MO.Z.s,d.s0.toFixed(3),d.G.visible,d.ride|0].join())"
for k in ks:
    a.ev("k=>{const g=MO.g;g.o.map=k;g.T=MOD.board(k).map((t,i)=>({...t,i}));window.__s=null;0}",k); b0=a.ev(ST)
    a.ev("k=>{MG.run(k,12345).then(s=>window.__s=s);0}",k); a.wait(1500); a.shot(f'm3_{k}_0'); F.append(f'/tmp/s_m3_{k}_0.png'); 
    for _ in range(60):
        a.wait(250)
        if a.ev("MG.cur&&MG.cur.A.live"): break
    a.wait(900 if k!='cn' else 6500)
    def tap(x,y,ms=140): a.pg.mouse.move(W*x,H*y); a.pg.mouse.down(); a.wait(ms); a.pg.mouse.up()
    if k in('kr','tpe'): a.pg.mouse.move(W*.5,H*.6); a.pg.mouse.down(); a.wait(1500); a.shot(f'm3_{k}_1'); a.pg.mouse.up(); a.wait(1600); a.pg.mouse.down(); a.wait(1200); a.pg.mouse.up()
    else:
        for i in range(3): tap(random.uniform(.25,.75),random.uniform(.35,.75)); a.wait(330)
        a.shot(f'm3_{k}_1')
        for i in range(4): tap(random.uniform(.25,.75),random.uniform(.35,.75)); a.wait(700)
    a.shot(f'm3_{k}_2'); F+= [f'/tmp/s_m3_{k}_1.png',f'/tmp/s_m3_{k}_2.png']
    inf=a.ev("[MO.Z.r.info.render.calls,MO.Z.r.info.render.triangles,!!MG.cur.X,MG.cur.A.sc]"); a.ev("sheets[sheets.length-1].close();0"); a.wait(500); print(k,'指令/三角形/3D/分數',inf,'結束',a.ev("__s"),'公仔還原',b0==a.ev(ST) or (b0,a.ev(ST)),'殘留',a.ev("[document.querySelectorAll('.mgO').length,MO.el.classList.contains('mg3'),MO.Z.hold]"),flush=True)
print('退回平面',a.ev('MG.e3||0'),[e[:400] for e in a.err if 'GL Driver' not in e][:6]); a.close()
cw=300 if not land else 480; ch=int(cw*H/W); cl=6 if not land else 3; c=Image.new('RGB',(cw*cl,ch*((len(F)+cl-1)//cl)))
for i,f in enumerate(F): c.paste(Image.open(f).convert('RGB').resize((cw,ch)),(i%cl*cw,i//cl*ch))
c.save('/tmp/s_m3.jpg',quality=88)
