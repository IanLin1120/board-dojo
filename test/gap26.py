"""每個畫面量按鈕間距：上下、左右相鄰的按鈕（扣掉立體底邊）至少要看得到空隙。gap26.py [寬x高,…] [畫面,…]"""
import sys; sys.argv0=sys.argv[:]; from h import App; import ui20
from ui20 import N,L,X,REC,ST
GAP=r"""()=>{const O=[],tp=sheets.length?sheets[sheets.length-1].el:document.body,R=e=>e.getBoundingClientRect(),W=innerWidth,H=innerHeight;
const vis=e=>{const r=R(e);if(r.width<12||r.height<12||r.bottom<0||r.top>H||r.right<0||r.left>W)return 0;for(let x=e;x&&x!==document.body;x=x.parentElement){const c=getComputedStyle(x);if(c.visibility==='hidden'||c.display==='none'||+c.opacity<.05)return 0}return 1};
const mo=document.querySelector('.mo'),pt=document.querySelector('.pty'),root=sheets.length?tp:mo||pt||document.querySelector('.page.on')||document.body;
/* 立體底邊：陰影裡沒有模糊、往下的那一條 */const lip=e=>{const s=getComputedStyle(e).boxShadow;let m=0;for(const p of s.split(/,(?![^(]*\))/)){if(/inset/.test(p))continue;const n=[...p.replace(/rgba?\([^)]*\)|color\([^)]*\)/g,'').matchAll(/-?[\d.]+px/g)].map(x=>parseFloat(x[0]));if(n.length>=3&&n[2]<=.6)m=Math.max(m,n[1])}return m};
const nm=e=>{const t=(e.innerText||e.getAttribute('aria-label')||'').trim().replace(/\s+/g,' ').slice(0,12);return (typeof e.className==='string'?e.className.split(' ').slice(0,2).join('.'):e.tagName)+'「'+t+'」'};
const scr=x=>{let y=x.parentElement;while(y&&y!==root){if(/auto|scroll/.test(getComputedStyle(y).overflowY+getComputedStyle(y).overflowX))return y;y=y.parentElement}return null};
const solid=e=>{const c=getComputedStyle(e);return c.backgroundImage!=='none'||!/rgba\(0, 0, 0, 0\)|transparent/.test(c.backgroundColor)||parseFloat(c.borderTopWidth)>0&&!/rgba\(0, 0, 0, 0\)/.test(c.borderTopColor)};
let K=[...root.querySelectorAll('button,.btn,.seg,select,input:not([type=range]):not([type=checkbox]):not([type=color]):not([type=file]),textarea')].filter(e=>vis(e)&&solid(e)&&!(e.closest('.seg')&&!e.matches('.seg'))&&!e.closest('.rcL,.pcs,.mjH,.mt,.moIt,.kb,#tabbar,.tabbar,.setC>.setR,.lbM'));K=K.filter(e=>!K.some(f=>f!==e&&f.contains(e))).slice(0,170);const Q=K.map(e=>[e,R(e),lip(e),scr(e)]);
for(const [a,p,la,sa] of Q)for(const [b,q,lb,sb] of Q){if(a===b||sa!==sb)continue;const ox=Math.min(p.right,q.right)-Math.max(p.left,q.left),oy=Math.min(p.bottom,q.bottom)-Math.max(p.top,q.top);
 if(ox>.25*Math.min(p.width,q.width)){const g=q.top-p.bottom,v=g-la;if(g>-6&&g<30&&v<__MIN)O.push('上下 '+v.toFixed(1)+' '+nm(a)+' ↓ '+nm(b))}
 else if(oy>.4*Math.min(p.height,q.height)){const g=q.left-p.right;if(g>-4&&g<20&&g<4.5)O.push('左右 '+g.toFixed(1)+' '+nm(a)+' → '+nm(b))}}
/* v3.45：上下相鄰的兄弟元素（卡片、提示框、按鈕排…）也要有空隙 */
{const bl=[...root.querySelectorAll('.card,.callout,.row2,.btn.block,.seg,.setC,.btnCol,.sec,.info,.rec,details,textarea,.btn')].filter(e=>vis(e)&&!e.closest('.rcL,.kb,#tabbar,.tabbar,.moIt'));const lp=e=>Math.max(lip(e),...(e.matches('.row2,.btnCol')?[...e.children].map(lip):[0]));for(const e of bl){let n=e.nextElementSibling;while(n&&(!R(n).height||getComputedStyle(n).position==='absolute'))n=n.nextElementSibling;if(!n||!vis(n))continue;const p=R(e),q=R(n);if(Math.min(p.right,q.right)-Math.max(p.left,q.left)<20)continue;const so=x=>solid(x)||x.matches('.row2,.btnCol');if(!so(e)||!so(n))continue;const v=q.top-p.bottom-lp(e);if(q.top>p.top+4&&v<__MIN)O.push('卡片 '+v.toFixed(1)+' '+nm(e)+' ↓ '+nm(n))}}
/* v3.45：按鈕、牌超出畫面又不能左右捲 */
for(const e of root.querySelectorAll('button,.btn,.mt,.pc,input,select')){const r=R(e);if(r.width<12||r.height<12||r.top>H||r.bottom<0||!vis(e)&&r.left<W)continue;if(r.right<=W+2&&r.left>=-2)continue;let y=e.parentElement,sc=0;while(y&&y!==document.body){const c=getComputedStyle(y);if(/auto|scroll/.test(c.overflowX)&&y.scrollWidth>y.clientWidth+1||c.position==='fixed'&&c.transform!=='none'||c.visibility==='hidden'||c.display==='none'){sc=1;break}y=y.parentElement}if(!sc)O.push('出界 '+Math.round(r.left)+'～'+Math.round(r.right)+' '+nm(e)+' 在 '+(e.parentElement.className||''))}
/* v3.45：整句話被擠成直的（一行兩三個字） */
{const w=document.createTreeWalker(root,4);let n;while(n=w.nextNode()){const t=n.data.trim(),e=n.parentElement;if(t.length<7||!e||!vis(e))continue;const g=document.createRange();g.selectNodeContents(n);const q=g.getClientRects(),r=g.getBoundingClientRect(),f=parseFloat(getComputedStyle(e).fontSize);if(q.length>=4&&r.width<f*3.4&&!/vertical/.test(getComputedStyle(e).writingMode))O.push('直字 '+t.slice(0,14)+' 在 '+(e.className||e.tagName))}}
/* 外框（頭像的光圈）超出捲動區被切掉 */const ring=e=>{const s=getComputedStyle(e).boxShadow;let m=0;for(const p of s.split(/,(?![^(]*\))/)){if(/inset/.test(p))continue;const n=[...p.replace(/rgba?\([^)]*\)|color\([^)]*\)/g,'').matchAll(/-?[\d.]+px/g)].map(x=>parseFloat(x[0]));if(n.length>=4&&n[0]===0&&n[1]===0&&n[2]<=.6)m=Math.max(m,n[3])}return m};
for(const e of root.querySelectorAll('.lbA,.avI,.pfA,[class*=av],[class*=Av],.hbF,.foA,img,button')){if(!vis(e))continue;const q=ring(e);if(q<1)continue;const r=R(e);let y=e.parentElement;while(y&&y!==root.parentElement){const c=getComputedStyle(y);if(c.overflowX!=='visible'){const b=R(y);if(r.right<=b.right+3&&r.right+q>b.right+.6||r.left>=b.left-3&&r.left-q<b.left-.6)O.push('裁切 '+q+' '+nm(e)+' 在 '+(y.className||y.tagName));break}y=y.parentElement}}
return [...new Set(O)].slice(0,14)}"""
FAKE="""()=>{LB.up=async()=>{LB.on=true;LB.sv=1;LB.me='ME'};LB.live=()=>true;LB.tx=async()=>'{}';S.lbOk=3;window.__s=[];window.Room=(code,h)=>{const R={code,up:true,send(o){return Promise.resolve(true)},close(){}};setTimeout(()=>h.up(true),30);return R}}"""
EXTRA=[('room_go',"NET.lobby('go');await sleep(200);[...document.querySelectorAll('[data-a=host]')].pop().click()",1500),('room_b2',"NET.leave();NET.lobby('b2');await sleep(200);[...document.querySelectorAll('[data-a=host]')].pop().click()",1500),('room_pub',"(()=>{const b=[...document.querySelectorAll('[data-rmv] [data-v=\"1\"],[data-rmv] button:last-child')].pop();if(b)b.click()})()",700,2),
 ('mo_room0',"NET.leave();MN.lobby({map:'tw',lap:20,dice:2,veh:'car',...(S.moO||{})})",900),('mo_room',"MN.link('1M963R',true);MN.S=[{u:myUid(),n:nick(),c:'hong',v:'dino'},null,null,null];await sleep(300);MN.up=true;MN.lob()",900,2),('mo_pub',"(()=>{const b=[...document.querySelectorAll('[data-rmv] [data-v=\"1\"],[data-rmv] button:last-child')].pop();if(b)b.click()})()",700,2),('pkb',"MN.leave&&MN.leave();sheets.slice().forEach(s=>s.close());PKB.sheet()",500)]
