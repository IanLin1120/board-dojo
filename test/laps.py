"""角色走多快、圈數差多少：很多局全部電腦。laps.py 局數 圈數 [JS 覆寫] [種子名]"""
import sys, json, time
import sim; from h import App
J=sim.JS.replace("R.push({turns","{const N=g.T.length,A=g.P.filter(q=>!q.out||q.laps>3),pr=A.map(q=>q.laps+q.pos/N),av=pr.reduce((a,b)=>a+b,0)/pr.length;ST.sp=ST.sp||{};ST.gap=ST.gap||[];ST.jl=(ST.jl||0)+(g.spN||0);A.forEach((q,i)=>{const s=ST.sp[q.id]=ST.sp[q.id]||[0,0];s[0]+=pr[i]/av;s[1]++});ST.gap.push(Math.max(...pr)-Math.min(...pr));ST.mg=ST.mg||[];ST.mg.push(g.mxG||0)}R.push({turns").replace("turns++;","turns++;{const N=g.T.length,L=g.P.filter(q=>!q.out).map(q=>q.laps+q.pos/N);g.mxG=Math.max(g.mxG||0,Math.max(...L)-Math.min(...L))}")
assert J!=sim.JS and 'g.mxG' in J and 'ST.sp' in J
FAST="()=>{const R=setTimeout.bind(window),ch=new MessageChannel(),q=[];ch.port1.onmessage=()=>{const f=q.shift();if(f)f()};window.setTimeout=(f,d,...a)=>{if((d||0)<=400){q.push(()=>f(...a));ch.port2.postMessage(0);return 0}return R(f,d,...a)};S.sound=false;S.haptic=false;Sfx.play=()=>{};Sfx.n=()=>{};MO.pip=()=>{};MO.msPip&&(MO.msPip=()=>{});MO.draw=()=>{}}"
if __name__=='__main__':
    n,lap=int(sys.argv[1]),int(sys.argv[2]); ov=sys.argv[3] if len(sys.argv)>3 else ''; tag=sys.argv[4] if len(sys.argv)>4 else '0'; t=time.time()
    a=App(300,400,scale=1); a.ev(FAST)
    if ov: a.ev('()=>{'+ov+'}')
    r=a.ev(J,dict(n=n,lap=lap,np=4,maps=['tw','jp','eu','us','af','kr','sea'],lv=3,ids=[])); S=r['ST']; json.dump(S,open(f'/tmp/lp_{tag}.json','w'))
    print(round(time.time()-t),'秒 異常',r['bad'],[e for e in a.err if 'GL Driver' not in e][:2]); a.close()
