"""小遊戲 3D：自動玩完每一種（用虛擬時鐘，一格一格推進），確認手指點的位置有對到題目、分數拿得到高分，並在關鍵時刻拍照。
mgplay.py [代號,…] [l=橫式] [種子] [時間 .18 白天、.75 晚上]。真正的觸控事件送到畫布，不是直接改分數"""
import sys
from vt import VA, sheet; from hud import MK
ks=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1]!='all' else 'tw,tpe,jp,kr,cn,eu,us,sea,af,au,vc,dg,gx,ck'.split(','); land=len(sys.argv)>2 and sys.argv[2]=='l'; sd=int(sys.argv[3]) if len(sys.argv)>3 else 777; W,H=(732,356) if land else (356,732)
a=VA(W,H,scale=1.5); a.ev("S.voice=false;S.sound=false;0"); a.ev(MK,['tw',float(sys.argv[4]) if len(sys.argv)>4 else .18,'']); a.wait(3500); a.on()
a.ev("""()=>{const V3=THREE.Vector3;let dn=false,cool=0,mem={};const PE=(t,p)=>{const cv=document.querySelector('.mgC canvas'),r=cv.getBoundingClientRect();cv.dispatchEvent(new PointerEvent(t,{pointerId:1,bubbles:true,cancelable:true,clientX:r.left+p[0],clientY:r.top+p[1]}))};
window.__auto=k=>{const M=MG.cur;if(!M||!M.A.live)return 0;const A=M.A,X=M.X,v=M.G.v(),mid=[X.W*.5,X.H*.6],P=(x,y,z)=>X.prj(new V3(x,y,z)),tap=p=>{PE('pointerdown',p);PE('pointerup',p);cool=6;return 1},L=[A.W,A.H],sc=.0125;if(cool>0){cool--;return 0}
 if(k==='tw')return v.lkP&&!v.ring&&!v.lkP.got?tap(mid):0;
 if(k==='tpe'){const q=v.C[v.i];if(!v.on&&!q.done&&!v.wait&&!dn){PE('pointerdown',mid);dn=true}else if(dn&&q.goal-q.lv<.012){PE('pointerup',mid);dn=false;return 1}return 0}
 if(k==='jp'){if(v.sw)return 0;let b=null;for(const f of v.F)if(!f.got&&f.x>.08&&f.x<.92&&f.y>.08&&f.y<.92){const n=v.F.filter(g=>!g.got&&Math.hypot((g.x-f.x)*L[0],(g.y-f.y)*L[1])<Math.min(...L)*.12).reduce((s,g)=>s+[10,15,21][g.k],0);if(!b||n>b[0])b=[n,f]}return b?tap(P(b[1].x*L[0]/100-L[0]/200,.05,b[1].y*L[1]/100-L[1]/200)):0}
 if(k==='kr'){const go=v.st===0;if(go&&!dn){PE('pointerdown',mid);dn=true}else if(!go&&dn){PE('pointerup',mid);dn=false}return v.st===2?2:0}
 if(k==='cn'){if(v.pv>0||v.op.length>1)return 0;const D=v.D,R=v.gd(),i=v.op.length?D.findIndex(d=>d.k===v.op[0].k&&d!==v.op[0]):D.findIndex(d=>!d.ok);if(i<0)return 0;const r=R[i];tap(P((r[0]+r[2]/2-L[0]/2)*sc,(L[1]/2-r[1]-r[3]/2)*sc,.1));cool=12;return 1}
 if(k==='eu'){if(v.sh||!v.n){mem.d=0;return 0}const [rx,ry]=v.aim(),G=(x,y)=>P(x*2.9,Math.max(.1,y*2.05),-4.6);if(!mem.d){const b=P(0,.22,2.5);if(Math.abs(v.kx-rx)<.52&&(mem.w=(mem.w||0)+1)<90)return 0;mem.w=0;mem.s=b;PE('pointerdown',b);mem.d=1;return 0}const e=G(rx,ry),n=6;PE('pointermove',[mem.s[0]+(e[0]-mem.s[0])*mem.d/n,mem.s[1]+(e[1]-mem.s[1])*mem.d/n]);if(mem.d++>=n){PE('pointerup',e);mem.d=0;cool=4;return 1}return 0}
 if(k==='us')return !v.hit&&v.a>.95&&v.a<1.08&&v.i<v.N?tap(mid):0;
 if(k==='sea'){let t=null;for(const f of v.F)if(f.k!==5&&f.y<.86&&(!t||f.y>t.y))t=f;let x=t?t.x:.5;for(const f of v.F)if(f.k===5&&f.y>.5&&f.y<.9&&Math.abs(f.x-x)<.18)x=f.x+(f.x>.5?-.24:.24);const p=P((x-.5)*4.3,1,0);if(!dn){PE('pointerdown',p);dn=true}else PE('pointermove',p);return 0}
 if(k==='af'){let b=v.lk&&!v.lk.got?v.lk:null;if(!b)for(const a of v.L)if(!a.got&&a.x>.08&&a.x<.92&&(!b||Math.abs(a.x-.5)<Math.abs(b.x-.5)))b=a;if(!b)return 0;const p=P((b.x-.5)*6.6,.55,-4.1+b.z*4.6);p[1]+=Math.min(54,X.H*.09);if(!dn){PE('pointerdown',p);dn=true}else PE('pointermove',p);return v.fl>.8?1:0}
 if(k==='dg'){if(mem.L&&mem.L.length){const i=mem.L[0],[x,y]=v.at(i),z=5/(.97*Math.min(...L)),p=P((x-L[0]/2)*z,.33*.9*5/6,(y-L[1]/2)*z);if(!mem.d){PE('pointerdown',p);mem.d=1}else PE('pointermove',p);mem.L.shift();if(!mem.L.length){PE('pointerup',p);mem.d=0;cool=9;return 1}return 0}
  if(v.B.some((b,i)=>Math.abs(b.fy-(i/6|0))>.05))return 0;let best=[];const nb=i=>{const r=i/6|0,q=i%6,R=[];for(let y=-1;y<2;y++)for(let x=-1;x<2;x++)if((x||y)&&r+y>=0&&r+y<6&&q+x>=0&&q+x<6)R.push(i+y*6+x);return R};let cnt=0;const go=(p)=>{if(p.length>best.length)best=p.slice();if(cnt++>4000||p.length>=8)return;for(const j of nb(p[p.length-1]))if(!p.includes(j)&&v.B[j].k===v.B[p[0]].k)go([...p,j])};for(let i=0;i<36;i++){cnt=0;go([i])}mem.L=best;cool=6;return 0}
 if(k==='gx'){if(v.win)return 0;const q=v.q;let m=q.M.find(z=>!z.d&&z.t!==z.a);if(!m)return 0;const [x,y]=v.at(m.x,m.y),z=6/(.98*Math.min(...L));tap(P((x-L[0]/2)*z,.3,(y-L[1]/2)*z));cool=11;return 1}
 if(k==='ck'){const z=.0125,W=L[0]*z,H=L[1]*z,Q=a=>P((a.x-.5)*W,(1-a.y)*H,0);if(mem.d){PE('pointermove',mem.e[mem.d-1]);if(++mem.d>mem.e.length){PE('pointerup',mem.e[mem.e.length-1]);mem.d=0;cool=5;return 1}return 0}const C=v.L.filter(a=>!a.got&&a.k!==9&&a.y<.86&&a.y>.05&&a.x>.03&&a.x<.97&&!v.L.some(b=>b.k===9&&!b.got&&Math.hypot((a.x-b.x)*L[0],(a.y-b.y)*L[1])<L[0]*.2)).sort((a,b)=>a.x-b.x);if(!C.length||v.st>0)return 0;const a=C[0],p=Q(a);p[1]-=0;PE('pointerdown',[p[0]-34,p[1]+14]);mem.e=[[p[0]+2,p[1]+1],[p[0]+36,p[1]-12]];mem.d=1;return 0}
 if(k==='au'){const bad=l=>v.F.some(f=>f.k&&f.l===l&&f.z>.45&&f.z<.96),C=v.F.filter(f=>!f.k&&f.z>.35&&f.z<.92).sort((p,q)=>q.z-p.z)[0];let to=C&&!bad(C.l)?C.l:v.ln;if(bad(to))to=[1,0,2].find(l=>!bad(l));if(to==null||to===v.ln)return 0;tap([to>v.ln?X.W*.8:X.W*.2,X.H*.6]);cool=4;return 1}
 if(k==='vc'){if(v.st!=='in')return 0;const r=v.gd()[v.sq[v.at]];tap(P((r[0]+r[2]/2-L[0]/2)*sc,.15,(r[1]+r[2]/2-L[1]/2)*sc));cool=9;return 1}return 0};window.__rst=()=>{dn=false;cool=0;mem={}};
window.__run=async(k,n)=>{let hit=0;for(let i=0;i<n;i++){await __T.step(33,1);const r=__auto(k);if(r)hit=r;if(window.__s!=null)break}return hit}}""")
F=[]
def snap(n): a.ev("(()=>{const X=MG.cur.X;X.R.shadowMap.needsUpdate=true;__T.r0(X.s,X.cam);return 1})()"); a.pg.screenshot(path=f'/tmp/s_{n}.png'); F.append(f'/tmp/s_{n}.png')
for k in ks:
    a.ev("([k,s])=>{const g=MO.g;g.o.map=k;g.T=MOD.board(k).map((t,i)=>({...t,i}));window.__s=null;__rst();window.__s=null;MG.run(k,s,g.P.map((q,i)=>({q,me:i===0,v:i?MG.ai(k,2):null}))).then(x=>window.__s=x);0}",[k,sd]); n=0; T=0; en=0
    for j in range(400):
        h=a.pg.evaluate("([k,n])=>__run(k,n)",[k,4]); T+=4*.033
        if a.ev("__s")!=None: break
        if not en and a.ev("!!(MG.cur&&MG.cur.A.end)"): en=1; snap(f'mp_{k}_e')
        if n<(2 if k in('tw','jp') else 4) and (h and T>3.4+n*4.2 or T>3.4+n*4.2+(3.5 if k!='kr' else 6)): a.pg.evaluate("([k,n])=>__run(k,n)",[k,7 if k not in('cn','vc') else 4]); snap(f'mp_{k}_{n}'); n+=1
    print(k,'分數、秒',a.ev("MG.dec(__s)"),'3D',a.ev("!!MG.cur.X"),'秒',round(T,1),flush=True)
    a.step(600)
print('退回平面',a.ev('MG.e3||0'),[e[:300] for e in a.err if 'GL Driver' not in e][:5]); a.close(); sheet(F,'/tmp/s_mp.jpg',8 if not land else 4,240 if not land else 420)
