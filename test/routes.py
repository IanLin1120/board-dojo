"""十一種路線 × 三種大小：格子、房子、監獄、醫院、研究中心、廣場之間的距離。用法 routes.py [大小]"""
import sys,math; from h import App
from PIL import Image,ImageDraw
Ns=[int(sys.argv[1])] if len(sys.argv)>1 else [28,38,48]
a=App(900,900,scale=1)
R=a.ev("""Ns=>{const o={};for(const n of Ns)for(const sh in MO.SHN){const t0=performance.now(),g=MOD.make({map:'tw',lap:10,np:4,veh:'car',dice:2,bz:n,sh},['man','jun','gin','yo'],Math.random);MO.g=g;const L=MO.lay(g),ms=performance.now()-t0,P=L.P,N=P.length,d=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]),H=g.T.map((x,i)=>x.t==='prop'?(q=>[q.x,q.z,i])(MO.tpos(i)):null).filter(Boolean),m=(A)=>A.length?Math.min(...A):9;const nb=[],n2=[],ot=[],hh=[],ht=[];for(let i=0;i<N;i++)for(let j=i+1;j<N;j++){const k=Math.min(j-i,N-j+i),v=d(P[i],P[j]);(k===1?nb:k===2?n2:ot).push(v)}for(let i=0;i<H.length;i++){for(let j=i+1;j<H.length;j++)hh.push(d(H[i],H[j]));P.forEach((p,k)=>{if(k!==H[i][2])ht.push(d(H[i],p))})}
const cl=q=>Math.min(m(P.map(p=>d(p,q))),m(H.map(p=>d(p,q))+0||H.map(p=>d(p,q))));const f=v=>+v.toFixed(2),B=[L.J,L.Q,L.A];const c2=q=>Math.min(...P.map(p=>d(p,q)),...H.map(p=>d(p,q)));
o[n+sh]={k:f(MO.rtShape(N,sh,g.T.map(x=>x.t==='prop')).k),sc:f(MO.rtShape(N,sh,g.T.map(x=>x.t==='prop')).sc),鄰:f(m(nb)),隔一:f(m(n2)),遠:f(m(ot)),房房:f(m(hh)),房格:f(m(ht)),獄:f(c2(L.J)),醫:f(c2(L.Q)),研:f(c2(L.A)),三棟:f(Math.min(d(L.J,L.Q),d(L.J,L.A),d(L.Q,L.A))),廣場:f(L.pr),獄門:f(d(L.J,P[L.jx])),醫門:f(d(L.Q,P[L.hx])),ms:Math.round(ms),b:L.b,P,B:L.B,R:L.R,J:L.J,Q:L.Q,A:L.A,pz:L.pz,off:L.pzOff,T:g.T.map(x=>x.t)}}return o}""",Ns)
ks=list(R); W=6; cw=260; im=Image.new('RGB',(W*cw,((len(ks)+W-1)//W)*cw),'#26324a'); dr=ImageDraw.Draw(im); bad=0
for k,key in enumerate(ks):
    o=R[key]; print(key,{q:v for q,v in o.items() if q not in 'PBRJQAT' and q not in('pz','b','off')}); cx,cy=cw/2+(k%W)*cw,cw/2+(k//W)*cw; s=(cw-10)/max(o['b'][1]-o['b'][0]+3,o['b'][3]-o['b'][2]+3)
    if o['sc']<0 or o['房房']<1.8 or o['房格']<1.95 or o['獄']<1.85 or o['醫']<1.85 or o['研']<2.3 or o['三棟']<3: bad+=1; print('   ← 太近')
    def box(x,z,r,h,c):
        dr.polygon([(cx+(x+h*(a*math.cos(r)+b*math.sin(r)))*s,cy+(z+h*(-a*math.sin(r)+b*math.cos(r)))*s) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))],fill=c)
    for i,p in enumerate(o['P']):
        box(p[0],p[1],o['R'][i],.87,'#ff9a6a' if i==0 else '#7ae0b0' if o['T'][i]=='ev' else '#f3e6c8')
        if o['T'][i]=='prop': box(p[0]+o['B'][i][0]*1.92,p[1]+o['B'][i][1]*1.92,o['R'][i],.65,'#79c26a')
    box(*o['J'],0,1,'#8fa6c8'); box(*o['Q'],0,1,'#ff9aa0'); box(*o['A'],0,1.35,'#b98aff'); r=o['廣場']*.72; x,z=o['pz']
    if not o['off']: dr.ellipse([cx+(x-r)*s,cy+(z-r)*s,cx+(x+r)*s,cy+(z+r)*s],outline='#ffd35c',width=2)
    dr.text((cx-cw/2+4,cy-cw/2+3),key,fill='white')
im.save('/tmp/s_c.png'); print('太近的',bad,a.err[:3]); a.close()
