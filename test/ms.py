"""任務表、小遊戲成績表的排版（直、橫）"""
from h import App
from PIL import Image
O=[]
P=None
for k,(W,H) in enumerate(((356,732),(732,356))):
    a=App(W,H,scale=1.6,p=P); P=a.p; a.ev("IDB.del('kv','mo:save');S.voice=false;S.sound=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if k else "")); a.ev("MO.start({map:'jp',lap:10,dice:2,np:4,lv:2,catch:1});0"); a.wait(4500)
    for i in range(40):
        if a.ev("!!MO.g.ms"): break
        a.wait(500)
    a.ev("MO.g.P[0].mc=[3,3,0];MO.g.P[0].mok=[0,1,0];MO.g.P[2].mc=[5,1,1];MO.g.P[2].mok=[1,0,1];MO.draw();MO.msSheet();0"); a.wait(700); a.shot(f'ms{k}a'); a.ev("sheets[sheets.length-1].close();0"); a.wait(300)
    a.ev('MO.Z.r.render=()=>{};0'); a.ev("MO.evBoard('撈金魚','🐟',MO.g.P.map((q,i)=>({q,s:[88,54,71,37][i],w:i===0,v:[2650,1350,1600,1100][i]})));0"); a.wait(900); a.shot(f'ms{k}b'); print([e[:200] for e in a.err if 'GL Driver' not in e][:3])
c=Image.new('RGB',(712+732,732))
for i,(n,x,y,w,h) in enumerate((('ms0a',0,0,356,732),('ms0b',356,0,356,732),('ms1a',712,0,732,356),('ms1b',712,366,732,356))): c.paste(Image.open(f'/tmp/s_{n}.png').convert('RGB').resize((w,h)),(x,y))
c.save('/tmp/s_c.jpg',quality=90); a.b.close(); P.stop()
