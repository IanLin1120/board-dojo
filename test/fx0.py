from vt import *; from hud import MK; import sys,time
mp=sys.argv[1] if len(sys.argv)>1 else 'jp'; a=VA(); a.ev("S.voice=false;0"); a.ev(MK,[mp,.18,'']); a.wait(3500); a.on(); t=time.time()
F=[a.pic('n0')]; print('一格',time.time()-t); a.ev("MO.view='a';0"); a.step(2500); F.append(a.pic('n1')); a.ev("MO.view='f';0"); 
print(a.ev("(()=>{const g=MO.gL();return {R:g.R,C:g.C,k:g.k,y:g.G.position.toArray(),pk:(MO.Z.geoGeo.pk||[]).slice(0,6),P:MO.Z.geoGeo.P.slice(0,6),L:MO.L.b,cells:[g.nx,g.nz,g.cx,g.cz],vs:g.G.children.length}})()"))
sheet(F,'/tmp/s_c.png',2); print([e for e in a.err if 'GL Driver' not in e][:5]); a.close()
