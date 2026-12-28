"""擲骰順不順：從放手到骰子停下再多 0.6 秒，每一格花多久、哪個動作最花時間（CPU 放慢 4 倍、不真的畫）。dice35.py [次數] [地圖]；DIST=舊版資料夾 可比較"""
import sys; from h import App
num=int(sys.argv[1]) if len(sys.argv)>1 else 12; mp=sys.argv[2] if len(sys.argv)>2 else 'tw'
KEEP=sys.argv[3] if len(sys.argv)>3 else '0'  # 清理時間（毫秒）：設小一點可以模擬「過很久才又輪到他」
I="""(()=>{const P=WebGL2RenderingContext.prototype;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','drawRangeElements','clear'])P[k]=function(){};window.__ev=[];window.__on=0;window.__t0=0;window.__kp=0;
const add=(n,d)=>{if(__on&&d>.4)__ev.push([n,d,__fr.length,performance.now()-__t0])};window.__add=add;
for(const k of ['linkProgram','texImage2D','texSubImage2D','texStorage2D','generateMipmap','bufferData','getProgramParameter']){const f=P[k];P[k]=function(...a){const t=performance.now(),r=f.apply(this,a);add('gl.'+k,performance.now()-t);return r}}
const ce=document.createElement.bind(document);window.__cv=0;document.createElement=(n,...a)=>{if(__on&&n==='canvas')__cv++;return ce(n,...a)};
const c2=CanvasRenderingContext2D.prototype;for(const k of ['fillText','strokeText','drawImage','getImageData']){const f=c2[k];c2[k]=function(...a){const t=performance.now(),r=f.apply(this,a);add('2d.'+k,performance.now()-t);return r}}
const h=Object.getOwnPropertyDescriptor(Element.prototype,'innerHTML');Object.defineProperty(Element.prototype,'innerHTML',{get:h.get,set(v){const t=performance.now();h.set.call(this,v);add('innerHTML '+(this.className||this.tagName),performance.now()-t)}});
const gb=Element.prototype.getBoundingClientRect;Element.prototype.getBoundingClientRect=function(){const t=performance.now(),r=gb.call(this);add('排版（量位置）',performance.now()-t);return r};for(const k of ['offsetHeight','offsetWidth']){const d=Object.getOwnPropertyDescriptor(HTMLElement.prototype,k);Object.defineProperty(HTMLElement.prototype,k,{get(){const t=performance.now(),r=d.get.call(this);add('排版（量大小）',performance.now()-t);return r}})}for(const k of ['clientWidth','clientHeight']){const d=Object.getOwnPropertyDescriptor(Element.prototype,k);Object.defineProperty(Element.prototype,k,{get(){const t=performance.now(),r=d.get.call(this);add('排版（量大小）',performance.now()-t);return r}})}
const r=window.requestAnimationFrame.bind(window);window.__fr=[];let last=0,cur=null;window.requestAnimationFrame=cb=>r(t=>{const a=performance.now();if(t!==last){cur={gap:last?t-last:0,js:0,on:__on};last=t;if(__on)__fr.push(cur)}cb(t);cur.js+=performance.now()-a})})()"""
EXT=open('ext34.js').read(); a=App(412,892,scale=1,init=EXT+";"+I); a.ev("()=>{IDB.del('kv','mo:save');S.voice=true;S.sound=true;S.nxSec='0';saveS();0}")
a.ev("m=>{MO.start({map:m,lap:40,dice:2,np:4,lv:3,catch:1,bz:28,sh:''})}",mp); a.pg.wait_for_function("MO.Z&&MO.Z.on",timeout=60000); a.wait(5000)
a.ev("""()=>{const st=[];const w=(o,nm)=>{for(const k of Object.keys(o)){let f;try{f=o[k]}catch(e){continue}if(typeof f!=='function'||/^class/.test(Function.prototype.toString.call(f)))continue;try{o[k]=Object.assign(function(...a){const t=performance.now();st.push(0);try{return f.apply(this,a)}finally{const d=performance.now()-t,c=st.pop();if(st.length)st[st.length-1]+=d;if(d-c>.8)__add(nm+'.'+k,d-c)}},f)}catch(e){}}};w(MO,'MO');w(T3,'T3');w(M3,'M3');w(GEO,'GEO');w(MT,'MT');w(Vo,'Vo');w(Sfx,'Sfx');w(MOD,'MOD');w(FAIR,'FAIR');w(MO.Z.r,'renderer');
window.__R=[];if(%KEEP%)MO.swp.keep=%KEEP%;const dc=MO.dice;MO.dice=async function(D){const id=MO.g.P[MO.g.turn].id;const r=await dc.apply(this,arguments);await new Promise(q=>setTimeout(q,600));if(__on){__on=0;__R.push({id,fr:__fr.splice(0),ev:__ev.splice(0),cv:__cv});__cv=0}return r};
const ask=MO.ask;setInterval(()=>{MO.afk=1;if(MO.rq){__fr.length=0;__ev.length=0;__cv=0;__t0=performance.now();__on=1;const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}},120);const ai=MO.aiItems;MO.aiItems=async function(){const r=await ai.apply(this,arguments);if(!__on){__fr.length=0;__ev.length=0;__cv=0;__t0=performance.now();__on=1}return r};0}""".replace("%KEEP%",KEEP))
cd=a.c.new_cdp_session(a.pg); cd.send('Emulation.setCPUThrottlingRate',{'rate':4})
a.pg.wait_for_function(f"__R.length>={num}",timeout=280000); R=a.ev("__R")
import collections
seen={}; T=collections.defaultdict(lambda:[0,0,0])
for i,x in enumerate(R):
    j=sorted(f['js'] for f in x['fr'][1:]) or [0]; n=len(j); md=j[n//2]; k=seen[x['id']]=seen.get(x['id'],0)+1; bad=[f for f in x['fr'][1:] if f['gap']>2.2*md and f['gap']>40]
    print(f"第{i+1:2d}次 {x['id']:5s} 這個角色第{k}次  {n:3d} 格  一般 {md:5.1f} ms  最久 {j[-1]:6.1f}  前三 {[round(v) for v in j[-3:]]}  畫布 {x['cv']}")
    if 'v' in sys.argv:
        for q in sorted(range(1,len(x['fr'])),key=lambda q:-x['fr'][q]['js'])[:3]:
            E=sorted([(round(d,1),n) for n,d,fi,t in x['ev'] if fi==q+1 and n not in('renderer.render','renderer.renderBufferDirect')],reverse=True)[:6]; t0=[round(t) for n,d,fi,t in x['ev'] if fi==q+1][:1]; print('        第',q,'格',round(x['fr'][q]['js']),'ms @',t0,E)
    for nme,d,*_ in x['ev']: t=T[(nme,'第一次' if k==1 else '之後')]; t[0]+=1; t[1]+=d; t[2]=max(t[2],d)
for ph in ('第一次','之後'):
    c=sum(1 for v in seen.values()) if ph=='第一次' else len(R)-len(seen); print('---',ph,'每次平均（CPU 慢 4 倍）')
    for (n0,p0),v in sorted(((k,v) for k,v in T.items() if k[1]==ph),key=lambda z:-z[1][1])[:22]: print(f"  {v[1]/max(1,c):7.1f} ms  {v[0]/max(1,c):5.1f} 次  最長 {v[2]:6.1f}  {n0}")
print('著色程式沒編好就用',a.ev("__b")); print([e[:200] for e in a.err if 'GL' not in e and 'willRead' not in e][:3]); a.close()
