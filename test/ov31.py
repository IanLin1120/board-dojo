"""俯瞰：轉動時地圖中心有沒有固定、標示的針尖有沒有釘在格子上；滑動後換人會不會自己跳回去。ov31.py [寬x高] [地圖]"""
import sys; from h import App; from hud import MK; from vt import sheet
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '412x892').split('x')); m=sys.argv[2] if len(sys.argv)>2 else 'sea'; F=[]; bad=0
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,x if x!='' else '',flush=True); bad+=not c
a=App(W,H,scale=1.5); a.ev("S.voice=false;S.sound=false;S.ovTip=1;0"); a.ev(MK,[m,.18,'']); a.wait(6000)
def shot(n): f=f'/tmp/v31/ov_{n}_{W}.png'; a.pg.screenshot(path=f); F.append(f)
a.tap('[data-m=view]'); a.wait(2600); shot('0')
C="""()=>{const Z=MO.Z,v=new THREE.Vector3(0,.9,0).project(Z.cam),A=MO.area(),W=Z.w,H=Z.h,c=[(v.x+1)/2*W,(1-v.y)/2*H];const P=[...document.querySelectorAll('.moMk .pn')].map(e=>{const t=e.style.transform.match(/translate3d\\(([-\\d.]+)px,\\s*([-\\d.]+)px/);const i=+e.dataset.i,p=i<0?0:MO.g.P[i].pos,q=i<0?{x:MO.L.P[0][0],z:MO.L.P[0][1],y:MO.gy(0)-.06}:{x:Z.D[i].G.position.x,z:Z.D[i].G.position.z,y:MO.g.P[i].cell?.92:MO.gy(p)-.06};v.set(q.x,q.y,q.z).project(Z.cam);return t?Math.hypot(+t[1]-(v.x+1)/2*W,+t[2]-(1-v.y)/2*H):99});const O=MO.allPts().map(p=>{v.set(...p).project(Z.cam);return [(v.x+1)/2*W,(1-v.y)/2*H]});return {c,mid:[(A[0]+A[1])/2,(A[2]+A[3])/2],pin:Math.max(...P),out:O.filter(o=>o[0]<A[0]-2||o[0]>A[1]+2||o[1]<A[2]-2||o[1]>A[3]+2).length,yaw:Z.yaw,f:Z.oF,A}}"""
r0=a.ev(C); print('中心',[round(x) for x in r0['c']],'可看範圍中央',[round(x) for x in r0['mid']],'範圍',[round(x) for x in r0['A']]); ok('地圖中心在可看範圍的正中央（左右）',abs(r0['c'][0]-r0['mid'][0])<4); ok('整張地圖都看得到',r0['out']==0,r0['out'])
# 用一根手指左右滑，過程中一直量
cx,cy=int(r0['c'][0]),int(r0['c'][1])+60; D=[]; Pn=[]
for s in range(4):
    a.pg.mouse.move(cx-120,cy); a.pg.mouse.down()
    for i in range(12): a.pg.mouse.move(cx-120+i*20,cy); a.wait(40); r=a.ev(C); D.append(max(abs(r['c'][0]-r0['c'][0]),abs(r['c'][1]-r0['c'][1]))); Pn.append(r['pin'])
    a.pg.mouse.up(); a.wait(1500); r=a.ev(C); D.append(max(abs(r['c'][0]-r0['c'][0]),abs(r['c'][1]-r0['c'][1]))); Pn.append(r['pin']); ok(f'第 {s+1} 次滑動後整張看得到',r['out']==0,[r['out'],round(r['yaw'],2),round(r['f'])]); shot(f'r{s}')
ok('轉動時地圖中心最多跑掉幾點',max(D)<3,round(max(D),2)); ok('針尖和腳下的差距',max(Pn)<1.5,round(max(Pn),2)); ok('真的有轉',abs(a.ev("MO.ry"))>.3,round(a.ev("MO.ry"),2))
# 換人
a.ev("MO.g.turn=2;MO.focus(2);MO.catchUp(2);MO.draw();0"); a.wait(1500); ok('俯瞰時換人不會跳走',a.ev("MO.view")=='a')
a.tap('[data-m=ovx]'); a.wait(2000); ok('按「回到目前的角色」會回去',a.ev("MO.view==='f'&&!MO.hd&&!MO.man")); 
# 跟著人的時候拖開
a.pg.mouse.move(W*.5,H*.55); a.pg.mouse.down()
for i in range(10): a.pg.mouse.move(W*.5-i*12,H*.55+i*8); a.wait(30)
a.pg.mouse.up(); a.wait(700); p0=a.ev("[MO.Z.tgt.x,MO.Z.tgt.z]"); ok('拖開之後記住位置',a.ev("MO.hd")=='m')
a.ev("(async()=>{MO.g.turn=3;MO.focus(3);await MO.catchUp(3);MO.draw();await MO.behind(MO.g.P[3],0,async()=>{await sleep(300)});})()"); a.wait(1800); p1=a.ev("[MO.Z.tgt.x,MO.Z.tgt.z]"); ok('換下一位、走路時畫面停在原地',abs(p0[0]-p1[0])+abs(p0[1]-p1[1])<.05,[round(x,2) for x in p0+p1]); shot('hold')
a.ev("MO.view='a';MO.evOn=1;0"); a.wait(500); a.ev("MO.view='f';MO.evOn=0;0"); a.wait(900); p2=a.ev("[MO.Z.tgt.x,MO.Z.tgt.z,MO.hd]"); ok('特別事件演完，回到自己看的地方',abs(p0[0]-p2[0])+abs(p0[1]-p2[1])<.3,p2)
a.tap('[data-m=me3]'); a.wait(3500); ok('按定位鍵回到目前的玩家',a.ev("!MO.man&&!MO.hd&&MO.camAim(MO.g.turn).d<2"),a.ev("MO.camAim(MO.g.turn).d")); shot('back')
print([e[:200] for e in a.err if 'GL Driver' not in e][:4],'問題',bad); sheet(F,f'/tmp/v31/ov_{W}.jpg',4 if H>W else 2,440 if H>W else 890); a.close()
