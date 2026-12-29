"""直式牌桌：桌上的牌、左右兩家的牌、名牌三者不能互相重疊，也不貼桌邊。lay45.py [遊戲,…] [寬x高] [字距]"""
import sys; from h import App
COL=r"""()=>{const Z=T3.R,O=[],v=new THREE.Vector3(),L=Z.items.map(i=>({i})).filter(o=>!o.i.up);const hw={mj:[.15,.2],pk:[.25,.355],un:[.25,.355],xq:[.18,.18],pj:[.17,.425]};
for(const o of L){const M=T3.mat({...o.i,n:0},1),[w,h]=hw[o.i.t];o.q=[[-w,-h],[w,-h],[w,h],[-w,h]].map(([a,b])=>{v.set(a,b,0).applyMatrix4(M);return[v.x,v.z]})}
const ax=(A,B)=>{for(const P of[A,B])for(let i=0;i<4;i++){const a=P[i],b=P[(i+1)%4],nx=b[1]-a[1],nz=a[0]-b[0],l=Math.hypot(nx,nz)||1,f=q=>q.map(p=>(p[0]*nx+p[1]*nz)/l),x=f(A),y=f(B);if(Math.max(...x)<Math.min(...y)+.02||Math.max(...y)<Math.min(...x)+.02)return false}return true};
const g=i=>i.g!=null?i.g:(i.p||0)+(i.k<0?'b':'f');const D={};for(let a=0;a<L.length;a++)for(let b=a+1;b<L.length;b++){const x=g(L[a].i),y=g(L[b].i);if(x===y)continue;if(ax(L[a].q,L[b].q)){const k=[x,y].sort().join('×');D[k]=(D[k]||0)+1}}
const W=Z.h.clientWidth,H=Z.h.clientHeight,sp=q=>q.map(([x,z])=>{v.set(x,.02,z).project(Z.cam);return[(v.x+1)/2*W,(1-v.y)/2*H]});const lb=[...Z.h.querySelectorAll('.t3L')].filter(e=>e.offsetWidth).map(e=>({s:e.dataset.seat,l:e.offsetLeft-e.offsetWidth/2,r:e.offsetLeft+e.offsetWidth/2,t:e.offsetTop-e.offsetHeight/2,b:e.offsetTop+e.offsetHeight/2}));const LH={};for(const o of L){const q=sp(o.q),l=Math.min(...q.map(p=>p[0])),r=Math.max(...q.map(p=>p[0])),t=Math.min(...q.map(p=>p[1])),b=Math.max(...q.map(p=>p[1]));for(const e of lb){const w=Math.min(r,e.r)-Math.max(l,e.l),h=Math.min(b,e.b)-Math.max(t,e.t);if(w>2&&h>2){const k='名牌'+e.s+'×'+g(o.i);LH[k]=Math.max(LH[k]||0,Math.round(Math.min(w,h)))}}}
let ex=0,ez=0;for(const o of L)for(const[x,z]of o.q){ex=Math.max(ex,Math.abs(x));ez=Math.max(ez,Math.abs(z))}return{hit:D,lab:LH,x:+ex.toFixed(2),z:+ez.toFixed(2),zo:+T3.zo.toFixed(2),n:L.length}}"""
FF="const f1=(c)=>{const T=TB[PT.k],g=PT.H.g,R=Math.random;for(let i=0;i<2500;i++){if(T.end(g))return c(T.view(g,0),g,i,1)?(PT.reset(),PT.set(T.view(g,0)),PT.hold=0,2):0;const L=T.need(g);if(!L.length){T.step(g,R);continue}if(L.includes(0)&&c(T.view(g,0),g,i,0)){PT.reset();PT.set(T.view(g,0));PT.hold=0;return 1}T.act(g,L[0],T.ai(g,L[0],PT.fz||2,R,20),R)}return 0},fw=(c,N)=>{for(let n=0;n<(N||80);n++){const r=f1(c);if(r)return r;PT.H.g=TB[PT.k].make(Math.random,PT.H.o||{})}return 0};"
ST=[('te','v=>v.brd&&v.brd.length>4||v.pub&&v.pub.length>4||v.b&&v.b.length>4','河牌'),('te','(v,g,i,e)=>e','結束'),
('b2','v=>v.last&&v.last.length>4','五張'),('b2','(v,g,i,e)=>e','結束'),
('dz','v=>v.last&&v.last.length>4&&v.last.length<9','順子'),('dz','v=>v.last&&v.last.length>9','十張以上'),('dz','(v,g,i,e)=>e','結束'),('dz','(v,g,i,e)=>e&&v.last&&v.last.length>4','結束多張'),
('s7','(v,g,i)=>i>30','中局'),('s7','(v,g,i,e)=>e','結束'),('bj','(v,g,i)=>v.phase!=="bet"&&v.hands[0].length>3','要很多張'),('bj','(v,g,i,e)=>e','結束'),
('n9','(v,g,i)=>i>25','中局'),('n9','(v,g,i,e)=>e','結束'),('om','(v,g,i)=>i>6','中局'),('om','(v,g,i,e)=>e','結束'),
('lb','v=>v.last&&v.last.n>3','四張'),('lb','(v,g,i,e)=>e','結束'),('hd','v=>v.fl.length>8','桌上九張'),('hd','v=>v.fl.length>5&&v.cap[1].length>8','中局'),('hd','(v,g,i,e)=>e','結束'),
('br','v=>v.dh&&v.tr&&v.tr.length>2&&v.dum===2','夢家對面'),('br','v=>v.dh&&v.tr&&v.tr.length>2&&v.dum===1','夢家右邊'),('br','(v,g,i,e)=>e','結束'),('ts','(v,g,i,e)=>e','結束'),('un','(v,g,i)=>i>10','中局'),('un','(v,g,i,e)=>e','結束'),('ht','(v,g,i)=>i>10','中局'),('pj','(v,g,i,e)=>e','結束')]
only=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1] else None; W,H=map(int,(sys.argv[2] if len(sys.argv)>2 else '356x732').split('x')); EM=sys.argv[3] if len(sys.argv)>3 else '.1'
a=App(W,H,scale=1); a.ev("()=>{S.sound=false;S.voice=false;S.nick='汐汐';S.oriT={};S.ori='p';1}"); bad=0; cur=None
a.ev("x=>{const s=document.createElement('style');s.textContent=`*{letter-spacing:${x}em!important}`;document.head.append(s)}",EM)
def ok(n,c,x=''):
    global bad; bad+=not c; print('✅' if c else '❌',n,x if not c else '',flush=True)
