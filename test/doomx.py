"""世界末日親身體驗：虛擬時鐘逐格拍照。doomx.py 種類 [每格毫秒] [地圖] [l]"""
import sys,time,io,base64; from vt import *; from PIL import Image
k=sys.argv[1]; st=int(sys.argv[2]) if len(sys.argv)>2 else 500; mp=sys.argv[3] if len(sys.argv)>3 else 'tw'; land=len(sys.argv)>4
a=VA(scale=1.0,**({'w':732,'h':356} if land else {})); a.ev("IDB.del('kv','mo:save');S.voice=false;S.sound=false;0"); a.ev("m=>{MO.start({map:m,lap:20,dice:2,np:4,lv:2,catch:1})}",mp); a.wait(5000); a.on(); a.step(1500,50)
a.ev("()=>{MO.tok++;MO.turn=async()=>{};window.__H=[];IM.hap=(m,v)=>__H.push([Math.round((__T.t-window.__s0)),Math.round(m),+v.toFixed(2)]);window.__s0=__T.t;window.__done=0}"); a.ev("k=>{MO.doomFx(k).then(()=>window.__done=1).catch(e=>window.__done=''+e.stack)}",k); F=[]; t0=time.time()
for i in range(60):
    a.step(st,33); f=f'/tmp/dx_{i:02d}.jpg'; D=a.ev("(()=>{__T.pic();return [MO.Z.cv.toDataURL('image/jpeg',.9),IM.cv&&IM.on?IM.cv.toDataURL('image/png'):'',MO.Z.cv.style.transform]})()"); I=Image.open(io.BytesIO(base64.b64decode(D[0].split(',')[1]))).convert('RGB')
    if D[1]: o=Image.open(io.BytesIO(base64.b64decode(D[1].split(',')[1]))).convert('RGBA').resize(I.size); I.paste(o,(0,0),o)
    I.save(f,quality=85); F.append(f)
    if a.ev("__done"): break
print(k,mp,'格',len(F),'實際',round(time.time()-t0),'結束',str(a.ev("__done"))[:300],'還開著',a.ev("[IM.on,MO.el.classList.contains('imm'),document.querySelectorAll('.imL:not(.off)').length]"))
H=a.ev("__H"); print('震動次數',len(H),'最長',sorted([h[1] for h in H])[-4:]); print([e[:300] for e in a.err if 'GL Driver' not in e][:5]); a.close()
im=Image.open(F[0]); W=230 if not land else 440; h=round(W*im.height/im.width); C=8 if not land else 4; c=Image.new('RGB',(C*W,h*((len(F)+C-1)//C)))
for i,f in enumerate(F): c.paste(Image.open(f).convert('RGB').resize((W,h)),(i%C*W,i//C*h))
c.save('/tmp/s_c.jpg',quality=84); print(c.size)