PLX="setGame('go');showTab('Play');await sleep(350);sheets.slice().forEach(x=>x.close());const q=PL.fresh('go',{init:{n:9,komi:7.5},lv:2,me:0});const M='E5 C5 E3 G5 E7 C3 C7 G3 G7 D4 F4 D6 F6 B5'.split(' ');for(const m of M)St.play(q.s,m);for(let i=0;i<26;i++){const G=St.pos(q.s),L=[];G.pts.forEach(p=>{if(G.legal(p,G.M[1]))L.push(G.name(p))});const m=L.find(x=>St.legal(q.s,x));if(m)St.play(q.s,m)}S.live=true;PL.kick=()=>{};PL.start(q);const Q=PL.cur(),i=Q.s.i,ls=['A1','B1'].map((m,j)=>({mv:m,win:.015,sc:-20,label:'2%',pv:[m],v:9}));Q.an[i]={turn:St.turn(Q.s),win:St.turn(Q.s)?.985:.015,score:-20,label:'白領先約 20 目',list:ls,own:null,sims:9,n:9,life:[]};Q.J[i-2]=Q.J[i-1]={c:'#c0392b',i:'❌',n:'大失誤',d:.4,best:'E5',bt:'E5',why:'被吃掉四子',mv:'A1'};Q.ng=0;PL.panels();"
PLAY=[('mj_ed0',"mjEdit(null,{onOk(){}})",700),('mj_ed',"sheets.slice().forEach(x=>x.close());mjEdit({hand:MJ.parse('123456789萬12345筒'),melds:[]},{note:'排出一副 17 張的手牌，AI 會自動算出正解。',onOk(){}})",700),('pl_bad',PLX,700),('pl_rec',PLX+"Q.rec=true;PL.tools();PL.panels();",600),('pl_open',PLX+"Q.rec=true;Q.open=1;PL.panels();",600),('pl_end',PLX+"Q.done={w:1,r:'白方中押勝'};PL.tools();PL.panels();",600),('pl_two',PLX+"Q.me=2;PL.tools();PL.panels();",500)]+[('pl_'+g,"setGame('%s');showTab('Play');await sleep(300);sheets.slice().forEach(x=>x.close());S.live=true;PL.start(PL.fresh('%s',{init:{},lv:1,me:0}));"%(g,g),2500) for g in ('xq','chess','sg','ot','wz','ck','dk')]+[
 ('pz_ok',"setGame('go');showTab('Pz');await sleep(500);[...document.querySelectorAll('#pgPz [data-pz],#pgPz .pzC,#pgPz .pl')][0]?.click();await sleep(700);PZ.fin&&PZ.cur&&PZ.fin(true)",900),('an_go',"setGame('go');AN.load(St.clone(PL.cur().s),'對局檢討',true,null)",2500),('lic',"LIC.open()",400),('lic2',"LIC.item(LIC.L[0][2][0])",400)]
