"""末日演到一半就離開：聲音、震動、鏡頭上的東西都要停，再進來畫面正常；快速模式也跑一次"""
from h import App
a=App(356,732,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;0")
for i,k in enumerate(('twist','lava')):
    a.ev("MO.start({map:'tw',lap:20,dice:2,np:4,lv:2,catch:1});0"); a.wait(6000); a.ev("k=>{MO.tok++;MO.turn=async()=>{};MO.doomFx(k).catch(()=>{})}",k); a.wait(4500); on=a.ev("[IM.on,IM.sn.length,document.querySelectorAll('.imL').length]"); a.ev("MO.close();0"); a.wait(1500)
    print(k,'離開前',on,'離開後',a.ev("[IM.on,IM.sn.length,document.querySelectorAll('.imL').length,!!MO.el]"),a.ev("()=>{window.__h=0;const h=IM.hap;IM.hap=()=>{window.__h++};return new Promise(r=>setTimeout(()=>{IM.hap=h;r(__h)},900))}"))
a.ev("S.moSp='fast';MO.start({map:'jp',lap:20,dice:2,np:4,lv:2,catch:1});0"); a.wait(6000); a.ev("()=>{MO.tok++;MO.turn=async()=>{};window.__t=performance.now();window.__d=0;MO.doomFx('comet').then(()=>{window.__d=performance.now()-__t})}")
for _ in range(80):
    a.wait(500)
    if a.ev("__d"): break
print('快速模式',a.ev("[Math.round(__d),IM.on,MO.sp(),MO.el.className]"),a.ev("MO.Z.tg.filter(t=>!t.visible).length")); print([e[:300] for e in a.err if 'GL Driver' not in e][:4]); a.close()
