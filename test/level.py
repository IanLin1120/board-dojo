"""看下方地圖：不管看哪裡，建築都要站直；放手後自動移到地標正中間、轉到正面；自己轉過方向就保留。level.py [地圖] [l]"""
import sys; from h import App; from PIL import Image
m=sys.argv[1] if len(sys.argv)>1 else 'tpe'; L=len(sys.argv)>2; W,H=(732,356) if L else (356,732)
a=App(W,H,scale=2); a.ev("S.voice=false;S.sound=false;IDB.del('kv','mo:save');0"+(";S.ori={mo:'l'};ORI.set(1);0" if L else "")); a.ev("m=>{MO.start({map:m,lap:20,dice:2,np:4,lv:2,catch:1})}",m); a.wait(6000); a.ev("()=>{MO.tok++;MO.turn=async()=>{}}"); a.tap('[data-m=sv]'); a.wait(2500)
ST="""()=>{const Z=MO.Z,v=MO.sv,R=GEO.rg,k=v.k,x=Z.tgt.x/k,z=Z.tgt.z/k,n=new THREE.Vector3(x,Math.sqrt(R*R-x*x-z*z),z).normalize(),c=Z.cam;c.updateMatrixWorld();const p=Z.tgt.clone().project(c),q=Z.tgt.clone().addScaledVector(n,.5).project(c),as=c.aspect,ang=Math.atan2((q.x-p.x)*as,q.y-p.y)*57.3;const Q=Z.geo.userData.lms;let d=1e9,b=0;Q.forEach((e,i)=>{const h=Math.hypot(e[0]*k-Z.tgt.x,e[1]*k-Z.tgt.z);if(h<d){d=h;b=i}});return {歪幾度:+ang.toFixed(2),離最近地標:+d.toFixed(2),跟正面差:+((MO.ry-Q[b][2])*57.3).toFixed(1),地標:b,縮放:+MO.zm.toFixed(2)}}"""
F=[]
def sh(n): a.shot(n); F.append('/tmp/s_%s.png'%n)
print('全局',a.ev(ST))
for i in range(5): a.tap('[data-m=zin]'); a.wait(120)
a.wait(3500); print('放大後',a.ev(ST)); sh('lv0')
N=a.ev("MO.Z.geo.userData.lms.length")
for i in (1,N//2,N-1):
    a.ev("i=>{const q=MO.Z.geo.userData.lms[i],k=MO.sv.k;MO.man.x=q[0]*k+.35;MO.man.z=q[1]*k-.3;MO.sv.tq=performance.now();MO.sv.go=0}",i); a.wait(9000); print("滑到地標",i,a.ev(ST)); sh('lv%d'%len(F))
# 真的用手指拖到很旁邊
cx,cy=W*.45,H*.62
for _ in range(3): a.pg.mouse.move(cx,cy); a.pg.mouse.down(); a.pg.mouse.move(cx+60,cy+70,steps=5); a.pg.mouse.up(); a.wait(120)
a.wait(5000); print("用手指拖過去",a.ev(ST)); sh('lv4')
a.ev("()=>{MO.turnBy(1.2)}"); a.wait(1500); r=a.ev(ST); print('自己轉 69 度之後保留',r); a.tap('[data-m=sv]'); a.wait(1500); print('離開後鏡頭',a.ev("MO.Z.cam.up.toArray()"),[e[:260] for e in a.err if 'GL Driver' not in e][:4]); a.close()
w,h=(300,617) if not L else (500,243); c=Image.new('RGB',(w*len(F) if not L else w*3,h if not L else h*2))
for i,f in enumerate(F): c.paste(Image.open(f).convert('RGB').resize((w,h)),((i*w,0) if not L else (i%3*w,i//3*h)))
c.save('/tmp/s_c.jpg',quality=88)
