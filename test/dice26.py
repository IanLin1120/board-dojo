"""骰子粉霧圖案：三十位角色在白天的樣子（/tmp/s_dc.jpg），以及一個角色從流出到成形的過程（/tmp/s_dg.jpg）。dice26.py 日夜 [地圖]"""
import sys; from vt import VA; from hud import MK; from PIL import Image
dn=float(sys.argv[1]) if len(sys.argv)>1 else .3; mp=sys.argv[2] if len(sys.argv)>2 else 'tw'
a=VA(560,420,scale=1); a.ev("S.voice=false;S.sound=false;S.ori={mo:'l'};ORI.set(1);0"); a.ev(MK.replace("dice:2}","dice:2,bz:28,sh:'ring'}"),[mp,dn,'']); a.wait(4500); a.on(); a.step(500)
a.ev("()=>{document.querySelectorAll('.moPs,.moH,.moZ,.moB,.moT,.moMs,.mtC,.moRdL').forEach(e=>e.style.visibility='hidden');MO.fp=0;MO.g.turn=0;MO.focus(0);MO.vIns=()=>[0,0,0,0]}"); a.step(1500,50)
PUT="""([id,n])=>{const Z=MO.Z,g=MO.g;g.turn=0;g.P[0].id=id;const m=MO.diceMat(id),d=Z.D[0].G.position,yw=Z.yaw,sx=-Math.cos(yw),sz=Math.sin(yw),vx=Math.sin(yw),vz=Math.cos(yw);Z.dice.forEach((e,j)=>{e.material=m;e.visible=j<n;e.position.set(d.x-vx*.78+sx*(j?.34:-.34)*(n-1),d.y+.5,d.z-vz*.78+sz*(j?.34:-.34)*(n-1));e.rotation.set(j?-1.57:0,0,j?0:1.57);e.rotateOnWorldAxis(new THREE.Vector3(0,1,0),yw+(j?.3:-.3))});if(Z.dAu)Z.dAu.userData.on=0}"""
def shot(f):
    a.ev("()=>{MO.Z.dice.forEach(d=>d.visible=d.visible);window.__T&&__T.dr&&__T.dr()}"); a.pg.screenshot(path=f); return Image.open(f).convert('RGB').crop((110,70,450,350))
ids=a.ev("CAST.map(c=>c.id)"); F=[]
for i in ids: a.ev(PUT,[i,2]); a.step(2100,60); F.append(shot('/tmp/s_dcx.png'))
s=Image.new('RGB',(8*232,4*194),'#333')
for i,c in enumerate(F): s.paste(c.resize((230,189)),((i%8)*232,(i//8)*194))
s.save('/tmp/s_dc.jpg',quality=88); G=[]
for i,n in (('man',2),('wu',1)):
    a.ev(PUT,[i,n]); 
    for k in range(7): a.step(230,30); G.append(shot('/tmp/s_dcx.png'))
s=Image.new('RGB',(7*262,2*218),'#333')
for i,c in enumerate(G): s.paste(c.resize((260,214)),((i%7)*262,(i//7)*218))
s.save('/tmp/s_dg.jpg',quality=88); print([e[:300] for e in a.err if 'GL Driver' not in e and 'willRead' not in e][:4]); a.close()
