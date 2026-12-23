"""鏡頭：神靈正面、天災水平、街景。cams.py [寬x高] [god,dis,sv] [地圖]"""
import sys; from vt import *; from hud import MK; from PIL import Image
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '356x732').split('x')); KS=(sys.argv[2] if len(sys.argv)>2 else 'god,dis,sv').split(','); mp=sys.argv[3] if len(sys.argv)>3 else 'tw'
a=VA(W,H,scale=1.4); a.ev(MK,[mp,.18,'']); a.wait(6500); a.on(); a.step(1500,50); F=[]
def shot(): a.ev("()=>{__T.dr()}"); f=f'/tmp/s_cm{len(F)}.png'; a.pg.screenshot(path=f); F.append(f)
def run(js,at):
    a.ev(js); t=0
    for m in at: a.step(m-t,33); t=m; shot()
LV="()=>{const Z=MO.Z,c=Z.cam,n=MO.upAt(Z.tgt.x,Z.tgt.z),r=new THREE.Vector3(1,0,0).applyQuaternion(c.quaternion);return +(Math.asin(r.dot(Z.tgt.y<.5?n:new THREE.Vector3(0,1,0)))*57.3).toFixed(2)}"
if 'god' in KS:
    for good,k in ((1,'jesus'),(0,'reaper'),(0,'yama'),(1,'angel')):
        a.ev("async k=>{MO.gdN[1]=k;MO.gdN[0]=k;await MO.gdGet(k)}",k); a.wait(300); run("(()=>{MO.gdN={1:'%s',0:'%s'};MO.descend(%s).then(D=>window.__D=D).catch(e=>console.error(e.stack||e))})()"%(k,k,'true' if good else 'false'),[1000,3400]); a.ev("()=>{__D.go()}"); a.step(2600,50)
    run("(()=>{MO.gdN={1:'buddha'};MO.grace(1).catch(e=>console.error(e.stack||e))})()",[900,2300,4600]); a.step(2500,50)
if 'dis' in KS:
    for i,k in ((3,'quake'),(12,'wind'),(20,'meteor')): run(f"(()=>{{const g=MO.g;const x=g.T[{i}].t==='prop'?g.T[{i}]:g.T.find(y=>y.t==='prop'&&y.i>={i});MO.dv('{k}',[x],g.P[0]).catch(e=>console.error(e.stack||e))}})()",[1900]); print(k,'左右傾斜',a.ev(LV)); a.step(6000,60)
if 'sv' in KS:
    a.ev("()=>MO.svOn()"); a.step(1500,40); shot(); pts=[(.5,.45),(.35,.6),(.62,.5)]
    for x,y in pts:
        a.ev("([x,y])=>{const e={clientX:innerWidth*x,clientY:innerHeight*y};MO.svTap(e);MO.svTap(e)}",[x,y]); a.step(700,33); shot(); a.step(1500,33); shot(); print('街景',a.ev(LV),a.ev("()=>{const s=MO.sv.st;return s&&[s.x,s.z,s.y].map(v=>+v.toFixed(2))}")); a.ev("()=>MO.svLook(180,0)"); a.step(900,33); shot(); a.ev("()=>MO.svUp()"); a.step(1600,33)
print([e[:300] for e in a.err if 'GL Driver' not in e][:6]); a.close()
w=230 if W<H else 470; h=int(w*H/W); cl=8 if W<H else 4; c=Image.new('RGB',(w*min(cl,len(F)),h*((len(F)+cl-1)//cl)))
for i,f in enumerate(F): c.paste(Image.open(f).convert('RGB').resize((w,h)),(i%cl*w,i//cl*h))
c.save('/tmp/s_c.jpg',quality=88); print(c.size)
