"""路線：每張地圖格子間距、房子地之間、房子和別的格子、監獄醫院的距離；印出最小值，畫成俯視圖"""
import sys; from h import App
a=App(900,900,scale=1)
R=a.ev("""()=>{const o={};for(const mk in MMAP){if(MMAP[mk].hide)continue;const g=MOD.make({map:mk,lap:10,np:4,veh:'car',dice:2},['man','jun','gin','yo'],Math.random);MO.g=g;const L=MO.lay(g),n=L.P.length,d=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]),H=g.T.map((x,i)=>x.t==='prop'?(q=>[q.x,q.z,i])(MO.tpos(i)):null).filter(Boolean);let nb=9,ot=9,hh=9,ht=9,cur=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){const k=Math.min(j-i,n-j+i),v=d(L.P[i],L.P[j]);if(k===1)nb=Math.min(nb,v);else ot=Math.min(ot,v)}for(let i=0;i<H.length;i++){for(let j=i+1;j<H.length;j++)hh=Math.min(hh,d(H[i],H[j]));L.P.forEach((p,k)=>{if(k!==H[i][2])ht=Math.min(ht,d(H[i],p))})}for(let i=0;i<n;i++){let t=L.R[(i+1)%n]-L.R[i];t=Math.abs(((t+Math.PI)%6.2832+6.2832)%6.2832-Math.PI);cur=Math.max(cur,t*57.3)}
const f=v=>+v.toFixed(2);o[mk]={n,相鄰格:f(nb),隔一格:f(ot),房對房:f(hh),房對別格:f(ht),每格最大轉角:f(cur),監獄離路:f(Math.min(...L.P.map(p=>d(p,L.J)))),醫院離路:f(Math.min(...L.P.map(p=>d(p,L.Q)))),獄院:f(d(L.J,L.Q)),廣場:f(L.pr),寬高:[f(L.b[1]-L.b[0]),f(L.b[3]-L.b[2])],P:L.P,B:L.B,R:L.R,J:L.J,Q:L.Q,pz:L.pz,T:g.T.map(x=>x.t)}}return o}""")
from PIL import Image,ImageDraw; import math
im=Image.new('RGB',(1500,1050),'#26324a'); dr=ImageDraw.Draw(im)
for k,(mk,o) in enumerate(R.items()):
    print(mk,{q:v for q,v in o.items() if q not in 'PBRJQT' and q!='pz'}); cx,cy=190+(k%4)*370,175+(k//4)*350; s=9.6
    def box(x,z,r,h,c):
        P=[(cx+(x+h*(a*math.cos(r)+b*math.sin(r)))*s,cy+(z+h*(-a*math.sin(r)+b*math.cos(r)))*s) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; dr.polygon(P,fill=c)
    for i,p in enumerate(o['P']):
        box(p[0],p[1],o['R'][i],.87,'#ffd98a' if i==0 else '#f3e6c8')
        if o['T'][i]=='prop': box(p[0]+o['B'][i][0]*1.8,p[1]+o['B'][i][1]*1.8,o['R'][i],.65,'#79c26a')
    box(*o['J'],0,.85,'#8fa6c8'); box(*o['Q'],0,.85,'#ff9aa0'); r=o['广场'] if '广场' in o else o['廣場']; x,z=o['pz']; dr.ellipse([cx+(x-r)*s,cy+(z-r)*s,cx+(x+r)*s,cy+(z+r)*s],outline='#ffd35c',width=2); dr.text((cx-8,cy-6),mk,fill='white')
im.save('/tmp/s_c.png'); print(a.err[:3]); a.close()
