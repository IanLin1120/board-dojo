"""搭乘特寫：飛機、火車、高鐵、救護車、警車、幽浮裡的角色。seat.py [角色,角色]"""
import sys; from vt import *; from PIL import Image
ids=(sys.argv[1] if len(sys.argv)>1 else 'wu,yue,bo').split(','); F=[]
a=VA(420,420,scale=1.6); a.ev("S.voice=false;S.sound=false;IDB.del('kv','mo:save');0"); a.ev("L=>{MO.crew=()=>L.concat(['man','gin','jun','mi'].filter(x=>!L.includes(x))).slice(0,4);MO.start({map:'tw',lap:20,dice:2,np:4,lv:2,catch:1})}",ids); a.wait(6000); a.on(); a.step(2500,50); a.ev("()=>{MO.tok++;MO.turn=async()=>{};document.querySelectorAll('#mo7>*:not(canvas)').forEach(e=>e.style.visibility='hidden')}")
VIEW="""([az,el,r])=>{const Z=MO.Z,d=Z.D[0],p=d.G.position.clone();p.y+=.25;const c=Z.cam;if(c.view)c.clearViewOffset();c.fov=30;c.aspect=1;c.near=.05;c.updateProjectionMatrix();const y=d.G.rotation.y+az;c.position.set(p.x+Math.sin(y)*Math.cos(el)*r,p.y+Math.sin(el)*r,p.z+Math.cos(y)*Math.cos(el)*r);c.up.set(0,1,0);c.lookAt(p);Z.r.setSize(420,420,false);__T.dr();return Z.cv.toDataURL('image/jpeg',.9)}"""
import base64,io
def cap(n,js,at):
    a.ev("()=>{MO.cam=()=>{}}"); a.ev(js); t=0
    for ms in at:
        a.step(ms-t,33); t=ms
        for az,el in ((.7,.35),(1.57,.12)): D=a.ev(VIEW,[az,el,3.4]); F.append(Image.open(io.BytesIO(base64.b64decode(D.split(',')[1]))).convert('RGB').resize((300,300)))
    a.step(6000,33); print(n)
KS=sys.argv[2].split(',') if len(sys.argv)>2 else ['air','rail','hsr','ufo','amb','pol','lab']
J="()=>{const p=MO.g.P[0];p.pos=%d;MO.focus(0);MO.fp=0;%s}"; H="const g=MO.g,Q=g.T.filter(x=>x.t==='hx'||x.t==='jx');"
for k in KS:
    if k in('air','rail','hsr'): cap(k,J%(0,f"MO.rideFx(p,0,{12 if k=='air' else 8},'{k}').catch(e=>console.error(e))"),[900,1600])
    if k=='ufo': cap(k,J%(0,"MO.dvUfo(p).catch(e=>console.error(e))"),[1900,2500,3700,4300])
    if k in('amb','pol'): cap(k,"()=>{const p=MO.g.P[0],c='%s';p.pos=5;const[x,z]=MO.spot(0,5),d=MO.Z.D[0];d.G.position.x=x;d.G.position.z=z;MO.fp=0;const to=Math.max(0,MO.g.T.findIndex(t=>t.t===(c==='hosp'?'hx':'jx')));p.pos=to;p.cell=c;MO.jump(0,to,c==='hosp'?'🚑':'🚓').then(()=>{delete p.cell}).catch(e=>console.error(e.stack||e))}"%('hosp' if k=='amb' else 'jail'),[1500,1950,2700,3300,4000,4500])
    if k=='lab': cap(k,"()=>{const p=MO.g.P[0];p.cell='lab';MO.labIn(p).then(()=>{delete p.cell}).catch(e=>console.error(e.stack||e))}",[700,1500,2100])
print([e[:300] for e in a.err if 'GL Driver' not in e][:5]); a.close()
c=Image.new('RGB',(4*300,300*((len(F)+3)//4)))
for i,f in enumerate(F): c.paste(f,(i%4*300,i//4*300))
c.save('/tmp/s_c.jpg',quality=88)
