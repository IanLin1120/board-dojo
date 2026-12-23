"""觀看下方地圖、任務表、開局快速按鈕的畫面。用法 sight.py [地圖] [白天0.18/晚上0.75]"""
import sys; from h import App; from hud import MK
from PIL import Image
m=sys.argv[1] if len(sys.argv)>1 else 'tw'; t=float(sys.argv[2]) if len(sys.argv)>2 else .18; P=None; F=[]
for W,H in ((356,732),(732,356)):
    a=App(W,H,scale=1.6,p=P); P=a.p; L=W>H; T='l' if L else 'p'
    def sh(n): a.shot(f'sg{T}{n}'); F.append((f'/tmp/s_sg{T}{n}.png',W,H))
    a.ev("S.voice=false;S.sound=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if L else ""))
    a.ev("S.moO={map:'tw',veh:'carpet',bz:38,sh:'',lap:20,np:4};MO.setup();0"); a.wait(900); sh('0'); a.tap('.moQk [data-q=lap]'); a.wait(1300); sh('1'); a.ev("sheets.slice().forEach(x=>x.close());0"); a.wait(400)
    a.ev(MK,[m,t,'']); a.wait(5000); a.ev("MO.g.o.lap=20;MO.g.ms=null;MO.msNew();MO.g.P[0].mc=[3,1,0];MO.g.P[2].mok=[1,0,1];MO.draw();MO.msSheet();0"); a.wait(800); sh('2'); a.ev("sheets[sheets.length-1].close();0"); a.wait(300)
    a.tap('[data-m=sv]'); a.wait(3500); sh('3')
    for i in range(6): a.ev("MO.zoom(MO.zm/1.45);0"); a.wait(150)
    a.ev("MO.man=(()=>{const L=MO.Z.geoGeo,t=L.towns[2],k=MO.Z.geoK;return new THREE.Vector3(t.x*k,0,t.z*k)})();0"); a.wait(3000); sh('4')
    a.ev("(()=>{const g=MO.g;g.turn=0;MO.rq={p:g.P[0],aim:7,st:'idle',res(){}};MO.draw()})()"); a.wait(2500); sh('5'); print(W,'在看地圖',a.ev("[!!MO.sv,MO.zm.toFixed(2),MO.Z.r.info.render.calls]")); a.tap('[data-m=me3]'); a.wait(2500); sh('6'); print('回來',a.ev("[!!MO.sv,MO.zm,MO.Z.tg.every(G=>G.visible),MO.Z.D.every(d=>d.G.visible),MO.el.className]"),[e[:200] for e in a.err if 'GL Driver' not in e][:3]); a.b.close()
P.stop(); w=1424; c=Image.new('RGB',(1780+0,732*1+356*2+0)); x=y=0
pp=[f for f in F if f[1]<f[2]]; ll=[f for f in F if f[1]>f[2]]; c=Image.new('RGB',(7*300,617+2*292))
for i,(f,_,_) in enumerate(pp): c.paste(Image.open(f).convert('RGB').resize((300,617)),(i*300,0))
for i,(f,_,_) in enumerate(ll): c.paste(Image.open(f).convert('RGB').resize((520,253)),(i%4*525,617+i//4*262))
c.save('/tmp/s_c.jpg',quality=88)
