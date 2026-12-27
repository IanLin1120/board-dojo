"""所有會出現牌面／棋面的小畫面：吃碰面板、打出提示、結算、推薦理由、聽牌、紀錄回放、暗棋吃掉的棋。
量：字有沒有置中、最小的字有多大。tile30.py [寬x高]"""
import sys; from h import App; from vt import sheet
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '412x892').split('x')); a=App(W,H,scale=2); F=[]
a.ev("S.voice=false;S.sound=false;S.nxSec='0';S.cast=['man','wu','ala','gin'];S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));if(innerWidth>innerHeight)S.oriAll=1;0")
op="""async k=>{sheets.slice().forEach(x=>x.close());PT.el&&PT.close();PT.open(k,{lv:2});await sleep(900);for(let i=0;i<4;i++){const b=[...document.querySelectorAll('.sheet button')].find(x=>/^(開始|知道了|開始玩)/.test(x.textContent.trim()));b&&b.click();await sleep(150)}for(let i=0;i<50&&!PT.v;i++)await sleep(100);await sleep(1000);PT.tok++;return 0}"""
Q=r"""()=>{const O=[],vis=e=>{const r=e.getBoundingClientRect();return r.width&&r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth&&getComputedStyle(e).visibility!=='hidden'};
document.querySelectorAll('.mt,.xc,.pc').forEach(e=>{if(!vis(e))return;const r=e.getBoundingClientRect(),s=e.querySelector('svg,img');if(s){const q=s.getBoundingClientRect(),dx=(q.left+q.right-r.left-r.right)/2,dy=(q.top+q.bottom-r.top-r.bottom)/2;if(Math.abs(dx)>1||Math.abs(dy)>r.height*.06)O.push(['偏',e.className,dx.toFixed(1),dy.toFixed(1),r.width|0])}O.push(['大小',e.className.split(' ').slice(0,2).join('.'),Math.round(r.width),Math.round(r.height)])});
const M={},B=[];O.forEach(o=>{if(o[0]==='偏')B.push(o.join(' '));else{const k=o[1]+' '+o[2]+'x'+o[3];M[k]=(M[k]||0)+1}});return [M,B.slice(0,4)]}"""
def cap(n):
    a.wait(900); f=f'/tmp/v28/t_{n}_{W}.png'; a.pg.screenshot(path=f); F.append(f); print(n,a.ev(Q),flush=True)
a.ev(op,'mj')
a.ev("()=>{const v=JSON.parse(JSON.stringify(PT.v)),k=v.hand[0];v.act=0;v.turn=3;v.phase='claim';v.last={p:3,k:5};v.disc[3].push(5);v.hand=[3,4,5,5,6,7,9,10,11,18,19,20,27,27,31,33];v.ask=[{a:'chi',k:3},{a:'chi',k:4},{a:'pon'}].map((x,i)=>x);window.__v=v;PT.v=v;try{PT.draw()}catch(e){return e.message}return JSON.stringify(PT.V.mj.toString().slice(0,60))}"); cap('claim')
a.ev("()=>{const v=PT.v;v.ask=null;v.phase='play';v.act=1;v.turn=0;v.hand=[3,4,5,5,6,7,9,10,11,18,19,20,27,27,31,33,2];v.drawn=2;PT.v=v;try{PT.draw();PT.mjRecs(v)}catch(e){return e.message}return 0}"); cap('recs')
a.ev(op,'mj'); a.ev("""()=>{const v=JSON.parse(JSON.stringify(PT.v));v.last=null;v.phase='end';v.ww=1;v.wh=[0,1,2,9,10,11,18,19,20,27,27];v.melds[1]=[{t:'pon',k:31},{t:'chi',k:3}];v.act=0;PT.v=v;PT.done=1;const r={w:1,self:1,from:1,tai:{tai:7,list:[['自摸',1],['三元牌刻',2],['門風',1],['花牌',2],['莊家',1]]}};PT.draw();PT.endCard({...PT.R.mj(r,v),w:1,d:[-10,30,-10,-10]});return 0}"""); cap('mjend')
a.ev(op,'xm'); a.ev("()=>{const v=PT.v;v.last={p:3,k:v.hand[0]};v.act=0;v.turn=3;v.ask=[{a:'hu'}];try{PT.draw()}catch(e){return e.message}return 0}"); cap('xm')
a.ev(op,'dk'); a.ev("()=>{const v=JSON.parse(JSON.stringify(PT.v));v.mc=0;PT.v=v;PT.draw();return Object.keys(v)}"); cap('dk')
print([e[:200] for e in a.err if 'GL Driver' not in e][:6]); sheet(F,f'/tmp/v28/tile_{W}.jpg',5 if H>W else 3,356 if H>W else 600); a.close()
