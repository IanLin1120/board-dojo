"""新牌桌的紀錄、回放、AI 檢討、牌局紀錄：打完一局 → 存檔 → 每一格都走一遍 → 檢討有內容。rp37.py [遊戲,…] [寬x高]"""
import sys,time; from h import App
KS=(sys.argv[1] if len(sys.argv)>1 else 'dz,hd,br,ts,b2').split(','); W,H=map(int,(sys.argv[2] if len(sys.argv)>2 else '412x892').split('x')); bad=0
DR="(()=>{window.__dr=0;const P=WebGL2RenderingContext.prototype;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced']){const f=P[k];P[k]=function(...x){if(__dr)return f.apply(this,x)}}})()"
a=App(W,H,scale=1,init=DR)
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x,flush=True)
a.ev("()=>{S.voice=false;S.sound=false;S.nxSec='0';S.ptSp='fast';S.cast=['man','wu','ala','gin'];saveS();0}")
def cap(n): a.ev("()=>{window.__dr=1;0}"); a.wait(1500); a.pg.screenshot(path=f'/tmp/v37/rp_{n}.png'); a.ev("()=>{window.__dr=0;0}")
for k in KS:
    a.ev("async([k,o])=>{sheets.slice().forEach(x=>x.close());await sleep(300);PT.open(k,{o:Object.assign(TB[k].opts?PT.optDef(k):{},o)});for(let i=0;i<80&&!PT.v;i++)await sleep(100);window.__sp0=window.__sp0||PT.sp;PT.sp=()=>.05;return 0}",[k,{'x':2} if k=='b2' else {}])
    # 我自己亂打（合法的第一個動作），其他是電腦：檢討才有東西可以評
    t=time.time(); a.ev("()=>{window.__me=setInterval(()=>{if(!PT.in||PT.sent||!PT.in.L.includes(0)||!PT.H)return;const T=TB[PT.k],g=PT.H.g;try{PT.do(T.ai(g,0,1,Math.random))}catch(e){console.error('me',e.message)}},60);0}")
    try: a.pg.wait_for_function("!!PT.done",timeout=240000); f=True
    except Exception: f=False
    a.ev("()=>{clearInterval(__me);0}"); ok(k+' 打完',f,f'{time.time()-t:.0f} 秒'); 
    if not f: print(a.ev("[PT.v.phase,PT.v.turn,!!PT.in,PT.sent]")); continue
    a.wait(1200); r=a.ev("k=>{const r=REC.list().find(x=>x.k===k);return r?[r.id,r.n]:null}",k); ok(k+' 有紀錄',r,r)
    a.ev("()=>{PT.close();PT.sp=__sp0;0}"); a.wait(500)
    a.ev("async id=>{window.__c=await REC.load(id);await RP.open(__c,0);RP.play(false);return 0}",r[0]); a.wait(1200)
    n=a.ev("RP.n"); e0=len(a.err); a.ev("async()=>{for(let i=0;i<RP.n;i++){RP.seek(i);await sleep(25)}return 0}"); a.wait(500); ok(k+' 回放每一格',len(a.err)==e0 and a.ev("!!PT.v"),f'{n} 格 {a.err[e0:e0+1]}'); a.ev("()=>{RP.seek(RP.n>>1);0}"); a.wait(700); cap(k+'_play')
    t=time.time(); a.ev("async()=>{sheets.slice().forEach(x=>x.close());window.__rv=null;RV.open(__c);return 0}")
    try: a.pg.wait_for_function("__c.rv&&__c.rv.L",timeout=200000); L=a.ev("__c.rv.L.map(x=>[x.g,x.me,x.best,x.why])")
    except Exception as e: L=None
    ok(k+' AI 檢討',L is not None and len(L)>0,f'{time.time()-t:.0f} 秒，{len(L or [])} 手，例：{(L or [None])[0]}'); a.wait(600); cap(k+'_rv'); a.ev("()=>{sheets.slice().forEach(x=>x.close());0}"); a.wait(300)
print([e[:200] for e in a.err if 'proxy' not in e and 'net::' not in e and 'GL Driver' not in e and 'willRead' not in e][:5]); print('問題',bad)
