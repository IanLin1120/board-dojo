"""亂按測試：每個牌桌真的開起來，用亂數去按畫面上看得到的按鈕、牌、格子，抓錯誤、卡住、跑出畫面、字被切掉。monkey.py [遊戲,…|all] [p|l] [秒]"""
import sys,time,json; from h import App
K=6 # 時間加快倍數
INI="""(()=>{const K=%d,S=setTimeout.bind(window),I=setInterval.bind(window),D=Date.now.bind(Date),P=performance.now.bind(performance),d0=D(),p0=P();window.setTimeout=(f,d,...a)=>S(f,(d||0)/K,...a);window.setInterval=(f,d,...a)=>I(f,(d||0)/K,...a);Date.now=()=>d0+(D()-d0)*K;performance.now=()=>p0+(P()-p0)*K;window.__S=S;window.__I=I;
window.__unh=[];addEventListener('unhandledrejection',e=>__unh.push(String(e.reason&&e.reason.stack||e.reason).slice(0,300)));})();"""%K
MON=r"""(seed)=>{let s=seed;const R=()=>(s=(s*16807)%2147483647)/2147483647;window.__n=0;window.__lg=[];window.__bad={};window.__games=0;let was=null;
const vis=e=>{const r=e.getBoundingClientRect();return r.width>4&&r.height>4&&r.right>2&&r.bottom>2&&r.left<innerWidth-2&&r.top<innerHeight-2&&getComputedStyle(e).visibility!=='hidden'};
const nm=e=>(e.className&&String(e.className).slice(0,24)||e.tagName)+'|'+(e.dataset.x||e.dataset.c||e.dataset.k||'')+'|'+(e.textContent||'').trim().slice(0,14);
window.__mk=__I(()=>{try{if(!PT.el){window.__closed=(window.__closed||0)+1;return}
 if(PT.done&&!was){was=PT.done;__games++}if(!PT.done)was=null;
 const top=sheets[sheets.length-1],sh=top&&top!==PT.me?top.el||top.root||document.querySelector('.sheet:last-of-type'):null,root=sh||PT.el;
 let L=[...root.querySelectorAll('button:not([disabled]),[data-c],[data-i],[data-x],[data-r]')].filter(e=>vis(e)&&!/^(back|leave|afk|lim|rec|ori|cast|chat|snd|recs|fresh)$/.test(e.dataset.x||''));
 if(!sh&&PT.v&&PT.v.turn!==0&&!PT.v.ask&&!PT.done&&R()<.85)L=[];
 const cv=PT.el.querySelector('canvas');if(!sh&&cv&&R()<.35){const r=cv.getBoundingClientRect(),x=r.left+R()*r.width,y=r.top+R()*r.height;for(const t of ['pointerdown','pointerup','click'])cv.dispatchEvent(new PointerEvent(t,{bubbles:true,clientX:x,clientY:y,pointerId:1,isPrimary:true}));__n++;return}
 if(!L.length)return;const e=L[R()*L.length|0];__n++;__lg.push(nm(e));if(__lg.length>40)__lg.shift();e.click();}catch(x){__unh.push('mk '+(x.stack||x).toString().slice(0,300))}},70);
/* 版面檢查 */window.__I(()=>{const Z=T3.R;if(Z&&Z.r&&!Z.r.__o){Z.r.__o=1;Z.r.render=()=>{}}},150);window.__ck=__I(()=>{if(!PT.el)return;const W=innerWidth,H=innerHeight,B=(k,t)=>{if(!__bad[k])__bad[k]=t};
 PT.el.querySelectorAll('button,.nm,b,small,span,.msg').forEach(e=>{if(!vis(e)||!e.childNodes.length||getComputedStyle(e).opacity==='0')return;const r=e.getBoundingClientRect(),c=getComputedStyle(e);if([...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())&&c.overflowX!=='visible'&&e.scrollWidth>e.clientWidth+2&&e.clientWidth>0)B('切字 '+nm(e),[e.scrollWidth,e.clientWidth]);
 if(e.tagName==='BUTTON'&&!e.closest('.hScroll,.pcs,.emT,.hlB,.ptR')&&(r.left<-1||r.right>W+1||r.bottom>H+1||r.top<-1))B('出界 '+nm(e),[r.left,r.top,r.right,r.bottom].map(Math.round))});},900);}"""
OPT={'om':'{jk:2}','lb':'{decks:1}','dk':"{rule:'an',rook:1}",'cc':'{n:3,long:1}','n9':'{z:1}','ht':'{sp:1}','te':'{lim:1,bb:20}','gm':"{rule:'renju',open:'free'}"}
ks=sys.argv[1] if len(sys.argv)>1 else 'all'; dr=sys.argv[2] if len(sys.argv)>2 else 'p'; T=float(sys.argv[3]) if len(sys.argv)>3 else 40
if ks=='all': ks='b2,s7,bj,om,lb,n9,ht,cc,xm,mj,dk,te,gm'
bad=0
for k in ks.split(','):
    a=App(*((356,732) if dr=='p' else (732,356)),scale=1,init=INI)
    a.ev("()=>{S.onboard=true;S.autoUpd=false;S.voice=false;S.sound=false;S.ptSp='fast';S.nxSec='0';S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));sheets.slice().forEach(s=>s.close());0}")
    o=OPT.get(k,'{}'); a.ev("([k])=>{PT.open(k,{o:%s,lv:3});0}"%o,[k]); a.wait(500); a.ev(MON,abs(hash(k+dr))%99991+1)
    t0=time.time(); last=None; ls=t0; stuck=''
    while time.time()-t0<T:
        a.wait(1000); v=a.ev("()=>JSON.stringify([PT.v&&PT.v.turn,PT.v&&PT.v.hand&&PT.v.hand.length,PT.v&&PT.v.phase,!!PT.done,PT.v&&PT.v.fl,PT.v&&PT.v.ply,PT.v&&(PT.v.pile||0),PT.H&&PT.H.g&&JSON.stringify(PT.H.g).length])")
        if v!=last: last=v; ls=time.time()
        elif time.time()-ls>14 and not a.ev("!!PT.done"): stuck=v; break
    E=[e[:260] for e in a.err if 'GL Driver' not in e and 'proxy' not in e and 'KHR_' not in e]+a.ev("__unh"); r=a.ev("[__n,__games,__bad,window.__closed||0,__lg.slice(-6)]"); f=bool(E or stuck or r[2] or r[3])
    bad+=f; print('✗' if f else '✓',k,dr,'按',r[0],'下，打完',r[1],'局',('卡住 '+stuck+' '+json.dumps(r[4],ensure_ascii=False)) if stuck else '',json.dumps(r[2],ensure_ascii=False)[:600] if r[2] else '',('關掉 %d'%r[3]) if r[3] else '',E[:3] or '',flush=True)
    if f: a.pg.screenshot(path=f'/tmp/mk_{k}_{dr}.png')
    a.close()
print('有問題',bad)
