"""麻將、象棋麻將打到後半場的桌面：每家十幾張打出去的牌，看會不會碰在一起。mid30.py 寬x高"""
import sys; from h import App; from vt import sheet
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '412x892').split('x')); a=App(W,H,scale=2); F=[]
a.ev("S.voice=false;S.sound=false;S.nxSec='0';S.cast=['man','wu','ala','gin'];S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));if(innerWidth>innerHeight)S.oriAll=1;0")
for k in ('mj','xm'):
    a.ev("async k=>{const T=TB[k];PT.open(k,{o:T.opts?PT.optDef(k):undefined,resume:null});for(let i=0;i<60&&!PT.v;i++)await sleep(100);await sleep(k==='mj'?8000:3000);PT.tok++;return 0}",k)
    a.ev("""k=>{const v=JSON.parse(JSON.stringify(PT.v));v.last=null;v.act=0;if(k==='mj'){v.disc=[0,1,2,3].map(p=>Array.from({length:16-p},(_,i)=>(i*5+p*7)%34));v.melds=[[{t:'pon',k:31},{t:'chi',k:3}],[{t:'pon',k:30},{t:'chi',k:12}],[{t:'chi',k:20},{t:'akong',k:5}],[{t:'pon',k:28}]];v.flowers=[[34,35],[36],[37,38,39],[40]];v.hand=v.hand.slice(0,10);v.n=[10,10,9,13]}else{v.disc=[0,1,2,3].map(p=>Array.from({length:6},(_,i)=>(i*3+p*2)%14))}PT.v=v;PT.draw();return 0}""",k)
    a.wait(1800); f=f'/tmp/v28/m_{k}_{W}.png'; a.pg.screenshot(path=f); F.append(f)
    if k=='xm': a.ev("()=>{const v=JSON.parse(JSON.stringify(PT.v));v.meld=[[0,1,1],[7,8,9],[13,13,13],null];PT.v=v;PT.draw();return 0}"); a.wait(1000); f=f'/tmp/v28/m_{k}2_{W}.png'; a.pg.screenshot(path=f); F.append(f)
print([e[:200] for e in a.err if 'GL Driver' not in e][:6]); sheet(F,f'/tmp/v28/mid_{W}.jpg',3 if H>W else 2,590 if H>W else 890); a.close()
