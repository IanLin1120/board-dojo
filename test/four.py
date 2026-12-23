"""四個人（含座駕）停在同一格：量有沒有超出地板、彼此重疊多少。four.py [座駕,…|all] [格數,…] [形狀]；拍成 /tmp/s_four.jpg"""
import sys
from vt import VA, sheet; from hud import MK
vs=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1]!='all' else None; bz=[int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '28').split(',')]; shp=sys.argv[3] if len(sys.argv)>3 else ''; F=[]
for b in bz:
    a=VA(420,520,scale=1.4); a.ev("S.voice=false;S.sound=false;0"); a.ev(MK.replace('dice:2},',"dice:2,bz:%d%s},"%(b,",sh:'%s'"%shp if shp else '')),['tw',.18,'']); a.wait(4500); a.on()
    if not vs: vs=a.ev("Object.keys(MO.vmk)")
    a.ev("""()=>{const v=new THREE.Vector3();const hull=GEO.hull;window.__fit=(i)=>{const Z=MO.Z,g=MO.g,L=MO.L,T=Z.tiles[i],R=T.getWorldQuaternion(new THREE.Quaternion()),IV=R.clone().invert(),c=new THREE.Vector3(L.P[i][0],0,L.P[i][1]);
      const pts=(o,yMax)=>{const P=[];o.traverse(m=>{if(!m.isMesh||!m.geometry.attributes.position||m.visible===false)return;const q=m.geometry.attributes.position,s=Math.max(1,q.count/220|0);for(let k=0;k<q.count;k+=s){v.fromBufferAttribute(q,k).applyMatrix4(m.matrixWorld);P.push([v.x-c.x,v.z-c.z,v.y])}});return P};
      T.updateWorldMatrix(true,false);const TP=pts(T);const r=L.R[i],rot=([x,z])=>{const a=r,cs=Math.cos(a),sn=Math.sin(a);return [x*cs-z*sn,x*sn+z*cs]};const ext=A=>{let m=[0,0];A.forEach(p=>{const q=rot(p);m[0]=Math.max(m[0],Math.abs(q[0]));m[1]=Math.max(m[1],Math.abs(q[1]))});return m.map(x=>+x.toFixed(2))};
      const area=H=>Math.abs(H.reduce((s,p,k)=>{const q=H[(k+1)%H.length];return s+p[0]*q[1]-p[1]*q[0]},0)/2),clip=(A,B)=>{let O=A;for(let k=0;k<B.length&&O.length;k++){const a=B[k],b=B[(k+1)%B.length],I=p=>(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])>=0,N=[];for(let j=0;j<O.length;j++){const p=O[j],q=O[(j+1)%O.length],ip=I(p),iq=I(q),x=()=>{const d=(b[0]-a[0])*(p[1]-q[1])-(b[1]-a[1])*(p[0]-q[0]),t=((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]))/d;return [p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t]};if(ip)N.push(p);if(ip!==iq)N.push(x())}O=N}return O};
      const E=ext(TP),V=[],H=[];g.P.forEach((p,k)=>{if(p.out||p.pos!==i)return;Z.V[k].updateWorldMatrix(true,true);Z.D[k].G.updateWorldMatrix(true,true);const A=pts(Z.V[k]);V.push(ext(A.concat(pts(Z.D[k].G))));let h=hull(A.map(p=>[p[0],p[1]]));if(h.reduce((s,p,q)=>{const n=h[(q+1)%h.length];return s+p[0]*n[1]-p[1]*n[0]},0)<0)h=h.reverse();H.push(h)});let ov=0;for(let x=0;x<H.length;x++)for(let y=x+1;y<H.length;y++){const C=clip(H[x],H[y]);if(C.length>2)ov=Math.max(ov,area(C)/Math.min(area(H[x]),area(H[y])))}
      const m=[Math.max(...V.map(q=>q[0])),Math.max(...V.map(q=>q[1]))];return {tile:E,veh:m,over:[+(m[0]-E[0]).toFixed(2),+(m[1]-E[1]).toFixed(2)],ov:Math.round(ov*100),s:+Z.V[0].scale.x.toFixed(2)}}}""")
    ti=a.ev("()=>{const g=MO.g,pr=g.T.findIndex((x,i)=>i>2&&x.t==='prop'),sp=g.T.findIndex((x,i)=>i>2&&x.t!=='prop');return [pr,sp]}")
    for v in vs:
        out=[]
        for t in ti:
            a.ev("""([v,t])=>{const g=MO.g;g.P.forEach((p,i)=>{p.pos=t;delete p.cell;p.skip=0;p.veh=v;const Z=MO.Z;if(Z.V[i]){Z.s.remove(Z.V[i])}Z.V[i]=MO.veh(v,p.id);Z.V[i].scale.setScalar(1.05);Z.s.add(Z.V[i]);delete Z.V[i].userData.b0});MO.relay();MO.focus(0,true);MO.zm=.62}""",[v,t]); a.step(2200); out.append(a.ev("t=>__fit(t)",t))
        F.append(a.pic(f'four_{b}{v}')); bad=[o for o in out if max(o['over'])>0 or o['ov']>12]; print(b,v,'⚠' if bad else 'OK',out,flush=True)
    print([e[:200] for e in a.err if 'GL Driver' not in e][:3]); a.close()
sheet(F,'/tmp/s_four.jpg',min(6,len(F)),330)
