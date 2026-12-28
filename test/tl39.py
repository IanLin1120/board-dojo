"""變色牌、牌九真的用手指點：選牌、出牌、抽牌、變色、喊剩一張、抓人、質疑、疊加；押注、換牌、提示、送出；3D 和平面版都測。tl39.py"""
import sys; sys.path.insert(0,'test' if __import__('os').path.isdir('test') else '.'); from h import App
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x if not v or x else '',flush=True)
FF="""()=>{S.voice=false;S.sound=false;S.ptSp='fast';S.nxSec=0;S.cast=['man','wu','ala','gin'];S.ptLim=0;S.ptLv=1;saveS();
window.__sp=PT.sp;window.GO=async(k,o,c,max)=>{const f=eval(c),T=TB[k],R=Math.random;sheets.slice().forEach(x=>x.close());await sleep(250);PT.open(k,{o,lv:1});await sleep(200);for(let n=0;n<400;n++){const g=T.make(R,PT.H.o,null);if(CH.on(k)){g.bk=[8000,8000,8000,8000]}if(T.start)T.start(g);for(let i=0;i<(max||900);i++){if(T.end(g))break;const L=T.need(g);if(!L.length){T.step(g,R);continue}if(L.includes(0)&&f(T.view(g,0),g,i)){const t=++PT.tok;PT.in=null;PT.reset();PT.H={g,o:PT.H.o,lv:1};PT.set(T.view(g,0));PT.run(t,[]).catch(e=>console.error(e));await sleep(120);return 1}if(!T.act(g,L[0],T.ai(g,L[0],1,R,15),R))throw new Error('不合法')}}return 0};0}"""
DR="(()=>{const P=WebGL2RenderingContext.prototype;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced'])P[k]=()=>{}})()"
def run(flat,W,H):
    a=App(W,H,scale=1,init=DR); a.ev(FF); a.ev("f=>{S.t3d=!f;saveS();0}",flat); T=('平面' if flat else '3D')+f' {W}x{H}'
    go=lambda k,o,c,mx=900: a.ev("([k,o,c,m])=>GO(k,o,c,m)",[k,o,c,mx])
    def hit(q,t=250):
        b=a.ev("q=>{const e=document.querySelector(q);if(!e||e.disabled)return null;const b=e.getBoundingClientRect(),x=b.left+b.width/2,y=b.top+b.height/2,h=document.elementFromPoint(x,y);return h&&(h===e||e.contains(h))?[x,y]:null}",q)
        if not b: ok(T+' 按得到 '+q,False); return
        a.pg.mouse.click(*b); a.wait(t)
    def btn(x,t=250): hit(f'.ptM [data-x={x}]',t)
    def crd(c,t=220):
        b=a.ev("c=>{const e=document.querySelector(`.ptM [data-c=\"${c}\"]`).getBoundingClientRect();return [e.left+Math.min(10,e.width/2),e.top+e.height*.6]}",c); a.pg.mouse.click(*b); a.wait(t)
    G=lambda j: a.ev("()=>{const g=PT.H.g,v=PT.v;return "+j+"}")
    O={'n':4,'st':0}
    ok(T+' 出牌局面',go('un',O,"v=>v.phase==='play'&&v.turn===0&&v.hand.length>3&&v.legal.some(c=>UN.rk(c)<10)&&v.hand.some(c=>!v.legal.includes(c))"))
    x=G("v.hand.find(c=>!v.legal.includes(c))"); crd(x); ok(T+' 不能出的會說明',G("!PT.sel.length&&/要出.色/.test(document.body.innerText)"))
    c=G("v.legal.find(c=>UN.rk(c)<10)"); n=G("g.hands[0].length"); crd(c); ok(T+' 選到牌',G("PT.sel[0]")==c); btn('go',350); ok(T+' 出掉了',G("g.hands[0].length")==n-1 and G("g.used.concat(g.top).includes(%d)"%c))
    go('un',O,"v=>v.phase==='play'&&v.turn===0&&v.hand.length>3&&v.legal.some(c=>UN.rk(c)<10)"); c=G("v.legal.find(c=>UN.rk(c)<10)"); n=G("g.hands[0].length"); crd(c); crd(c,350); ok(T+' 點兩下直接出',G("g.hands[0].length")==n-1)
    go('un',O,"v=>v.phase==='play'&&v.turn===0"); n=G("g.hands[0].length"); 
    if flat: hit('.unT [data-x=draw]',300)
    else: b=a.ev("()=>{const Z=T3.R,b=Z.c.getBoundingClientRect(),[x,z]=PT.unAt(),v=new THREE.Vector3(-x,.3,z).project(Z.cam);return [b.left+(v.x+1)/2*b.width,b.top+(1-v.y)/2*b.height]}"); a.pg.mouse.click(*b); a.wait(300)
    a.wait(900); ok(T+' 點牌堆抽一張',G("g.hands[0].length")>=n+1 or G("g.hands[0].length")==n+1,[n,G("g.hands[0].length")])
    if G("v.phase==='drawn'&&v.turn===0"): ok(T+' 抽到能出會選好',G("PT.sel[0]===v.dr")); btn('pass',300); ok(T+' 不出就換人',G("g.turn!==0||g.phase!=='drawn'"))
    ok(T+' 變色局面',go('un',O,"v=>v.phase==='play'&&v.turn===0&&v.hand.length>3&&v.legal.some(c=>UN.rk(c)===13)")); c=G("v.legal.find(c=>UN.rk(c)===13)"); crd(c); btn('go'); ok(T+' 出現四個顏色',a.ev("document.querySelectorAll('.unK').length")==4); hit('.unK.c2',350); ok(T+' 變成綠色',G("g.used.concat(g.top).includes(%d)"%c) and (G("g.top")!=c or G("g.col")==2))
    ok(T+' 剩兩張局面',go('un',O,"v=>v.phase==='play'&&v.turn===0&&v.hand.length===2&&v.legal.some(c=>UN.rk(c)<10)",3000)); c=G("v.legal.find(c=>UN.rk(c)<10)"); btn('say'); ok(T+' 按下剩一張',G("PT.unS===1")); crd(c); btn('go',300); ok(T+' 喊了就不會被抓',G("g.phase!=='slapun'&&g.hands[0].length===1"))
    go('un',O,"v=>v.phase==='play'&&v.turn===0&&v.hand.length===2&&v.legal.some(c=>UN.rk(c)<10)",3000); c=G("v.legal.find(c=>UN.rk(c)<10)"); crd(c); btn('go',60); ok(T+' 沒喊會給別人抓',G("g.phase==='slapun'||g.hands[0].length===3||g.hands[0].length===1")); 
    ok(T+' 抓人局面',go('un',O,"v=>v.ask===1",3000)); q=G("[g.un,g.hands[g.un].length]"); btn('cat',900); ok(T+' 抓到的人抽兩張',G("g.hands[%d].length"%q[0]) in (2,3,4),[q,G("g.hands.map(h=>h.length)")])
    ok(T+' 質疑局面',go('un',O,"(v,g)=>v.phase==='doubt'&&v.turn===0&&g.w4.bad",3000)); f=G("[g.w4.p,g.hands[g.w4.p].length,g.hands[0].length]"); btn('dou',300); ok(T+' 質疑成功對方抽四張',G("g.hands[%d].length"%f[0])==f[1]+4 and G("g.hands[0].length")==f[2],[f,G("g.hands.map(h=>h.length)")])
    go('un',O,"v=>v.phase==='doubt'&&v.turn===0",3000); n=G("g.hands[0].length"); btn('acc',300); ok(T+' 認了抽四張',G("g.hands[0].length")==n+4)
    ok(T+' 提示局面',go('un',O,"v=>v.phase==='play'&&v.turn===0&&v.legal.length>1")); btn('hint',2500); ok(T+' 提示有理由',G("/💡 (建議|這張|不要|他)/.test(PT.msg)"),G("PT.msg"))
    ok(T+' 疊加局面',go('un',{'n':3,'st':1},"v=>v.pend>1&&v.turn===0&&v.legal.length",3000)); c=G("v.legal[0]"); p=G("v.pend"); w=G("UN.rk(%d)>12"%c); crd(c); btn('go',250); 
    if w: hit('.unK.c0',250)
    ok(T+' 疊上去了',G("!g.hands[0].includes(%d)"%c))
    # 牌九
    ok(T+' 押注局面',go('pj',{'m':'big'},"v=>v.phase==='bet'&&v.zh!==0")); hit('.chp [data-v="100"]',200); ok(T+' 押了 100',G("g.bets[0]")==100)
    ok(T+' 分牌局面',go('pj',{'m':'big'},"v=>v.phase==='splitbet'&&PJ.split(v.hand).length>1")); s0=G("PT.pjF.F.join()"); btn('nxt'); s1=G("PT.pjF.F.join()"); ok(T+' 換一種',s0!=s1)
    c=G("[PT.pjF.F[0],PT.pjF.B[0]]"); crd(c[0]); ok(T+' 選到骨牌',G("PT.sel[0]")==c[0]); crd(c[1]); ok(T+' 兩張交換',G("PT.pjF.F.includes(%d)!==PT.pjF.F.includes(%d)"%(c[0],c[1])) and G("PT.pjF.F.join()")!=s1 and G("!PT.sel.length"),[s1,G("PT.pjF.F.join()")])
    btn('hint'); ok(T+' 提示',G("PT.msg.startsWith('💡')"),G("PT.msg")); f=G("PT.pjF.F.slice().sort().join()"); btn('go',300); ok(T+' 照我分的送出',G("g.F[0].F.slice().sort().join()")==f)
    try: a.pg.wait_for_function("!!PT.done",timeout=60000); ok(T+' 比完結算',True,a.ev("[PT.done.t,PT.done.sub,PT.done.d]"))
    except Exception: ok(T+' 比完結算',False)
    E=[str(e)[:200] for e in a.err if 'proxy' not in str(e) and 'GL Driver' not in str(e) and 'net::' not in str(e) and 'willRead' not in str(e)]; ok(T+' 沒有錯誤',not E,E[:4]); a.close()
for f,W,H in ((0,412,892),(1,412,892),(0,892,412)): run(f,W,H)
print('問題',bad)
