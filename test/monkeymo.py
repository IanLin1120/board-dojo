"""環遊地王亂按測試（虛擬時鐘、不畫圖）：真的打完一局，過程中亂按畫面上看得到的東西，抓錯誤、卡住、出界、切字。monkeymo.py [p|l] [真實秒數] [地圖] [圈數] [亂數種子]"""
import sys,time,json,random; from vt import VA
dr=sys.argv[1] if len(sys.argv)>1 else 'p'; T=float(sys.argv[2]) if len(sys.argv)>2 else 90; mp=sys.argv[3] if len(sys.argv)>3 else 'tw'; lap=int(sys.argv[4]) if len(sys.argv)>4 else 4; sd=int(sys.argv[5]) if len(sys.argv)>5 else 7
FN=r"""(seed)=>{let s=seed;const R=()=>(s=(s*16807)%2147483647)/2147483647;window.__n=0;window.__lg=[];window.__bad={};window.__unh=[];addEventListener('unhandledrejection',e=>__unh.push(String(e.reason&&e.reason.stack||e.reason).slice(0,300)));
const vis=e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return r.width>4&&r.height>4&&r.right>2&&r.bottom>2&&r.left<innerWidth-2&&r.top<innerHeight-2&&c.visibility!=='hidden'&&+c.opacity>.3},nm=e=>(e.className&&String(e.className).slice(0,22)||e.tagName)+'|'+(e.dataset.m||e.dataset.c||e.dataset.it||e.dataset.aim||'')+'|'+(e.textContent||'').trim().slice(0,14);
window.__ck=()=>{try{if(!MO.el)return 'closed';const top=sheets[sheets.length-1],sh=top&&top!==MO.me?top.el:null;if(!sh&&!MO.rq&&R()<.93&&!MO.el.querySelector('.mgW,.skipB'))return 0;const L=[...(sh||MO.el).querySelectorAll('button:not([disabled]),[data-c],[data-t],[data-f],[data-b],[data-pc]')].filter(e=>vis(e)&&!/^(back|afk|end|ori|rule|snd|chat|rp|rlog|again)$/.test(e.dataset.m||'')&&!/離開|結束這一局/.test(e.textContent));if(!L.length)return 0;const e=L[R()*L.length|0];__n++;__lg.push(nm(e));if(__lg.length>60)__lg.shift();e.click();return 1}catch(x){__unh.push('mk '+(x.stack||x).toString().slice(0,300))}};
window.__lay=()=>{if(!MO.el)return;const W=innerWidth,H=innerHeight,B=(k,t)=>{if(!__bad[k])__bad[k]=t},top=sheets[sheets.length-1],r0=top&&top!==MO.me?top.el:MO.el;if(r0.classList.contains('shWrap')&&!r0.classList.contains('on'))return;r0.querySelectorAll('button,b,small,em,span,.moBn').forEach(e=>{if(!vis(e))return;const r=e.getBoundingClientRect(),c=getComputedStyle(e),t=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());if(t&&c.display!=='inline'&&c.overflowX!=='visible'&&e.scrollWidth>e.clientWidth+2)B('切字 '+nm(e),[e.scrollWidth,e.clientWidth]);if((e.tagName==='BUTTON'||/moBn/.test(e.className))&&!e.closest('.hScroll,.moSh,.moQn,.shBody,.moLp')&&(r.left<-1||r.right>W+1||r.top<-1||r.bottom>H+1))B('出界 '+nm(e),[r.left,r.top,r.right,r.bottom].map(Math.round))})}}"""
a=VA(*((356,732) if dr=='p' else (732,356)),scale=1); a.ev("IDB.del('kv','mo:save');S.onboard=true;S.voice=false;S.sound=false;S.nxSec='0';S.moSp='mid';S.gnd='sim';0")
a.ev("([m,l])=>{MO.start({map:m,lap:l,dice:2,np:4,lv:3,catch:1,bz:28})}",[mp,lap]); a.wait(5000); a.on(); a.ev(FN,sd)
t0=time.time(); last=None; ls=0; vt=0; stuck=''; ov=0; i=0
while time.time()-t0<T:
    a.step(350,50); vt+=.35; i+=1; a.ev("__ck()")
    if i%4: continue
    a.ev("__lay()"); v=a.ev("()=>MO.g?JSON.stringify([MO.g.turn,MO.g.round,MO.g.P.map(p=>[p.pos,p.cash,p.laps,p.items.length]),MO.rq&&MO.rq.st,!!MO.g.over]):'none'")
    if v!=last: last=v; ls=vt
    elif v.endswith('true]'): ov=1; break
    elif vt-ls>90: stuck=v; break
E=[e[:260] for e in a.err if 'GL Driver' not in e and 'proxy' not in e and 'KHR_' not in e]+a.ev("__unh"); r=a.ev("[__n,__bad,__lg.slice(-10)]")
print('✗' if E or stuck or r[1] else '✓',mp,dr,'虛擬',round(vt),'秒，按',r[0],'下','打完' if ov else '',a.ev("MO.g?MO.g.P.map(p=>p.laps+'圈$'+Math.round(p.cash)):0"),('卡住 '+stuck+json.dumps(r[2],ensure_ascii=False)) if stuck else '',json.dumps(r[1],ensure_ascii=False)[:1200] if r[1] else '',E[:4] or '',flush=True); a.pg.screenshot(path=f'/tmp/mkmo_{dr}.png'); a.close()
