"""底下的國家地圖：把棋盤藏起來，從不同角度拍。用法 geoview.py 地圖,地圖 [時間] [m=大小]"""
import sys
from h import App
from hud import MK
from PIL import Image
mks=(sys.argv[1] if len(sys.argv)>1 else 'tw').split(','); t=float(sys.argv[2]) if len(sys.argv)>2 else .18; out=[]
for mk in mks:
    a=App(720,900,scale=1); a.ev("S.voice=false;0"); a.ev(MK,[mk,t,'']); a.wait(6500)
    a.ev("""()=>{const Z=MO.Z;MO.el.querySelectorAll(':scope>*:not(.moV)').forEach(e=>e.style.display='none');MO.tok++;MO.loop=()=>{};
      const K=Z.geoK,C=Z.geoC;window.GV=(ang,dist,el,tx,tz,hide)=>{Z.s.children.forEach(o=>{if(!('v0' in o.userData))o.userData.v0=o.visible;o.visible=hide?(o===Z.geo||o.isLight||o===Z.stars):o.userData.v0});const p=Z.geo.position,y=p.y+.5;const R=Z.geoR0*K;const lx=tx*R,lz=tz*R;const dr=(Z.globeDrop?Z.globeDrop(C[0]+lx/K,C[1]+lz/K):0)*K;Z.cam.position.set(lx+Math.sin(ang)*Math.cos(el)*dist,y-dr+Math.sin(el)*dist,lz+Math.cos(ang)*Math.cos(el)*dist);Z.cam.lookAt(lx,y-dr,lz);Z.cam.near=.1;Z.cam.far=300;Z.cam.updateProjectionMatrix();Z.cam.clearViewOffset&&Z.cam.clearViewOffset();Z.r.render(Z.s,Z.cam);return Z.r.info.render.triangles+'/'+Z.r.info.render.calls}; const f0=MO.frame;MO.cam=()=>{};return 0}""")
    for i,(A,D,E,X,Zz,H) in enumerate([(0,30,1.0,0,0,1),(.3,9,.7,.1,.1,1),(2.4,6,.55,-.2,-.35,1)]):
        inf=a.ev("([a,d,e,x,z,h])=>{const r=GV(a,d,e,x,z,h);window.__k=[a,d,e,x,z,h];const c=MO.Z.r.domElement;return [r,c.toDataURL('image/jpeg',.9)]}",[A,D,E,X,Zz,H])
        import base64; open(f'/tmp/g_{mk}{i}.jpg','wb').write(base64.b64decode(inf[1].split(',')[1])); print(mk,i,inf[0])
        out.append(f'/tmp/g_{mk}{i}.jpg')
    print(a.ev('MO.Z.gms'),{k:v for k,v in a.ev('Object.fromEntries(Object.entries(MO.Z.lifeL.I).map(([k,v])=>[k,v.length]))').items()}); print([e[:160] for e in a.err if 'GL Driver' not in e][:4]); a.close()
W=int(sys.argv[3]) if len(sys.argv)>3 else 500
ims=[Image.open(f) for f in out]; h=int(ims[0].height*W/ims[0].width); c=Image.new('RGB',(W*3,h*len(mks)))
for i,m in enumerate(ims): c.paste(m.resize((W,h)),((i%3)*W,i//3*h))
c.save('/tmp/s_g.jpg',quality=86)
