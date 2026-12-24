"""把每位角色每種表情（和大富翁的座駕）先拍成立體小圖，存成 web/parts/r_face.js，打開 App 就能直接用。
角色造型有改的時候重跑一次：python3 tools/face/bake.py（需要 Chrome 和 playwright）"""
import os, sys, json, base64, io
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); sys.path.insert(0, os.path.join(R, 'test')); from h import App
from PIL import Image
P = os.path.join(R, 'web', 'parts', 'r_face.js'); a = App(400, 700, scale=1); a.ev("S.voice=false;0"); a.pg.set_default_timeout(600000)
a.ev("""()=>{const c=document.createElement('canvas'),z=720,r=new THREE.WebGLRenderer({canvas:c,alpha:true,antialias:true,preserveDrawingBuffer:true});r.setSize(z,z,false);const s=new THREE.Scene(),cam=new THREE.PerspectiveCamera(25.5,1,.1,50);T3.light(s,false);T3.envOn(s,r,.45);cam.position.set(0,1.9,7.6);cam.lookAt(0,1.7,0);window.__bk={c,r,s,cam};
window.__face=async id=>{const o={},d=await T3.doll(id);s.add(d.G);d.G.rotation.y=-.16;d.G.scale.setScalar({wu:.92,ala:.93,mer:.93,qian:.98,fu:.96,hong:.94,bi:.98,fei:.86,hai:.92,tang:.8}[id]||1);for(const m of T3.MD){const [x,zz,q]=T3.POSE[m]||T3.POSE.n,mm=m==='zz'?'o':m,am=m==='joy'||m==='laugh'?'joy':m==='mad'||m==='rage'?'mad':'n';for(const [p,v] of [['E',m],['M',mm],['A',am]]){const t=d.F[p][v];for(let n=0;n<300&&!t.rdy;n++)await new Promise(r=>setTimeout(r,10));if(!t.rdy)throw new Error(id+m+' 表情圖沒好')}d.look(m,mm,am);d.H.rotation.set(x,0,zz);d.aL.rotation.z=-q;d.aR.rotation.z=m==='smug'?2.4:q;d.skin.color.copy(d.c0).lerp(new THREE.Color('#ff5a40'),m==='rage'?.5:m==='mad'?.25:0);r.render(s,cam);o[m]=c.toDataURL('image/png')}s.remove(d.G);return o};
window.__veh=async(m,id)=>{MO.Z=MO.Z||{};const G=new THREE.Group(),V=MO.veh(m,id);if(m==='carpet')MO.rug(V,1.2,.2);G.add(V);s.add(G);G.rotation.y=-.62;G.updateMatrixWorld(true);/* 不管大小，一律剛好拍進畫面 */const v=cam.clone(),b=new THREE.Box3().setFromObject(G),C=b.min.clone().add(b.max).multiplyScalar(.5),q=b.max.clone().sub(b.min).length()/2;v.position.set(C.x,C.y+q*1.6,C.z+q*4.2);v.lookAt(C.x,C.y,C.z);v.fov=2*Math.atan(q*1.02/(q*4.49))*57.3;v.updateProjectionMatrix();r.render(s,v);s.remove(G);const u=c.toDataURL('image/png');if(!MO.el)MO.Z=null;return u}}""")
def enc(u, z, q, crop=False):
    im = Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')
    if crop: b = im.getbbox(); w, h = b[2] - b[0], b[3] - b[1]; W = max(w, h * 1.36); cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2; im = im.crop((int(cx - W / 2), int(cy - W / 2.72), int(cx + W / 2), int(cy + W / 2.72))); im = im.resize((z, int(z / 1.36)), Image.LANCZOS)
    else:
        # 先乘上透明度再縮小，邊緣才不會有黑邊
        im = im.convert('RGBa').resize((z, z), Image.LANCZOS).convert('RGBA')
    f = io.BytesIO(); im.save(f, 'WEBP', quality=q, method=6); return 'data:image/webp;base64,' + base64.b64encode(f.getvalue()).decode()
ids = a.ev("CAST.map(c=>c.id)"); only = sys.argv[1].split(',') if len(sys.argv) > 1 else ids; O = {}
if only != ids and os.path.exists(P): O = json.loads(open(P, encoding='utf-8').read().split('window.FACE = ', 1)[1].rstrip(';\n'))
for i in only:
    if i in ids:
        for m, u in a.ev("id=>__face(id)", i).items(): O[i + m] = enc(u, {'n': 240, 'joy': 280}.get(m, 192), 80)
    print(i, sum(len(v) for v in O.values()) >> 10, 'KB', flush=True)
VH = dict(car='man', bike='jun', rick='jiao', pumpkin='pri', scoot='stu', classic='gin'); VH.update({v: k for k, v in a.ev('MOD.VOWN').items()})
for m, c in VH.items(): O['v_' + m] = enc(a.ev("([m,i])=>__veh(m,i)", [m, c]), 260, 84, True)
print([e for e in a.err if 'GL Driver' not in e][:3]); a.close()
open(P, 'w', encoding='utf-8').write('/* 自動產生：tools/face/bake.py。角色大頭貼和座駕的立體小圖 */\nwindow.FACE = ' + json.dumps(O, separators=(',', ':')) + ';\n'); print(len(O), '張', os.path.getsize(P) >> 10, 'KB')
