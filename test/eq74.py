"""末日重新分配、落後回起點、免罪卡、決勝圈的畫面。eq74.py [寬x高]"""
import sys; from h import App; from hud import MK
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '356x732').split('x')); a=App(W,H,scale=2); a.ev("(()=>{const st=setTimeout;window.setTimeout=(f,ms,...r)=>st(f,ms===5200?16000:ms,...r);return 0})()"); t=f'e74_{W}'
if W>H: a.ev("S.ori={mo:'l'};ORI.set(1);0")
a.ev(MK,['jp',.2,'']); a.wait(5000)
a.ev("""()=>{const g=MO.g;g.dec=[];g.P.forEach((p,i)=>{p.skip=0;delete p.cell;delete p.at;p.fx={};p.cash=[42000,61000,30000,820000][i];p.loan=0;p.laps=[7,8,6,9][i]});g.T.filter(x=>x.t==='prop').forEach((x,i)=>{x.own=i%5===4?-1:i%2?3:i%3;x.lv=x.own<0?0:x.own===3?[4,3,2,5][i%4]:i%3});MO.sp=()=>1;window.__E=null;const eb=MO.eqBoard;MO.eqBoard=E=>{window.__E=E;return eb(E)};MO.draw();window.__d=0;MO.even().then(()=>window.__d=1).catch(e=>window.__d='x '+e.stack);0}""")
n=0
for k in range(60):
    a.wait(500)
    if k in(1,4,8,12,16): a.shot(f'{t}_{n}'); n+=1
    if a.ev("!!__E"): break
a.wait(1500); a.shot(f"{t}_b"); print('分配',a.ev("__E&&[__E.g0,__E.g1,__E.mv.length,__E.dn.length,__E.cmp,__E.sh]"))
print('字超出',a.ev("[...document.querySelectorAll('.eq74 *')].filter(e=>e.children.length==0&&e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline').map(e=>e.className+':'+e.textContent)"),'框在畫面內',a.ev("(()=>{const r=document.querySelector('.eq74').getBoundingClientRect();return [r.left,r.top,innerWidth-r.right,innerHeight-r.bottom].map(Math.round)})()"))
for _ in range(20):
    a.wait(500)
    if a.ev("__d"): break
print('結束',a.ev("__d"),'重新算',a.ev("(()=>{const W=MO.g.P.map(p=>MOD.worth(MO.g,p));return Math.max(...W)-Math.min(...W)})()"))
a.ev("window.__d=0;(()=>{const g=MO.g,p=g.P[2];p.laps=5;p.pos=9;window.__c=[p.laps,p.cash,MOD.lagGo(g,p)];MO.lagHome(p).then(()=>window.__d=1).catch(e=>window.__d='x '+e.stack)})();0"); a.wait(900); a.shot(f'{t}_h')
for _ in range(40):
    a.wait(500)
    if a.ev("__d"): break
print('回起點',a.ev("__d"),a.ev("[__c,MO.g.P[2].laps,MO.g.P[2].pos,MO.g.P[2].cash,MOD.lagGo(MO.g,MO.g.P[2])]"))
a.ev("window.__d=0;(()=>{const g=MO.g,p=g.P[3];p.items=['pardon'];p.noPd=1;MO.lock(p,'jail').then(()=>{delete p.noPd;window.__d=1}).catch(e=>window.__d='x '+e.stack)})();0"); a.wait(900); a.shot(f'{t}_p')
for _ in range(60):
    a.wait(500)
    if a.ev("__d"): break
print('免罪卡',a.ev("[__d,MO.g.P[3].items,MO.g.P[3].skip,MO.g.P[3].at]"))
a.ev("(()=>{const g=MO.g;g.P[3].laps=15;window.__r=MOD.f5N(g);MO.f5Say();return 0})()"); a.wait(1200); a.shot(f'{t}_f'); print('決勝圈',a.ev("[MOD.f5(MO.g),MO.g.o.lap,__r]"))
print([e[:300] for e in a.err if 'GL Driver' not in e][:4]); a.close()
