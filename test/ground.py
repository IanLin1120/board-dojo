"""看底下地圖：真的點兩下每個地標，確認飛過去的角度，並檢查輪到下一位時鏡頭有沒有自己動。
ground.py 地圖,… [每張幾個地標] [時間]；拍成 /tmp/s_gd.jpg"""
import sys
from vt import VA, sheet; from hud import MK
mks=(sys.argv[1] if len(sys.argv)>1 and sys.argv[1]!='all' else 'tw,tpe,jp,kr,cn,eu,us,sea,af,au,vc').split(','); N=int(sys.argv[2]) if len(sys.argv)>2 else 3; dn=float(sys.argv[3]) if len(sys.argv)>3 else .18; F=[]
for mk in mks:
    a=VA(356,732,scale=1.6); a.ev("S.voice=false;S.sound=false;0"); a.ev(MK,[mk,dn,'']); a.wait(4500); a.on(); a.ev("MO.svOn();0"); a.step(1500)
    n=a.ev("MO.Z.geo.userData.lms.length"); st=max(1,n//N)
    for i in range(N):
        j=(i*st+(1 if n>N else 0))%n; a.ev("""j=>{const Z=MO.Z,q=Z.geo.userData.lms[j],k=Z.geoK;MO.zm=1;MO.man=null;0}""",j); a.step(700)
        a.ev("""j=>{const Z=MO.Z,p=Z.geo.userData.lms[j],q=GEO.fl(Z.geoGeo,p[0],p[1]),k=Z.geoK;MO.svDown(q[0]*k+.2,q[1]*k+.1)}""",j); a.step(1500); F.append(a.pic(f'gd_{mk}{i}'))
    c0=a.ev("[...MO.Z.cam.position.toArray(),MO.Z.yaw]"); a.ev("(()=>{MO.focus(2);MO.home();MO.shot&&MO.shot(new THREE.Vector3(3,0,3),4,3000)})()"); a.step(1800); c1=a.ev("[...MO.Z.cam.position.toArray(),MO.Z.yaw]")
    print(mk,'地標',n,'輪到下一位、發生天災後鏡頭移動',round(max(abs(x-y) for x,y in zip(c0,c1)),4),[e[:200] for e in a.err if 'GL Driver' not in e][:3],flush=True); a.close()
sheet(F,'/tmp/s_gd.jpg',N*2 if len(mks)>1 else N,330)
