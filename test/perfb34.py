"""每一格的時間花在哪一段（不放慢 CPU、不真的畫）。perfb34.py [地圖] [秒]"""
import sys,time; from h import App
mp=sys.argv[1] if len(sys.argv)>1 else 'tw'; sec=int(sys.argv[2]) if len(sys.argv)>2 else 20
I="""(()=>{const P=WebGL2RenderingContext.prototype;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','drawRangeElements','clear'])P[k]=function(){};})()"""
a=App(412,892,scale=1,init=I); a.ev("()=>{IDB.del('kv','mo:save');S.voice=false;S.sound=false;S.nxSec='0';saveS();0}")
a.ev("m=>{MO.start({map:m,lap:40,dice:2,np:4,lv:3,catch:1,bz:28,sh:''})}",mp); a.pg.wait_for_function("MO.Z&&MO.Z.on",timeout=60000); a.wait(3000)
a.ev("()=>{setInterval(()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}},200);0}"); a.wait(12000)
a.ev("""()=>{const T=window.__T={},N=window.__N={},w=(o,k,n)=>{const f=o[k];if(!f)return;o[k]=function(...a){const t=performance.now();try{return f.apply(this,a)}finally{T[n]=(T[n]||0)+performance.now()-t;N[n]=(N[n]||0)+1}}};
w(MO.Z.r,'render','render 全部');w(MO.Z.r.shadowMap,'render','└ 影子');w(MO,'tick3','tick3 全部');w(MO,'vtick','└ vtick');w(MO,'lifeTick','└ 街上的車和人');w(MO,'emTick','└ 粒子');w(MO,'lotTick','└ 房子牌子');w(MO,'nightTick','└ 夜燈');w(MO,'sky','└ 天空');w(MO,'heal','└ heal');w(MO,'cam','鏡頭');w(MO,'markTick','標示');w(T3,'pose','角色姿勢');w(MO,'size','size');w(MO,'draw','面板重畫');w(MO.Z.s,'updateMatrixWorld','└ 矩陣');0}""")
a.wait(sec*1000); r=a.ev("()=>{const n=__N['render 全部'];return [n,Object.entries(__T).map(([k,v])=>[k,+(v/n).toFixed(2),+(__N[k]/n).toFixed(2)]).sort((a,b)=>b[1]-a[1])]}"); print('格數',r[0])
for x in r[1]: print(f'{x[1]:6.2f} ms/格  {x[2]:5.2f} 次  {x[0]}')
print(a.ev("()=>{const m={};let n=0;MO.Z.s.traverse(o=>{n++;const k=o.type;m[k]=(m[k]||0)+1});return [n,m,MO.Z.r.info.render]}")); a.close()
