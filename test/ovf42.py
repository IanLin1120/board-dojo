"""把字變寬（有些手機的系統字型比較寬），看每一顆按鈕裡的字和圖示有沒有跑出按鈕。ovf42.py [寬x高,…] [畫面,…] [字距 em]"""
import sys; sys.argv0=sys.argv[:]; from h import App; import ui20
from ui20 import N,L,X,REC,ST
from gap26 import FAKE,EXTRA
OV=r"""()=>{const O=[],R=e=>e.getBoundingClientRect(),W=innerWidth,H=innerHeight,tp=sheets.length?sheets[sheets.length-1].el:document.body,root=sheets.length?tp:document.querySelector('.mo,.pty,#nr42')||document.querySelector('.page.on')||document.body;
const vis=e=>{const r=R(e);if(r.width<12||r.height<12||r.bottom<0||r.top>H||r.right<0||r.left>W)return 0;for(let x=e;x&&x!==document.body;x=x.parentElement){const c=getComputedStyle(x);if(c.visibility==='hidden'||c.display==='none'||+c.opacity<.05)return 0}return 1};
const nm=e=>((typeof e.className==='string'?e.className.split(' ').slice(0,2).join('.'):e.tagName)+' 在 '+((e.parentElement||{}).className||'?')+'「'+(e.innerText||'').trim().replace(/\s+/g,' ').slice(0,18)+'」');
for(const b of root.querySelectorAll('button,.btn,a.btn')){if(b.closest('.pcs,.mjH,.moIt,.mt,canvas')||!vis(b))continue;const r=R(b);let l=1e9,q=-1e9,t=1e9,d=-1e9;const w=document.createTreeWalker(b,NodeFilter.SHOW_TEXT);while(w.nextNode()){const n=w.currentNode;if(!n.textContent.trim())continue;const p=n.parentElement,c=getComputedStyle(p);if(c.position==='absolute'||c.overflow!=='visible'&&c.textOverflow==='ellipsis')continue;const g=document.createRange();g.selectNodeContents(n);for(const z of g.getClientRects())if(z.width>1){l=Math.min(l,z.left);q=Math.max(q,z.right);t=Math.min(t,z.top);d=Math.max(d,z.bottom)}}
for(const s of b.querySelectorAll('svg.ik')){const z=R(s);if(z.width<2||getComputedStyle(s.parentElement).position==='absolute')continue;l=Math.min(l,z.left);q=Math.max(q,z.right)}
if(l>1e8)continue;const x=Math.max(r.left-l,q-r.right),y=d-r.bottom;if(x>(b.matches('.lbMn,.lbO,.lk')?1:-.5))O.push('左右 '+x.toFixed(1)+' '+nm(b));else if(y>1)O.push('下面 '+y.toFixed(1)+' '+nm(b))}
return [...new Set(O)].slice(0,16)}"""
if __name__=='__main__':
    A=sys.argv0[1:]; SZ=[tuple(map(int,x.split('x'))) for x in (A[0] if A else '412x892').split(',')]; only=A[1].split(',') if len(A)>1 and A[1] else None; LS=A[2] if len(A)>2 else '.15'; tot=0; P=None; S={}
    for W,H in SZ:
        a=App(W,H,scale=1,p=P); P=a.p; a.ev("S.sound=false;S.voice=false;S.lbOk=3;S.nick='超級無敵棋王小明明';S.t3d=false;0"); a.ev("async()=>{"+REC+"}"); a.ev("async()=>{"+ST+"}"); a.ev("s=>{const e=document.createElement('style');e.textContent='body *{letter-spacing:'+s+'em!important}';document.head.append(e)}",LS); fk=0
        for t in N+L+EXTRA:
            n,j,w=t[:3]; m=t[3] if len(t)>3 else 0
            if only and not any(n.startswith(o) for o in only): continue
            if t in EXTRA and not fk: a.ev(FAKE); fk=1; a.ev("()=>{try{MO.close()}catch(e){}try{PT.el&&PT.close()}catch(e){}showTab('Home')}")
            try: a.ev("async()=>{"+("" if m==2 else X)+j+"}")
            except Exception as e: print('✗',n,str(e)[:140])
            a.wait(w); r=a.ev(OV)
            if m!=2:
                for k in range(1,9):
                    e=a.ev("k=>{const s=sheets.length?sheets[sheets.length-1].body:document.querySelector('.page.on .pgBody');if(!s)return true;s.scrollTop=k*520;return s.scrollTop+s.clientHeight>=s.scrollHeight-2}",k); a.wait(120); r+=[x for x in a.ev(OV) if x not in r]
                    if e: break
            r=[x for x in r if x not in S.get(n,())]; S.setdefault(n,set()).update(r)
            if r: tot+=len(r); print(f'{W}x{H} {n}',flush=True); [print('    ',x) for x in r]
        a.b.close()
    print('總共',tot)
