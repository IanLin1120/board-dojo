"""道具屋：滿版、最上層、只有按 X 才關、買完不關、拿滿三張還留著。shop23.py"""
import sys,json; from h import App; from hud import MK; bad=0
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,'' if c else x,flush=True); bad+=not c
for W,H in ((356,732),(732,356)):
    a=App(W,H,scale=2)
    if W>H: a.ev("S.ori={mo:'l'};ORI.set(1);0")
    a.ev(MK,['au',.18,'']); a.wait(4500); a.ev("()=>{const g=MO.g,p=g.P[0];g.turn=0;p.items=[];p.cash=90000;window.__r=0;S.sound=false;MO.shop(p,1).then(()=>{__r=1})}"); a.wait(2500)
    for _ in range(24):
        if a.ev("sheets[sheets.length-1].el.querySelector('.sheet').getBoundingClientRect().top")<1: break
        a.wait(500)
    T="sheets[sheets.length-1]"; B=a.ev(f"(()=>{{const r={T}.el.querySelector('.sheet').getBoundingClientRect();return [r.left,r.top,r.width,r.height]}})()"); ok(f'{W}×{H} 滿版',B==[0,0,W,H],B); a.pg.screenshot(path=f'/tmp/s_sh_{W}_a.png')
    pts=[(W*x/10,H*y/12) for x in (1,3,5,7,9) for y in (1,3,5,7,9,11)]; O=a.ev("L=>L.filter(([x,y])=>!document.elementFromPoint(x,y).closest('.shWrap.fs')).length",pts); ok('沒有別的東西蓋在上面',O==0,O)
    n=0
    for x,y in pts:
        if a.ev("([x,y])=>{const e=document.elementFromPoint(x,y);return !!e.closest('button')}",[x,y]): continue
        a.pg.mouse.click(x,y); n+=1
    a.wait(400); ok(f'亂點 {n} 個地方都不會關、也不會買',a.ev(f"!{T}.closed&&!!{T}.el.isConnected&&MO.g.P[0].items.length===0&&__r===0"))
    a.ev("()=>{const s=sheets[sheets.length-1];s.back&&s.back()}"); a.wait(200); ok('返回鍵不會關',a.ev("__r")==0)
    e=a.ev(f"(()=>{{window.__el={T}.el;return 1}})()"); c0=a.ev("MO.g.P[0].cash"); a.ev("()=>document.querySelector('.moSp button:not([disabled])').click()"); a.wait(700); ok('買一張：畫面還在、錢變少、標已買',a.ev("__el.isConnected&&MO.g.P[0].items.length===1&&!!document.querySelector('.moSp .sold')") and a.ev("MO.g.P[0].cash")<c0 and a.ev("__r")==0)
    for _ in range(2): a.ev("()=>document.querySelector('.moSp button:not([disabled])').click()"); a.wait(700)
    ok('拿滿三張：還是留著，不能再買',a.ev("__el.isConnected&&MO.g.P[0].items.length===3&&!document.querySelector('.moSp button:not([disabled])')&&__r===0")); a.pg.screenshot(path=f'/tmp/s_sh_{W}_b.png')
    cut=a.ev("()=>[...document.querySelectorAll('.fs b,.fs small,.fs em,.fs button,.fs q')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline').map(e=>e.textContent)"); ok('字沒有被切掉',not cut,cut)
    a.pg.click('.fs .shX'); a.wait(600); ok('按 X 才關',a.ev("__r===1&&!document.querySelector('.fs')"))
    a.ev("()=>{const p=MO.g.P[0];p.items=[];p.cash=100;__r=0;MO.shop(p).then(()=>{__r=1})}"); a.wait(900); ok('錢不夠的不能按',a.ev("!document.querySelector('.moSp button:not([disabled])')")); a.pg.click('.fs .shX'); a.wait(500); ok('沒買直接離開',a.ev("__r")==1)
    print([e[:200] for e in a.err if 'GL Driver' not in e][:3]); a.close()
print('問題',bad)