if __name__=='__main__':
    A=sys.argv0[1:]; SZ=[tuple(map(int,x.split('x'))) for x in (A[0] if A else '356x732').split(',')]; only=A[1].split(',') if len(A)>1 else None; tot=0; P=None; MIN=6; S={}
    for W,H in SZ:
        a=App(W,H,scale=1,p=P); P=a.p; a.ev("S.sound=false;S.voice=false;S.lbOk=1;S.nick='超級無敵棋王小明明';S.t3d=false;0"); a.ev("async()=>{"+REC+"}"); a.ev("async()=>{"+ST+"}"); a.ev("m=>{window.__MIN=m}",MIN); fk=0
        for t in N+L+PLAY+EXTRA:
            n,j,w=t[:3]; m=t[3] if len(t)>3 else 0
            if only and not any(n.startswith(o) for o in only): continue
            if t in EXTRA and not fk: a.ev(FAKE); fk=1; a.ev("()=>{try{MO.close()}catch(e){}try{PT.el&&PT.close()}catch(e){}showTab('Home')}")
            try: a.ev("async()=>{"+("" if m==2 else X)+j+"}")
            except Exception as e: print('✗',n,str(e)[:140])
            a.wait(w); r=a.ev(GAP)
            if m!=2:
                for k in range(1,9):
                    e=a.ev("k=>{const s=sheets.length?sheets[sheets.length-1].body:document.querySelector('.page.on .pgBody');if(!s)return true;s.scrollTop=k*520;return s.scrollTop+s.clientHeight>=s.scrollHeight-2}",k); a.wait(120); r+=[x for x in a.ev(GAP) if x not in r]
                    if e: break
            r=[x for x in r if x not in S.get(n,())]; S.setdefault(n,set()).update(r)
            if r: tot+=len(r); print(f'{W}x{H} {n}',flush=True); [print('    ',x) for x in r]
        a.b.close()
    print('總共',tot)
