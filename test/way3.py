"""路過的人會不會超出地板：每張棋盤大小，讓 1～3 個人站在同一格，另一位走過去，逐格量他和站著的人離格子中心多遠。way3.py [格數] [形狀]"""
import sys,json; from vt import VA; from hud import MK
bz=sys.argv[1] if len(sys.argv)>1 else '28'; sh=sys.argv[2] if len(sys.argv)>2 else 'ring'
a=VA(356,732,scale=1); a.ev("S.voice=false;S.sound=false;0"); a.ev(MK.replace("MO.ids()","['man','niu','pri','bi']").replace("dice:2}","dice:2,bz:%s,sh:'%s'}"%(bz,sh)),['tw',.2,'']); a.wait(4500); a.on(); a.step(400)
a.ev("""()=>{window.__o=[];const H=.87*MO.TS;window.__H=H;const rec=()=>{const g=MO.g,Z=MO.Z,L=MO.L;g.P.forEach((p,i)=>{const d=Z.D[i],V=Z.V[i];if(!V||p.cell||!d.G.visible)return;const [w,l]=MO.vSize(V),b=V.scale.x,x=d.G.position.x,z=d.G.position.z;let j=0,dm=9;L.P.forEach((c,k)=>{const e=Math.hypot(c[0]-x,c[1]-z);if(e<dm){dm=e;j=k}});const A=MO.tAx(j),u=(x-L.P[j][0])*A.a[0]+(z-L.P[j][1])*A.a[1],v=(x-L.P[j][0])*A.b[0]+(z-L.P[j][1])*A.b[1];if(Math.abs(v)<H*.8)window.__o.push([i,j,+(Math.abs(u)+Math.min(w,.75)*b/2).toFixed(2),+u.toFixed(2),+v.toFixed(2)])});for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){const a=Z.D[i],b=Z.D[j];if(a.G.visible&&b.G.visible&&!g.P[i].cell&&!g.P[j].cell){const q=Math.hypot(a.G.position.x-b.G.position.x,a.G.position.z-b.G.position.z);if(q<(window.__mn||[9])[0])window.__mn=[+q.toFixed(2),i,j,g.P.map(p=>p.pos).join()]}}};window.__rec=rec;MO.pass=async()=>{};MO.g.marks={};MO.g.P.forEach(p=>{p.skip=0;p.cell=null;p.at=null});}""")
W=0; res=[]
for n in (1,2,3):
  for t0 in ([5,12,20] if bz=='28' else [7,18,30]):
    a.ev("([n,t])=>{window.__o=[];window.__mn=[9];const g=MO.g;g.P.forEach((p,i)=>{p.cell=null;p.pos=i===0?t-2:i<=n?t:(t+9+i)%g.T.length});MO.focus(0);MO.relay()}",[n,t0]); a.step(700)
    a.ev("()=>{window.__d=0;MO.move(MO.g.P[0],4).then(()=>__d=1,e=>__d='錯'+e.stack)}"); k=0
    while a.ev("__d")==0 and k<200: a.step(33,33); a.ev("__rec()"); k+=1
    r=a.ev("[__d,__mn,(()=>{const m=__o.filter(x=>x[0]===0).sort((a,b)=>b[2]-a[2])[0],s=__o.filter(x=>x[0]>0).sort((a,b)=>b[2]-a[2])[0];return [m,s]})(),__H]"); res.append((n,t0,r))
    if n==3 and t0 in(5,7):
        pass
for r in res: print(r[0],'人站著 格',r[1],'最近距離',r[2][1],'路過的人最外緣',r[2][2][0],'站著的人最外緣',r[2][2][1],'地板半寬',round(r[2][3],2),r[2][0] if r[2][0]!=1 else '')
print([e[:200] for e in a.err if 'GL Driver' not in e][:3]); a.close()
