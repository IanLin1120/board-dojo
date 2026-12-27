"""更新率：餵不同螢幕、不同負擔的時間點給 T3.gate，看畫出來的間隔穩不穩。gate34.py"""
from h import App
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x)
a=App(412,892,scale=1)
SIM="""([hz,cost,sec,busyFlip,fix])=>{const real=performance.now.bind(performance);let now=1e6,wall=1e6;performance.now=()=>wall;const Z={r:{shadowMap:{},getPixelRatio:()=>2.6,setPixelRatio(){Z.pr=1}},qk:'tst',dk:'tst',fast:0};S.gdv={};S.gq={};Z.pc={rf:0,lt:0,hz:16,n:0,s:0,q:0,sh:0,fix:fix};const G=[],R=[];let t=1e6,last=0,free=1e6;const end=t+sec*1000;while(t<end){/* 下一次螢幕更新；上一格還沒算完就往後延 */ t+=hz;const j=(Math.random()-.5)*.5;if(free>t+j)continue;wall=t+j;const busy=busyFlip?Math.floor(t/700)%2:1;if(T3.gate(Z,t+j,busy)){if(last)G.push([t-1e6,t+j-last]);last=t+j;const c=cost*(.85+Math.random()*.3);wall+=c;free=wall;Z.pc.cpu=Z.pc.cpu==null?c:Z.pc.cpu*.95+c*.05}}performance.now=real;const tail=G.filter(x=>x[0]>sec*600).map(x=>x[1]),m=tail.reduce((p,q)=>p+q,0)/tail.length,un=tail.filter(x=>Math.abs(x-m)>m*.3).length/tail.length;const first=G.findIndex((x,i)=>G.slice(i).every(y=>Math.abs(y[1]-m)<m*.4));return {fps:Math.round(1000/m),un:+(un*100).toFixed(1),q:Z.pc.q,dv:Z.pc.dv,steady:first<0?-1:Math.round(G[first][0]/100)/10}}"""
for n,args,f,q in (('120Hz 跑得動',[8.333,5,40,0,0],120,0),('120Hz 跑得動、動靜一直切換',[8.333,5,40,1,0],120,0),('120Hz 每格要算 10 毫秒',[8.333,10,40,0,0],60,0),('120Hz 每格要算 10 毫秒、動靜切換',[8.333,10,40,1,0],60,0),('120Hz 剛好在邊緣（7～9.5 毫秒，忽快忽慢）',[8.333,8.3,60,0,0],60,0),('120Hz 邊緣、最清楚',[8.333,8.6,60,0,1],60,0),('120Hz 每格 6～8 毫秒',[8.333,7.1,60,0,0],120,0),('60Hz',[16.667,9,40,1,0],60,0),('90Hz 跑得動',[11.111,7,40,1,0],90,0),('最清楚（解析度固定）120Hz 算 11 毫秒',[8.333,11,40,0,1],60,0)):
    r=a.ev(SIM,args); ok(n,abs(r['fps']-f)<=2 and r['un']<2 and r['q']==q,r)
print('問題',bad); a.close()
