"""骰子轉動有沒有突然跳一下：每秒 60 格、同一次擲骰，量每一格轉了幾度、和上一格差多少。DIST=舊版資料夾 可比較"""
import sys; from h import App
a=App(412,892,scale=1); a.ev("()=>{IDB.del('kv','mo:save');S.sound=false;S.voice=false;saveS();0}")
a.ev("()=>{MO.start({map:'tw',lap:40,dice:2,np:4,lv:3,catch:1,bz:28,sh:''})}"); a.pg.wait_for_function("MO.Z&&MO.Z.on&&MO.rq",timeout=240000); a.wait(4000)
R=a.ev("""async()=>{const Z=MO.Z,g=MO.g,an=MO.anim,w=MO.w;g.turn=g.P.findIndex(p=>p.i===MO.mine());const p=g.P[g.turn],out=[];MO.fxA=()=>{};MO.w=async()=>{};
for(const id of ['gin','man','dj','yo','jun'])for(let n=0;n<6;n++)for(const h of MO.dcHold?[0,1]:[0]){p.id=id;let F,ms;MO.anim=(m,f)=>{ms=m;F=f;return new Promise(()=>{})};if(h){MO.dcHold(p,2);for(let i=0;i<20;i++){Z.t+=1/60;MO.vtick()}}const q0=Z.dice[0].quaternion.clone(),p0=Z.dice[0].position.clone();const D=[1+n%6,6-n%6];MO.dice(D);for(let i=0;i<200&&!F;i++)await new Promise(r=>setTimeout(r,20));const N=Math.round(ms/1000*60),d=Z.dice[0];let lq=null,la=null,mx=0,mj=0,lp=null,lv=null,mp=0,st=0;for(let i=0;i<=N;i++){F(i/N);const q=d.quaternion.clone();if(i===0&&h)st=[q.angleTo(q0)*57.3,d.position.distanceTo(p0)];if(lq){const a=q.angleTo(lq)*57.3;mx=Math.max(mx,a);if(la!=null)mj=Math.max(mj,Math.abs(a-la));la=a}lq=q}
/* 停下時朝上的點數 */const up=new THREE.Vector3(0,1,0).applyQuaternion(d.quaternion.clone().invert()),fc=[[1,0,0,3],[-1,0,0,4],[0,1,0,1],[0,-1,0,6],[0,0,1,2],[0,0,-1,5]].sort((a,b)=>(b[0]*up.x+b[1]*up.y+b[2]*up.z)-(a[0]*up.x+a[1]*up.y+a[2]*up.z))[0][3];out.push([id,h,mx,mj,la,st,fc===D[0]])}return out}""")
bad=0
for id in ('gin','man','dj','yo','jun'):
    for h in (0,1):
        L=[r for r in R if r[0]==id and r[1]==h]
        if not L: continue
        mj=max(r[3] for r in L); st=max((r[5][0] for r in L if h),default=0); sp=max((r[5][1] for r in L if h),default=0); ok=all(r[6] for r in L); bad+=mj>12 or not ok or st>1 or sp>.01
        print(id,'手上搖了再丟' if h else '直接丟','每格最多轉',round(max(r[2] for r in L),1),'度；相鄰兩格最多差',round(mj,1),'度；最後一格',round(max(r[4] for r in L),1),'度；接手時差',round(st,1),'度',round(sp,3),'點數',"對" if ok else "錯")
print('✅ 沒有突然跳動' if not bad else '❌ 有跳動'); a.close(); sys.exit(bool(bad))
