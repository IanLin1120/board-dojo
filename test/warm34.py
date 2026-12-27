"""背景編譯：特效編好才顯示，編好以後一定要出現，不能有東西一直藏著；首頁停住後回來還在原來的位置。warm34.py"""
from h import App
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x)
a=App(412,892,scale=1,init=open('ext34.js').read()); a.ev("()=>{IDB.del('kv','mo:save');S.voice=false;S.sound=false;S.nxSec='0';saveS();0}"); a.wait(300); a.ev("()=>{window.__sc=[...document.querySelectorAll('#app *')].filter(e=>e.scrollHeight>e.clientHeight+60&&/auto|scroll/.test(getComputedStyle(e).overflowY)&&e.clientHeight>200)[0]||document.scrollingElement;__sc.scrollTop=240;0}"); a.wait(200); y0=a.ev("__sc.scrollTop")
a.ev("()=>{MO.start({map:'jp',lap:40,dice:2,np:4,lv:3,catch:1,bz:28,sh:''});0}"); a.pg.wait_for_function("MO.Z&&MO.Z.on",timeout=60000); a.wait(4000); ok('首頁停住',a.ev("document.documentElement.classList.contains('inG')")); a.ev("()=>{window.__hid=0;setInterval(()=>{MO.afk=1;__hid=Math.max(__hid,MO.swp.W.size);if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}},100);0}")
for k in range(4):
    a.wait(12000); ok(f'第 {k+1} 次：沒有一直藏著的東西',a.ev("(()=>{let n=0;MO.Z.s.traverse(o=>{if(o.layers.mask===0&&!MO.swp.W.has(o))n++});return n})()")==0,['同時等待最多',a.ev("__hid"),'程式',a.ev("MO.Z.r.info.programs.length"),'沒編好就用',a.ev("__b")])
a.shot('warm'); ok('清理有在做',a.ev("MO.swp.R.size")>0,[a.ev("MO.swp.R.size"),a.ev("MO.swp.n"),a.ev("MO.swp.U.size")]); g=a.ev("MO.Z.pc"); print('  pc',{k:(round(v,1) if isinstance(v,float) else v) for k,v in g.items() if k in('hz','dv','q','cpu')})
a.ev("()=>{MO.close();0}"); a.wait(900); ok('回到首頁，位置不變',not a.ev("document.documentElement.classList.contains('inG')") and abs(a.ev("__sc.scrollTop")-y0)<3,[y0,a.ev("__sc.scrollTop")]); a.shot('home34')
print([e[:200] for e in a.err if 'GL' not in e and 'willRead' not in e][:4],'問題',bad); a.close()