r=a.ev("""()=>{const O=[];for(let n=1;n<=20;n++){const K=T3.pack(n,{z0:.6,z1:3.94,mx:n<3?2.5:2.1,one:5,ov:n>8?.92:1.05});const X=Math.max(...K.A.map(p=>Math.abs(p[0])+.25*K.s)),a=Math.min(...K.A.map(p=>p[1]-.355*K.s)),b=Math.max(...K.A.map(p=>p[1]+.355*K.s));if(K.A.length!==n||X>2.2||a<.58||b>3.96||(n<=5&&K.r!==1)||(n>5&&K.r<2)||K.s<1.1)O.push([n,K.r,K.s,X,a,b])}return O}"""); ok('1～20 張自動分排：五張以內一排、更多分兩三排、不出界',not r,r)
for k,c,n in ST:
    if only and k not in only: continue
    if cur!=k:
        a.ev("()=>{try{PT.el&&PT.close()}catch(e){}1}"); a.wait(300); a.ev("async k=>{await PT.open(k,{o:{},lv:2});return 1}",k); a.wait(3500 if cur is None else 2000); cur=k
    a.ev("()=>{PT.tok+=9;PT.H.g=TB[PT.k].make(Math.random,PT.H.o||{});1}"); a.ev("async()=>{"+FF+f"return fw({c})"+"}"); a.wait(1500); m=a.ev(COL)
    hit={q:v for q,v in m['hit'].items() if not (k=='om' and q=='0b×0f')}; ok(f'{k} {n}',not hit and not m['lab'] and m['x']<=2.42,m)
e=[x for x in a.err if 'GL' not in x and 'Canvas2D' not in x]; ok('沒有錯誤',not e,e[:3]); print('總共',bad,'個問題'); a.close()
