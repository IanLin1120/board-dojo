"""環遊地王流暢度：顯示卡的繪圖指令全部略過，只量手機要算的部分（CPU 放慢 4 倍模擬手機）。每一格花多久、超過的比例、著色程式重新編譯幾次。perf34.py [秒] [地圖]；DIST=舊版資料夾 可比較"""
import sys,time; from h import App
sec=int((sys.argv+['50'])[1]) if len(sys.argv)>1 else 50; mp=sys.argv[2] if len(sys.argv)>2 else 'tw'; md=sys.argv[3] if len(sys.argv)>3 else ''
I="""(()=>{const P=WebGL2RenderingContext.prototype;window.__c={link:0,comp:0,tex:0,buf:0,draw:0};for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','drawRangeElements'])P[k]=function(){__c.draw++};const w=(k,n)=>{const f=P[k];P[k]=function(...a){__c[n]++;return f.apply(this,a)}};w('linkProgram','link');w('compileShader','comp');w('texImage2D','tex');w('texSubImage2D','tex');w('bufferData','buf');
const r=window.requestAnimationFrame.bind(window);window.__f=[];window.__iv=[];let cur=0,last=0;window.requestAnimationFrame=cb=>r(t=>{const a=performance.now();if(t!==last){if(last)__iv.push(t-last);last=t;cur=__f.push(0)-1}cb(t);__f[cur]+=performance.now()-a})})()"""
a=App(412,892,scale=2.6,init=I); a.ev("m=>{IDB.del('kv','mo:save');S.voice=false;S.sound=false;S.nxSec='0';S.moHd=m;S.gq={};S.gdv={};saveS();0}",md)
a.ev("m=>{MO.start({map:m,lap:40,dice:2,np:4,lv:3,catch:1,bz:28,sh:''})}",mp); a.pg.wait_for_function("MO.Z&&MO.Z.on",timeout=60000); a.wait(3000)
a.ev("()=>{setInterval(()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}},200);0}"); a.wait(15000)
cd=a.c.new_cdp_session(a.pg); cd.send('Emulation.setCPUThrottlingRate',{'rate':4})
prof='prof' in sys.argv
if prof: cd.send('Profiler.enable'); cd.send('Profiler.setSamplingInterval',{'interval':500}); cd.send('Profiler.start')
T=[]; G=[]
for k in range(max(1,sec//25)):
    a.ev("()=>{__f.length=0;__iv.length=0;for(const k in __c)__c[k]=0;0}"); a.wait(25000); q=a.ev("()=>{const n=__f.length,s=__f.slice().sort((x,y)=>x-y),p=v=>+s[Math.min(n-1,n*v|0)].toFixed(1);return {n,p50:p(.5),p90:p(.9),p99:p(.99),max:p(1),o8:+(s.filter(x=>x>8).length/n*100).toFixed(1),o16:+(s.filter(x=>x>16).length/n*100).toFixed(1),...__c,draw:Math.round(__c.draw/n),dv:MO.Z&&MO.Z.pc&&MO.Z.pc.dv,q:MO.Z&&MO.Z.pc&&MO.Z.pc.q,geo:MO.Z&&MO.Z.r.info.memory.geometries,prog:MO.Z&&MO.Z.r.info.programs.length,rd:(()=>{return 0})()}}"); print(q,flush=True)
if prof:
    p=cd.send('Profiler.stop')['profile']; N={x['id']:x for x in p['nodes']}; self={}
    dt=p['timeDeltas']
    for i,s in enumerate(p['samples']): 
        n=N[s]['callFrame']; key=f"{n['functionName'] or '(匿名)'}:{n['lineNumber']}:{n['columnNumber']}"; self[key]=self.get(key,0)+dt[i]
    tot=sum(self.values()); 
    for k,v in sorted(self.items(),key=lambda x:-x[1])[:32]: print(f'{v/tot*100:5.1f}%',k)
print([e[:160] for e in a.err if 'GL' not in e and 'willRead' not in e][:3]); a.close()
