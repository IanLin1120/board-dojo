"""每個畫面、每個視窗：同一組按鈕要同高、同寬、同一條線；疊在一起的要同寬。eq28.py [寬x高,…] [畫面,…]"""
import sys; sys.argv0=sys.argv[:]; import json
from h import App; import ui20
from ui20 import N,L,X,REC,ST
from gap26 import FAKE,EXTRA
EQ=r"""()=>{const O=[],R=e=>e.getBoundingClientRect(),W=innerWidth,H=innerHeight,top=sheets.length?sheets[sheets.length-1].el:null,mo=document.querySelector('.mo'),pt=document.querySelector('.pty'),dl=[...document.querySelectorAll('.dlg,.askB,.ask')].pop(),root=dl||document.querySelector('.ptE')||document.querySelector('.moEnd')||top||mo||pt||document.querySelector('.page.on')||document.body;
const vis=e=>{const r=R(e);if(r.width<12||r.height<12||r.bottom<0||r.top>H||r.right<0||r.left>W)return 0;for(let x=e;x&&x!==document.body;x=x.parentElement){const c=getComputedStyle(x);if(c.visibility==='hidden'||c.display==='none'||+c.opacity<.05)return 0}return 1};
const nm=e=>{const t=(e.innerText||e.getAttribute('aria-label')||'').trim().replace(/\s+/g,' ').slice(0,12);return (typeof e.className==='string'?e.className.split(' ').slice(0,3).join('.'):e.tagName)+'「'+t+'」'};
const pn=e=>(typeof e.className==='string'&&e.className?'.'+e.className.split(' ').slice(0,3).join('.'):e.tagName);
const P=new Set([...root.querySelectorAll('button,.btn')].filter(vis).map(b=>b.parentElement));
for(const p of P){const B=[...p.children].filter(b=>b.matches('button,.btn')&&vis(b)&&getComputedStyle(b).position!=='absolute');if(B.length<2)continue;if(p.matches('.seg,.tabbar,#tabbar,.pcs,.kb,.mjH')||p.closest('.pcs'))continue;
 const hs=/auto|scroll/.test(getComputedStyle(p).overflowX);const rows=[];for(const b of B){const r=R(b);let q=rows.find(x=>{const t=x[0][1];return Math.min(t.bottom,r.bottom)-Math.max(t.top,r.top)>.45*Math.min(t.height,r.height)});if(!q)rows.push(q=[]);q.push([b,r])}
 for(const q of rows){if(q.length<2)continue;const f=k=>{const v=q.map(x=>x[1][k]);return Math.max(...v)-Math.min(...v)},d=[];if(f('height')>1.2)d.push('高差 '+f('height').toFixed(1));if(f('top')>1.2&&f('height')<=1.2)d.push('沒對齊 '+f('top').toFixed(1));if(f('width')>1.6&&!hs)d.push('寬差 '+f('width').toFixed(1));if(d.length)O.push(d.join('、')+' '+pn(p)+'：'+q.map(x=>nm(x[0])).slice(0,5).join(' '))}
 if(rows.length>1&&rows.every(q=>q.length===1)){const v=rows.map(q=>q[0][1].width),h=rows.map(q=>q[0][1].height);if(Math.max(...v)-Math.min(...v)>1.6)O.push('上下寬差 '+(Math.max(...v)-Math.min(...v)).toFixed(1)+' '+pn(p)+'：'+rows.map(q=>nm(q[0][0])).slice(0,4).join(' '));else if(Math.max(...h)-Math.min(...h)>1.6&&rows.every(q=>q[0][0].matches('.btn')))O.push('上下高差 '+(Math.max(...h)-Math.min(...h)).toFixed(1)+' '+pn(p)+'：'+rows.map(q=>nm(q[0][0])).slice(0,4).join(' '))}
 else if(rows.length>1){const h=rows.map(q=>q[0][1].height);if(Math.max(...h)-Math.min(...h)>1.6&&B.every(b=>b.matches('.btn')))O.push('各排高差 '+(Math.max(...h)-Math.min(...h)).toFixed(1)+' '+pn(p)+'：'+B.map(nm).slice(0,5).join(' '))}
 /* 有間距的外框裡又另外推開 */const c=getComputedStyle(p);if(/grid|flex/.test(c.display)&&parseFloat(c.rowGap)>0&&B.slice(1).some(b=>parseFloat(getComputedStyle(b).marginTop)>0&&parseFloat(getComputedStyle(b).marginTop)<20&&/block/.test(b.className)))O.push('多推了間距 '+pn(p)+'：'+B.map(nm).slice(0,4).join(' '))}
return [...new Set(O)].slice(0,14)}"""
if __name__=='__main__':
    A=sys.argv0[1:]; SZ=[tuple(map(int,x.split('x'))) for x in (A[0] if A else '356x732').split(',')]; only=A[1].split(',') if len(A)>1 else None; tot=0; P=None; S={}
    for W,H in SZ:
        a=App(W,H,scale=1,p=P); P=a.p; a.ev("S.sound=false;S.voice=false;S.lbOk=1;S.nick='超級無敵棋王小明明';S.t3d=false;0"); a.ev("async()=>{"+REC+"}"); a.ev("async()=>{"+ST+"}"); fk=0
        for t in N+L+EXTRA:
            n,j,w=t[:3]; m=t[3] if len(t)>3 else 0
            if only and not any(n.startswith(o) for o in only): continue
            if t in EXTRA and not fk: a.ev(FAKE); fk=1; a.ev("()=>{try{MO.close()}catch(e){}try{PT.el&&PT.close()}catch(e){}showTab('Home')}")
            try: a.ev("async()=>{"+("" if m==2 else X)+j+"}")
            except Exception as e: print('✗',n,str(e)[:140])
            a.wait(w); r=a.ev(EQ)
            if m!=2:
                for k in range(1,9):
                    e=a.ev("k=>{const s=sheets.length?sheets[sheets.length-1].body:document.querySelector('.page.on .pgBody');if(!s)return true;s.scrollTop=k*520;return s.scrollTop+s.clientHeight>=s.scrollHeight-2}",k); a.wait(120); r+=[x for x in a.ev(EQ) if x not in r]
                    if e: break
            r=[x for x in r if x not in S.setdefault('*',set())]; S['*'].update(r)
            if r: tot+=len(r); print(f'{W}x{H} {n}',flush=True); [print('    ',x) for x in r]
        a.b.close()
    print('總共',tot)
