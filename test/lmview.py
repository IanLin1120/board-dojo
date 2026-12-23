"""所有地圖的每個地標近看，確認有沒有貼平地面。lmview.py 地圖 [仰角 .5] [時間]；拍成 /tmp/s_lm_地圖.jpg"""
import sys
from h import App; from hud import MK; from PIL import Image, ImageDraw, ImageFont; import base64, io
mk=sys.argv[1]; el=float(sys.argv[2]) if len(sys.argv)>2 else .5; dn=float(sys.argv[3]) if len(sys.argv)>3 else .18; only=sys.argv[4].split(',') if len(sys.argv)>4 else None
a=App(420,420,scale=1); a.ev("S.voice=false;S.sound=false;0"); a.ev(MK.replace('dice:2},','dice:2,bz:48},'),[mk,dn,'']); a.wait(4500)
a.ev("MO.el.querySelectorAll(':scope>*:not(.moV)').forEach(e=>e.style.display='none');MO.tok++;MO.loop=()=>{};0"); a.wait(300)
L=a.ev("MO.Z.geoGeo.CI.map(i=>[MO.g.T[i].n,MO.LM5[MO.g.T[i].n]||''])"); F=[]
for j,(n,k) in enumerate(L):
    if only and k not in only: continue
    b=a.ev("""([j,el])=>{const Z=MO.Z,L=Z.geoGeo,K=Z.geoK,q=Z.geo.userData.lms[j],R=GEO.rg;Z.s.children.forEach(o=>{o.visible=o===Z.geo||o.isLight||o===Z.stars||o.type==='Object3D'});
      const n=new THREE.Vector3(q[0],Math.sqrt(R*R-q[0]*q[0]-q[1]*q[1]),q[1]).normalize(),tg=new THREE.Vector3(q[0],GEO.hb(L,q[0],q[1])-L.drop(q[0],q[1])+.25,q[1]).multiplyScalar(K);tg.y+=Z.geo.position.y;
      const f=new THREE.Vector3(Math.sin(q[2]),0,Math.cos(q[2]));f.addScaledVector(n,-f.dot(n)).normalize();const d=3.1*K,c=Z.cam;c.position.copy(tg).addScaledVector(f,d*Math.cos(el)).addScaledVector(n,d*Math.sin(el));c.up.copy(n);c.fov=36;c.near=.05;c.far=300;c.clearViewOffset&&c.clearViewOffset();c.updateProjectionMatrix();c.lookAt(tg);
      if(Z.L){Z.L.position.set(tg.x-6,tg.y+14,tg.z+7);Z.L.target.position.copy(tg);Z.L.target.updateMatrixWorld()}Z.r.setPixelRatio(1);Z.r.render(Z.s,c);return Z.r.domElement.toDataURL('image/jpeg',.9)}""",[j,el])
    im=Image.open(io.BytesIO(base64.b64decode(b.split(',')[1]))).convert('RGB'); im=im.resize((330,int(330*im.height/im.width))); F.append((im,k))
print(mk,len(F),'建圖毫秒',a.ev('MO.Z.gms'),[e[:300] for e in a.err if 'GL Driver' not in e][:3]); a.close()
C=6; h=F[0][0].height; W=Image.new('RGB',(330*C,h*((len(F)+C-1)//C)))
for i,(im,k) in enumerate(F): ImageDraw.Draw(im).text((6,4),k,fill='#fff',stroke_width=2,stroke_fill='#000'); W.paste(im,(330*(i%C),h*(i//C)))
W.save(f'/tmp/s_lm_{mk}.jpg',quality=86)
