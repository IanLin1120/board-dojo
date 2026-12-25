"""3D 骰子模型。dice27.py look [角色…]：近看模型（正面、轉一點、側面）→ /tmp/v27/look*.jpg；dice27.py play [日夜] [地圖] [寬x高]：在牌局裡看"""
import sys,os; from vt import VA; from hud import MK; from PIL import Image,ImageDraw
os.makedirs('/tmp/v27',exist_ok=True); md=sys.argv[1] if len(sys.argv)>1 else 'look'
if md=='look':
    a=VA(420,420,scale=1); a.ev("S.voice=false;S.sound=false;0"); a.ev(MK,['tw',.3,'']); a.wait(4000); a.on(); a.step(400)
    a.ev("()=>{const Z=MO.Z;const c=document.createElement('canvas');const S=window.__S=new THREE.Scene();S.background=new THREE.Color('#cfe3ee');S.environment=Z.s.environment;S.environmentIntensity=Z.s.environmentIntensity;Z.s.children.filter(e=>e.isLight).forEach(l=>S.add(l.clone()));const C=window.__C=new THREE.PerspectiveCamera(30,1,.1,50);C.position.set(0,.9,4.4);C.lookAt(0,0,0);const G=window.__G=MO.diceAura();S.add(G);G.userData.p.visible=false;0}")
    ids=sys.argv[2:] or a.ev("CAST.map(c=>c.id)"); F=[]; inf=[]
    for i in ids:
        r=a.ev("id=>{const t=performance.now,D=__G.userData;try{MO.dmSet(D,id)}catch(e){return ''+e.stack}D.U.uR.value=1;D.U.uT.value=.4;const k=MO.dmC[id];return [k.n,k.t]}",i); inf.append((i,r)); im=[]
        if isinstance(r,str): print(i,r[:300]); continue
        for yw in (0,-.62,1.5):
            d=a.ev("y=>{const Z=MO.Z,M=__G.userData.M;M.position.set(0,0,0);M.scale.setScalar(1);M.rotation.set(0,y,0);const h=Z.r.shadowMap.enabled;__T.r0(__S,__C);return Z.cv.toDataURL('image/jpeg',.93)}",yw); import base64,io; I=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB'); w=min(I.size); im.append(I.crop(((I.width-w)//2,(I.height-w)//2,(I.width+w)//2,(I.height+w)//2)).resize((250,250)))
        F.append((i,im))
    print(inf); print([e[:300] for e in a.err if 'GL Driver' not in e and 'willRead' not in e][:5]); a.close(); C=3
    for p in range(0,len(F),12):
        P=F[p:p+12]; s=Image.new('RGB',(C*760,((len(P)+C-1)//C)*256),'#333')
        for j,(i,im) in enumerate(P):
            for q,m in enumerate(im): s.paste(m,((j%C)*760+q*252,(j//C)*256))
            ImageDraw.Draw(s).text(((j%C)*760+6,(j//C)*256+4),i,fill='#000')
        s.save(f'/tmp/v27/look{p//12}.jpg',quality=90)
else:
    dn=float(sys.argv[2]) if len(sys.argv)>2 else .25; mp=sys.argv[3] if len(sys.argv)>3 else 'ck'; w,h=map(int,(sys.argv[4] if len(sys.argv)>4 else '412x892').split('x')); T=sys.argv[5].split(',') if len(sys.argv)>5 else ['hong','man','qian','hai']
    a=VA(w,h,scale=1.5); a.ev("S.voice=false;S.sound=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if w>h else "")); a.ev(MK,[mp,dn,'']); a.wait(4500); a.on(); a.step(600); F=[]
    for n,i in enumerate(T):
        a.ev("([t,i])=>{const g=MO.g;g.turn=t;g.P[t].id=i;MO.focus(t,true);MO.home&&MO.home();MO.draw()}",[0,i]); a.step(1500,50); a.ev("n=>{MO.dice(n%3===2?[4]:[3,5])}",n); L=[]; t=0
        for x in ((350,700,1050,1500,2300) if n==0 else (1500,2300)):
            a.step(x-t,33); t=x; a.ev("()=>{__T.dr()}"); a.pg.screenshot(path='/tmp/v27/p.png'); F.append(Image.open('/tmp/v27/p.png').convert('RGB'))
        a.step(2500,50)
    print(a.ev("[MO.Z.dAu.visible,Object.keys(MO.dmC)]"),[e[:300] for e in a.err if 'GL Driver' not in e and 'willRead' not in e][:5]); a.close(); C=6 if w<h else 3; W=300 if w<h else 620; H=round(W*F[0].height/F[0].width); s=Image.new('RGB',(C*(W+4),((len(F)+C-1)//C)*(H+4)),'#333')
    for i,m in enumerate(F): s.paste(m.resize((W,H)),((i%C)*(W+4),(i//C)*(H+4)))
    s.save('/tmp/v27/play.jpg',quality=88)
