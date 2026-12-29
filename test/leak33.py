"""環遊地王玩久了會不會越來越重：整局正常玩（虛擬時鐘，每半秒真的畫一次），每 30 秒記一次——
幾何、貼圖、著色程式、場景物件、畫面指令、三角形、每格迴圈數、計時器、DOM、監聽器、記憶體、每格 JS 時間。leak33.py [地圖] [虛擬分鐘] [圈數] [s=開聲音]"""
from vt import *; import sys,time
mp=sys.argv[1] if len(sys.argv)>1 else 'tw'; mins=float(sys.argv[2]) if len(sys.argv)>2 else 12; lap=int(sys.argv[3]) if len(sys.argv)>3 else 20; snd=len(sys.argv)>4
a=VA(scale=.5); a.ev("IDB.del('kv','mo:save');S.voice=false;S.sound=%s;S.nxSec='0';S.moSp='mid';0"%('true' if snd else 'false'))
cdp=a.pg.context.new_cdp_session(a.pg)
a.ev("([m,l])=>{MO.start({map:m,lap:l,dice:2,np:4,lv:3,catch:1,bz:28})}",[mp,lap]); a.wait(6000); a.on()
a.ev("""()=>{const Z=MO.Z,r0=__T.r0;let n=0;window.__ms=[0,0];window.__o={};Z.r.render=(s,c)=>{n++;if(n%10===0){Z.r.info.reset&&0;r0(s||Z.s,c||Z.cam)}};
const fr=__T.step;/* 每格 JS 花多久 */const R=window.requestAnimationFrame;window.requestAnimationFrame=f=>R(t=>{const a=Date.now();const p=performance.timeOrigin;f(t)});
window.__snap=()=>{const Z=MO.Z,i=Z.r.info;let all=0,vis=0,pts=0,lt=0,mats=new Set(),geo=new Set();Z.s.traverse(e=>{all++;if(e.isLight)lt++;if(e.isMesh||e.isPoints||e.isLine||e.isSprite){if(e.material)[].concat(e.material).forEach(m=>mats.add(m.uuid));if(e.geometry)geo.add(e.geometry.uuid);let v=1,p=e;while(p){if(!p.visible){v=0;break}p=p.parent}vis+=v}});__T.pic();return {geo:i.memory.geometries,tex:i.memory.textures,prog:i.programs.length,obj:all,vis,top:Z.s.children.length,mat:mats.size,sg:geo.size,lt,call:i.render.calls,tri:Math.round(i.render.triangles/1000),raf:__T.r.length,tm:__T.s.length,dom:document.querySelectorAll('*').length,mdom:MO.el?MO.el.querySelectorAll('*').length:0,lap:MO.g?MO.g.P.map(p=>p.laps).join('/'):'',fx:Object.keys(Z).filter(k=>Array.isArray(Z[k])&&Z[k].length>20).map(k=>k+Z[k].length).join(' ')}}}""")
AF="()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}}"; a.ev(AF); t0=time.time(); last=None
def heap():
    cdp.send('HeapProfiler.collectGarbage'); c=cdp.send('Memory.getDOMCounters'); h=cdp.send('Runtime.getHeapUsage'); return round(h['usedSize']/1e6,1),c['nodes'],c['jsEventListeners']
for s in range(int(mins*2)+1):
    if s:
        t1=time.time()
        for _ in range(15): a.step(2000,50); a.ev(AF)
        dt=round(time.time()-t1,1)
    else: dt=0
    if a.ev("!MO.g||!!MO.g.over"): print('結束',s*30); break
    r=a.ev("__snap()"); print(s*30,'秒',{**r},'heap/nodes/lis',heap(),'實際',dt,flush=True)
print([e[:300] for e in a.err if 'GL Driver' not in e and 'willRead' not in e][:6]); a.close()
