"""骰子：每位角色白天、晚上的樣子，量點數對比和過曝比例。dice25.py 日夜(.3 白天 .8 晚上)"""
import sys; from vt import VA; from hud import MK; from PIL import Image, ImageDraw
dn=float(sys.argv[1]) if len(sys.argv)>1 else .3
a=VA(640,360,scale=1.5); a.ev("S.voice=false;S.sound=false;S.moCam={d:.5,el:.6};S.ori={mo:'l'};ORI.set(1);0"); a.ev(MK.replace("dice:2}","dice:2,bz:28,sh:'ring'}"),['us',dn,'']); a.wait(4000); a.on(); a.step(500)
a.ev("()=>{document.querySelectorAll('.moPs,.moH,.moZ,.moB,.moT,.moMs').forEach(e=>e.style.visibility='hidden');MO.fp=0;MO.g.turn=0;MO.focus(0);MO.Z.D.forEach(d=>d.G.visible=false);MO.Z.V.forEach(v=>v&&(v.visible=false))}"); a.step(1500,50)
ids=a.ev("CAST.map(c=>c.id)"); F=[]; rep=[]
for id in ids:
    a.ev("""id=>{const Z=MO.Z,g=MO.g;g.P[0].id=id;const m=MO.diceMat(id),d=Z.D[0].G.position,Q=[[0,0,Math.PI/2],[-Math.PI/2,0,0]];Z.dice.forEach((e,j)=>{e.material=m;e.visible=true;e.position.set(d.x+(j?.34:-.34),1.25,d.z);e.rotation.set(j?-1.57:0,0,j?0:1.57);e.rotateOnWorldAxis(new THREE.Vector3(0,1,0),j?.5:-.35)});if(Z.D[0].G)Z.D[0].G.visible=false;Z.V.forEach(v=>v&&(v.visible=false))}""",id); a.step(420,40)
    a.ev("()=>{MO.Z.V.forEach(v=>v&&(v.visible=false));MO.Z.D.forEach(d=>d.G.visible=false);MO.Z.dice.forEach(d=>d.visible=true);window.__T&&__T.dr&&__T.dr()}"); f=f'/tmp/s_dc{id}.png'; a.pg.screenshot(path=f); im=Image.open(f).convert('RGB'); W,H=im.size
    b=a.ev("""()=>{const Z=MO.Z,v=new THREE.Vector3();let m=[1e9,-1e9,1e9,-1e9];Z.dice.forEach(d=>{for(const x of [-.3,.3])for(const y of [-.3,.3])for(const z of [-.3,.3]){v.set(d.position.x+x,d.position.y+y,d.position.z+z).project(Z.cam);const X=(v.x+1)/2,Y=(1-v.y)/2;m=[Math.min(m[0],X),Math.max(m[1],X),Math.min(m[2],Y),Math.max(m[3],Y)]}});return m}""")
    c=im.crop((int(b[0]*W)-26,int(b[2]*H)-26,int(b[1]*W)+26,int(b[3]*H)+26)); px=list(c.resize((90,60)).getdata()); wh=sum(1 for p in px if min(p)>=248)/len(px); k=a.ev("id=>MO.diceF(id).k",id); rep.append((id,round(k,1),round(wh*100,1))); F.append((id,c.resize((190,int(190*c.height/c.width)))))
print('對比最低',sorted(rep,key=lambda r:r[1])[:5],'死白比例最高%',sorted(rep,key=lambda r:-r[2])[:6]); print([e[:300] for e in a.err if 'GL Driver' not in e and 'willRead' not in e][:4]); a.close()
h=max(c.height for _,c in F); s=Image.new('RGB',(8*194,((len(F)+7)//8)*(h+4)),'#333'); 
for i,(id,c) in enumerate(F): s.paste(c,((i%8)*194,(i//8)*(h+4)))
s.save('/tmp/s_dc.jpg',quality=90)
