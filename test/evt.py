"""真人停在特色格：小遊戲真的打開、玩完有成績表、錢有進帳；任務表、直橫式排版。用法 evt.py [地圖] [l]"""
from h import App; import sys
mp=sys.argv[1] if len(sys.argv)>1 else 'tw'; land=len(sys.argv)>2; W,H=(732,356) if land else (356,732)
a=App(W,H,scale=1.6); a.ev("IDB.del('kv','mo:save');S.voice=false;S.sound=false;S.moSp='fast';0"+(";S.ori={mo:'l'};ORI.set(1);0" if land else "")); a.ev("m=>{MO.start({map:m,lap:10,dice:2,np:4,lv:2,catch:1});0}",mp); a.wait(5000)
for i in range(60):
    if a.ev("!!MO.rq&&MO.g.turn===0"): break
    a.wait(1000)
a.wait(1500); a.shot('ev0'); 
if not a.ev("!!document.querySelector('.mgO')"): a.tap('.moMs'); a.wait(700); a.shot('ev1'); a.ev("sheets[sheets.length-1].close();0"); a.wait(400)
else: a.shot('ev1'); a.ev("sheets[sheets.length-1].close();0"); a.wait(9000)
c0=a.ev("MO.g.P.map(p=>p.cash)"); a.ev("()=>{const g=MO.g,q=MO.rq,t=g.T.findIndex(x=>x.t==='ev');window.__t=t;const p=g.P[0];g.evt=null;(async()=>{MO.rq=null;clearInterval(q.ti);p.pos=t;MO.place&&MO.place(0);await MO.land(p);window.__done=1})()}")
for i in range(20):
    a.wait(500)
    if a.ev("!!document.querySelector('.mgO canvas')"): break
a.wait(1200); a.shot('ev2'); a.wait(4000); r=a.ev("(()=>{const b=document.querySelector('.mgC canvas').getBoundingClientRect();return [b.left,b.top,b.width,b.height]})()")
import random
for i in range(int(__import__("os").environ.get("CL","200"))):
    if not a.ev("!!document.querySelector('.mgO canvas')"): break
    a.pg.mouse.click(r[0]+r[2]*random.uniform(.15,.85),r[1]+r[3]*random.uniform(.2,.9)); a.wait(700)
for i in range(60):   # 沒有顯示卡時跑得慢，直接讓時間到
    if not a.ev("!!document.querySelector('.mgO canvas')"): break
    a.ev("MG.cur&&(MG.cur.A.end=MG.cur.A.live||MG.cur.A.end);0"); a.wait(500)
a.wait(1300); a.shot('ev3'); print('成績表',a.ev("!!document.querySelector('.mgL')"),a.ev("document.querySelector('.mgL')&&document.querySelector('.mgL').innerText.replace(/\\n+/g,' ')"))
for i in range(20):
    a.wait(500)
    if a.ev("window.__done"): break
print('進帳',[b-x for x,b in zip(c0,a.ev("MO.g.P.map(p=>p.cash)"))],'選擇紀錄',a.ev("MO.g.dec.slice(-1)"),'紀錄',a.ev("MO.g.log.slice(-5).map(x=>x.t)"),'3D 恢復',a.ev("MO.Z.r.render.toString().length>60")); print([e[:240] for e in a.err if 'GL Driver' not in e][:4]); a.close()
from PIL import Image; c=Image.new('RGB',(W*4,H)) if not land else Image.new('RGB',(W*2,H*2))
for i in range(4): c.paste(Image.open(f'/tmp/s_ev{i}.png').convert('RGB').resize((W,H)),((i*W,0) if not land else (i%2*W,i//2*H)))
c.save('/tmp/s_c.jpg',quality=88)
