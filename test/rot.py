"""牌桌開桌後各種時間點旋轉，下方面板高度要和一開始就是橫式一樣。rot.py"""
import sys; from h import App
S=open('ios/App/nb.js',encoding='utf-8').read().replace('__LINK__','').replace('__VER__','3.23.0').replace('__DEV__','c'*16).replace('__PAD__','false')
INI="window.__m=[];window.webkit={messageHandlers:{nb:{postMessage(x){__m.push(x)}}}};"+S
P0="const s=document.documentElement.style;s.setProperty('--sat','62px');s.setProperty('--sab','34px');s.setProperty('--sal','0px');s.setProperty('--sar','0px');"; L0="const s=document.documentElement.style;s.setProperty('--sat','0px');s.setProperty('--sab','21px');s.setProperty('--sal','62px');s.setProperty('--sar','62px');"
EV="dispatchEvent(new Event('resize'));dispatchEvent(new Event('nbinsets'));"
R=[]; G="[PT.el.querySelector('.ptM').offsetHeight,PT.el.classList.contains('land')]"
for k,o in (('te','{lim:1,bb:20}'),('b2','{}'),('mj','{}')):
    base=None
    for d in (-1,300,900,1500,2600,4000):
        a=App(*( (874,402) if d<0 else (402,874)),nb=False,init=INI,scale=1); a.ev("()=>{S.onboard=true;S.autoUpd=false;S.voice=false;S.sound=false;S.ptSp='fast';S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));sheets.slice().forEach(s=>s.close());"+(L0 if d<0 else P0)+"0}"); a.wait(300)
        a.ev("([k])=>{PT.open(k,{o:%s,lv:2});0}"%o,[k])
        if d>=0:
            a.wait(d); a.pg.set_viewport_size({'width':874,'height':402}); a.ev("()=>{PT.v&&PT.draw();setTimeout(()=>{"+L0+EV+"},250);0}")
        m=0
        for i in range(14): a.wait(600); m=max(m,a.ev(G)[0])
        if d<0: base=m
        ok=m<=base+14; R.append(ok); print('✓' if ok else '✗',k,'直接橫式' if d<0 else f'{d}ms 時旋轉','面板最高',m,flush=True); a.close()
print(sum(R),'/',len(R))
