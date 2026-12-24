"""環狀鐵路：rail25.py 地圖 形狀 rail|hsr [格數] [日夜]；拍上車、行進、到站、俯瞰"""
import sys; from vt import VA; from hud import MK; from PIL import Image
mp,sh,k=sys.argv[1:4]; bz=sys.argv[4] if len(sys.argv)>4 else '28'; dn=float(sys.argv[5]) if len(sys.argv)>5 else .18
a=VA(780,360,scale=1.4); a.ev("S.voice=false;S.sound=false;S.ori={mo:'l'};ORI.set(1);0"); a.ev(MK.replace("MO.ids()","['hai','yue','bao','niu']").replace("dice:2}","dice:2,bz:%s,sh:'%s'}"%(bz,sh)),[mp,dn,'']); a.wait(4500); a.on(); a.step(500)
print(a.ev("""()=>{const L=MO.L,R=MO.railRing(),g=MO.g,h=.87*MO.TS;let mt=9,mh=9,ms=9,mr=99;const n=300;for(let i=0;i<n;i++){const s=i/n*R.len,p=R.at(s),u=R.at(s-1),w=R.at(s+1);L.P.forEach((q,j)=>{const r=L.R[j],c=Math.cos(r),d=Math.sin(r),x=p.x-q[0],z=p.z-q[1],a=Math.abs(x*c-z*d),b=Math.abs(x*d+z*c);mt=Math.min(mt,Math.hypot(Math.max(0,a-h),Math.max(0,b-h))-.72);if(g.T[j].t==='prop'){const X=q[0]+L.B[j][0]*MO.PD,Z=q[1]+L.B[j][1]*MO.PD;mh=Math.min(mh,Math.hypot(p.x-X,p.z-Z)-.95-.72)}});Object.values(L.spur).forEach(S=>ms=Math.min(ms,Math.hypot(p.x-S.c[0],p.z-S.c[1])-1.5-.72));const A=Math.hypot(p.x-u.x,p.z-u.z),B=Math.hypot(w.x-p.x,w.z-p.z),C=Math.hypot(w.x-u.x,w.z-u.z),ar=Math.abs((p.x-u.x)*(w.z-u.z)-(p.z-u.z)*(w.x-u.x))/2;mr=Math.min(mr,ar<1e-5?99:A*B*C/4/ar)}return '環長 '+R.len.toFixed(1)+' 離格子 '+mt.toFixed(2)+' 離房子 '+mh.toFixed(2)+' 離監獄醫院 '+ms.toFixed(2)+' 最小轉彎半徑 '+mr.toFixed(2)+' 上車最遠 '+Math.max(...L.P.map((q,i)=>{const p=R.at(R.s[i]);return Math.hypot(p.x-q[0],p.z-q[1])})).toFixed(1)})()""".replace("()=>{const L","(()=>{const L",1)))
fr=a.ev("MO.g.T.findIndex(x=>x.t==='%s')"%k); fr=max(0,fr); st={'rail':9,'hsr':17}[k]
a.ev("([f,s,k])=>{const g=MO.g,p=g.P[0];p.pos=f;MO.focus(0);MO.relay();const d=MO.Z.D[0],q=MO.spot(0,f);d.G.position.x=q[0];d.G.position.z=q[1];window.__d=0;const to=(f+s)%g.T.length;setTimeout(()=>{p.pos=to;MO.rideFx(p,f,to,k).then(()=>__d=1,e=>__d='錯'+(e.stack||e))},900)}",[fr,st,k]); F=[]
for i,ms in enumerate([1500,650,700,900,900,900]):
    a.step(ms,33); f=f'/tmp/s_rl{i}.png'; a.ev("()=>{window.__T&&__T.dr&&__T.dr()}"); a.pg.screenshot(path=f); F.append(f)
a.ev("()=>{window.__v=1;MO.cs=null;const c0=MO.cam;MO.shot=()=>{};window.__c0=c0;MO.view='a'}"); a.step(900,50); a.ev("()=>{window.__T&&__T.dr&&__T.dr()}"); a.pg.screenshot(path='/tmp/s_rl6.png'); F.append('/tmp/s_rl6.png')
t=0
while a.ev("__d")==0 and t<15000: a.step(400,50); t+=400
a.step(1500,50); a.ev("()=>{window.__T&&__T.dr&&__T.dr()}"); a.pg.screenshot(path='/tmp/s_rl7.png'); F.append('/tmp/s_rl7.png')
print('結果',a.ev("__d"),t,a.ev("MO.Z.s.children.length"),[e[:300] for e in a.err if 'GL Driver' not in e and 'willRead' not in e][:3]); a.close()
I=[Image.open(f).convert('RGB') for f in F]; w,h=I[0].size; s=Image.new('RGB',(w*2+6,(h+6)*4),'#555')
for i,x in enumerate(I): s.paste(x,((i%2)*(w+6),(i//2)*(h+6)))
s.resize((s.width*3//4,s.height*3//4)).save('/tmp/s_rail.jpg',quality=86)
