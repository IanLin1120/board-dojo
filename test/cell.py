"""監獄、醫院：22 位角色每 4 位一組關進去，量每一格畫面的身體範圍有沒有超出欄杆、玻璃牆和屋頂；再走一次真的入獄→出獄流程"""
from h import App
from hud import MK
a=App(356,732,scale=1); a.ev("S.voice=false;0"); ids=a.ev("CAST.map(c=>c.id)"); W=[]
a.ev(MK,['tw',.18,'']); a.wait(3500)
for n in range(0,len(ids),4):
    g=(ids[n:n+4]+ids[:4])[:4]
    r=a.ev("""async L=>{const g=MO.g,Z=MO.Z,out={};const dd=[];for(let i=0;i<4;i++){const d=await T3.doll(L[i]);Z.s.remove(Z.D[i].G);d.s0=.19;d.y0=.98;Z.s.add(d.G);Z.D[i]=d;g.P[i].id=L[i];g.P[i].out=0}
    for(const k of ['jail','hosp'])for(const m of [4,1]){g.P.forEach((p,i)=>{p.cell=i<m?k:null;p.skip=i<m?1:0;p.pos=i<m?(k==='jail'?MO.L.jx:MO.L.hx):3});g.P.forEach((p,i)=>{const [x,z]=MO.spot(i,p.pos);Z.D[i].G.position.x=x;Z.D[i].G.position.z=z});const B=k==='jail'?Z.jail:Z.hosp;for(let i=0;i<m;i++)Z.D[i].set(['joy','laugh','n','wow'][i]);await sleep(900);const X=[1e9,-1e9,1e9,-1e9,-1e9];let vs=0;for(let f=0;f<14;f++){await sleep(110);B.updateMatrixWorld(true);const inv=B.matrixWorld.clone().invert(),v=new THREE.Vector3();for(let i=0;i<m;i++){const G=Z.D[i].G;G.updateMatrixWorld(true);if(Z.V[i]&&Z.V[i].visible)vs++;G.traverse(o=>{if(!o.isMesh||!o.visible||o.material.isMeshBasicMaterial&&o.geometry.type==='PlaneGeometry')return;const P=o.geometry.attributes.position;for(let q=0;q<P.count;q+=5){v.fromBufferAttribute(P,q).applyMatrix4(o.matrixWorld).applyMatrix4(inv);X[0]=Math.min(X[0],v.x);X[1]=Math.max(X[1],v.x);X[2]=Math.min(X[2],v.z);X[3]=Math.max(X[3],v.z);X[4]=Math.max(X[4],v.y)}})}}out[k+m]=[...X.map(x=>+x.toFixed(2)),vs]}return out}""",g)
    for k,(x0,x1,z0,z1,y,vs) in r.items():
        lim=(.79,-.73,.73,1.4) if k[:4]=='jail' else (.78,-.38,.74,1.34); bad=max(abs(x0),abs(x1))>lim[0] or z0<lim[1] or z1>lim[2] or y>lim[3] or vs
        print(g,k,(x0,x1,z0,z1,y),'座駕露出' if vs else '','✗ 超出' if bad else 'ok',flush=True)
r=a.ev("""async()=>{const g=MO.g,p=g.P[0],Z=MO.Z,o=[];g.P.forEach(q=>{q.cell=null;q.skip=0});p.items=[];p.pos=8;MO.draw();await sleep(700);const s=()=>[p.cell||'',Z.V[0].visible,+Z.D[0].G.position.y.toFixed(2),+Z.D[0].s0.toFixed(3)];o.push(s());await MO.lock(p,'jail');await sleep(600);o.push(s());delete p.cell;await MO.jump(0,p.pos,'🔓');await sleep(1200);o.push(s());return o}""")
print('入獄出獄',r); print([e[:200] for e in a.err if 'GL Driver' not in e][:4]); a.close()
