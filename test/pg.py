from h import App
from PIL import Image
a=App(356,732,scale=2); a.ev("S.voice=false;0"); L=[]
for g,t in (('go','Play'),('xq','Play'),('chess','Ana'),('xq','Pz'),('sg','Learn')):
    a.ev(f"(()=>{{sheets.slice().forEach(x=>x.close());setGame('{g}');showTab('{t}');if('{t}'==='Play')PL.start(PL.fresh('{g}',{{init:'{g}'==='go'?{{n:19}}:{{}},me:2}}));if('{t}'==='Ana')AN.demo&&AN.demo()}})()"); a.wait(1600); a.pg.screenshot(path='/tmp/pg.png'); L.append(Image.open('/tmp/pg.png').convert('RGB').crop((0,0,712,520)))
W,H=L[0].size; S=Image.new('RGB',(W*3,H*2)); [S.paste(m,(i%3*W,i//3*H)) for i,m in enumerate(L)]; S.save('/tmp/pgs.png'); print(a.err[:3]); a.close()
