"""全部角色特寫（現在的模型）：cast3d.py [角色,…] [表情] [轉角] → /tmp/s_c.png"""
import sys; from h import App
from PIL import Image
a=App(412,892,scale=1); a.ev("S.voice=false;0")
ids=(sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1] else a.ev("CAST.map(c=>c.id)")); md=sys.argv[2] if len(sys.argv)>2 else 'n'; ry=float(sys.argv[3]) if len(sys.argv)>3 else .3; cols=int(sys.argv[4]) if len(sys.argv)>4 else 6; W=int(sys.argv[5]) if len(sys.argv)>5 else 300
import base64,io
a.ev("""()=>{const c=document.createElement('canvas'),r=new THREE.WebGLRenderer({canvas:c,alpha:false,antialias:true,preserveDrawingBuffer:true});r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;T3.tone(r,.96);window.__R=async(id,m,ry,W)=>{r.setPixelRatio(1);r.setSize(W,W*1.25,false);const s=new THREE.Scene();s.background=new THREE.Color('#dfe6ea');const cam=new THREE.PerspectiveCamera(24,.8,.1,60);T3.light(s,false);T3.envOn&&T3.envOn(s,r,.5);cam.position.set(0,1.9,9.6);cam.lookAt(0,1.45,0);const d=await T3.doll(id);d.set(m);d.look(m,m,m==='joy'?'joy':'n');await new Promise(q=>setTimeout(q,260));d.look(m,m,m==='joy'?'joy':'n');d.G.rotation.y=ry;s.add(d.G);r.render(s,cam);const u=c.toDataURL('image/jpeg',.93);return u}}""")
I=[]
for i in ids: u=a.ev("([i,m,y,W])=>__R(i,m,y,W)",[i,md,ry,W]); I.append(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))))
h=int(W*1.25); c=Image.new('RGB',(cols*W,((len(I)+cols-1)//cols)*h))
for i,m in enumerate(I): c.paste(m,((i%cols)*W,(i//cols)*h))
c.save('/tmp/s_c.png'); print([e[:300] for e in a.err if 'GL Driver' not in e][:5]); a.close()
