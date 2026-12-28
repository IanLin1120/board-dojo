"""拍「翻頁教學」的圖 → web/tut.json。真的開一局、真的點下去，全部是示範資料。需要先 python3 web/build.py
用法 python3 tools/tut_shots.py b2 dz …（不寫就全部重拍）。每張 412x494（直式畫面的上半或下半，和手機上一樣大）"""
import sys, os, json, base64, io, traceback, time; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'test'))
from h import *; from PIL import Image
OUT = os.path.join(H, '..', 'web', 'tut.json'); out = json.load(open(OUT)) if os.path.exists(OUT) else {}
W, HH, CH = 412, 860, 494; a = None; G = {}
DR = "(()=>{window.__dr=0;const P=WebGL2RenderingContext.prototype;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced']){const f=P[k];P[k]=function(...x){if(__dr)return f.apply(this,x)}}})()"
JS = r'''()=>{S.voice=false;S.sound=false;S.ptSp='fast';S.nxSec=0;S.cast=['man','wu','ala','gin'];S.ptLim=0;S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));S.tb7=Object.fromEntries(Object.keys(PGS).concat('mo').map(k=>[k,1]));saveS();
 /* 快轉：電腦幫大家打，直到輪到我而且條件成立；回傳 1 表示找到了 */
 window.FF=(cond,max,lv)=>{const T=TB[PT.k],g=PT.H.g,R=Math.random;PT.tok++;PT.in=null;let ok=0;for(let i=0;i<(max||900);i++){if(T.end(g))break;const L=T.need(g);if(!L.length){T.step(g,R);continue}if(L.includes(0)){const v=T.view(g,0);if(cond(v,g,i)){ok=1;break}}const p=L[0];if(!T.act(g,p,T.ai(g,p,lv||2,R),R))throw Error('ff')}if(ok){PT.reset();PT.set(T.view(g,0));PT.hold=0;PT.run(PT.tok)}return ok};
 /* 3D 桌面上一點 → 螢幕座標；IT3：找符合條件的 3D 牌，回傳螢幕上的框 */
 window.SC=(x,y,z)=>{const Z=T3.R,b=Z.c.getBoundingClientRect(),v=new THREE.Vector3(x,y,z).project(Z.cam);return [b.left+(v.x+1)/2*b.width,b.top+(1-v.y)/2*b.height]};
 window.BX=(x,z,hw,hh,y)=>{const P=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([i,j])=>SC(x+i*hw,y||.05,z+j*hh)),X=P.map(p=>p[0]),Y=P.map(p=>p[1]);return [Math.min(...X),Math.min(...Y),Math.max(...X)-Math.min(...X),Math.max(...Y)-Math.min(...Y)]};
 window.IT3=(f,hw,hh)=>{const i=IT[PT.k](PT.v,!!PT.done).find(f);if(!i)return null;const s=i.s||1;return BX(i.x,i.z,(hw||.3)*s,(hh||.42)*s,i.y||.05)};0}'''
def ev(j, *x): return a.ev(j, *x)
def J(j, t=300): ev('async()=>{' + j + ';return 0}'); a.wait(t)
def start(k, o='{}', t=1200): J("sheets.slice().forEach(x=>x.close())", 300); J(f"PT.open('{k}',{{o:Object.assign({{}},{o}),lv:2}})", t)
def ff(cond, k=None, o='{}', n=40, mx=900, lv=2):
    for i in range(n):
        if ev("([c,m,l])=>FF(eval(c),m,l)", [cond, mx, lv]): a.wait(700); return True
        start(k, o, 700)
    print('  找不到局面', k, cond); return False
def box(r):
    if not r: return None
    if isinstance(r, list): return r
    if r.startswith('=>'): return ev('()=>' + r[2:])
    return ev('''s=>{const L=[...document.querySelectorAll(s)].filter(x=>x.getBoundingClientRect().width);if(!L.length)return null;let B=null;for(const e of s.includes(',')||s.endsWith('.sel')?L:[L[0]]){const b=e.getBoundingClientRect(),c=[b.left,b.top,b.right,b.bottom];B=B?[Math.min(B[0],c[0]),Math.min(B[1],c[1]),Math.max(B[2],c[2]),Math.max(B[3],c[3])]:c}return [B[0],B[1],B[2]-B[0],B[3]-B[1]]}''', r)
def shot(n, crop='B', ring=None, pad=5, q=60, hold=1500, nr=False):
    ev('()=>{document.querySelectorAll(".fxS,.chipX").forEach(e=>e.remove());0}')
    ev('()=>{window.__dr=1;document.querySelectorAll(".cfm,.toast").forEach(e=>e.remove());0}'); a.wait(hold); b = box(ring); im = Image.open(io.BytesIO(a.pg.screenshot())).convert('RGB'); ev('()=>{window.__dr=0;0}')
    y = {'T': 84, 'B': HH - CH}.get(crop, crop); sc = im.width / W; im = im.crop((0, round(y * sc), im.width, round((y + CH) * sc))).resize((560, round(560 * CH / W)), Image.LANCZOS); f = io.BytesIO(); im.save(f, 'WEBP', quality=q, method=6); o = {'s': 'data:image/webp;base64,' + base64.b64encode(f.getvalue()).decode()}
    if b: x0, y0, x1, y1 = max(4, b[0] - pad), max(4, b[1] - y - pad), min(W - 4, b[0] + b[2] + pad), min(CH - 4, b[1] - y + b[3] + pad); o['b'] = [round(z, 2) for z in (x0 / W * 100, y0 / CH * 100, (x1 - x0) / W * 100, (y1 - y0) / CH * 100)]
    elif ring: print('  沒有框', n, ring)
    out[n] = o; im.save(f'/tmp/v37/tut_{n}.png'); return b
def tap(b, t=400):
    if b: a.pg.mouse.click(b[0] + b[2] / 2, b[1] + b[3] / 2)
    a.wait(t)
def slow(x=30): J(f"PT.sp=()=>{x}", 0)
def norm(): J("delete PT.sp;PT.sp=window.__sp", 0)
def game(k):
    def d(f): G[k] = f; return f
    return d
CR = lambda e: f"=>{{const c=({e}),e=document.querySelector('.ptM [data-c=\"'+c+'\"]');if(!e)return null;const b=e.getBoundingClientRect(),n=e.nextElementSibling&&e.nextElementSibling.getBoundingClientRect(),w=n&&n.top===b.top&&n.left>b.left?Math.min(b.width,n.left-b.left+6):b.width;return [b.left,b.top-3,w,b.height]}}"
@game('b2')
def _():
    start('b2'); C = "B2.legal({hands:[v.hand],last:v.last,first:v.first,x:v.x},0).find(c=>c.length===2)"; ff("v=>v.last&&v.last.length===2&&v.n[0]>8&&v.n[0]<13&&" + C, 'b2'); shot('b2_0', 'T')
    J("const v=PT.v;window.__c=" + C + ".slice();0"); shot('b2_1', 'B', "=>{const L=__c.map(c=>document.querySelector('.ptM [data-c=\"'+c+'\"]').getBoundingClientRect());return [L[0].left,L[0].top-4,Math.max(...L.map(b=>b.right))-L[0].left,L[0].height]}"); J("PT.sel=__c.slice();PT.draw()")
    b = shot('b2_2', 'B', '.ptK .btn.pri'); slow(); tap(b, 900); shot('b2_3', 'T')
@game('dz')
def _():
    start('dz'); ff("(v,g)=>v.phase==='bid'&&PK&&v.hand.filter(c=>c>47).length>2", 'dz'); b = shot('dz_1', 'B', '.ptK [data-n="3"],.ptK [data-v="3"]'); tap(b, 3500); shot('dz_2', 'T')
    ff("(v,g)=>v.phase!=='bid'&&v.lord===0&&v.last&&v.last.length<6&&v.last.length>1&&v.hand.length<16", 'dz'); shot('dz_0', 'T')
@game('s7')
def _():
    start('s7'); ff("v=>v.legal.length>1&&v.row.filter(Boolean).length>=3&&v.hand.length<11&&v.hand.length>6", 's7'); shot('s7_0', 'T'); b = shot('s7_1', 'B', '.ptM .can'); tap(b); b = shot('s7_2', 'B', '.ptK .btn.pri'); slow(); tap(b, 1000); shot('s7_3', 'T')
    norm(); ff("v=>!v.legal.length&&v.hand.length>4", 's7'); shot('s7_4', 'B', '.ptM .handR,.ptM .hand,.ptM .pcs')
@game('n9')
def _():
    start('n9'); ff("v=>v.tot>78&&v.tot<98&&v.hand.some(c=>c>>2===9)&&v.live.every(Boolean)", 'n9'); shot('n9_0', 'T', '.n9C'); J("window.__c=PT.v.hand.find(c=>c>>2===9)"); b = shot('n9_1', 'B', CR('__c')); tap(b); b = shot('n9_2', 'B', '.ptK [data-s="-1"]'); slow(); tap(b, 1000); shot('n9_3', 'T', '.n9C')
@game('bj')
def _():
    start('bj'); ff("v=>v.phase==='bet'", 'bj'); shot('bj_1', 'T', '.chp [data-v="100"]'); ff("v=>v.phase!=='bet'&&v.turn===0&&v.hands[0].length===2&&(x=>x>8&&x<13)(BJ.val(v.hands[0]).v)", 'bj'); shot('bj_0', 'T'); b = shot('bj_2', 'B', '.ptK [data-x=hit]'); tap(b, 900); b = shot('bj_3', 'B', '.ptK [data-x=stay]'); tap(b, 2500); shot('bj_4', 'T')
@game('te')
def _():
    start('te'); ff("v=>v.act&&v.bd.length>=3&&v.fold.filter(Boolean).length<2", 'te'); shot('te_0', 'T'); shot('te_1', 'B', '.ptK [data-x=call]'); shot('te_2', 'B', '.ptK [data-x=raise]')
@game('ht')
def _():
    start('ht'); J("const g=PT.H.g;PT.tok++;g.pile=[3,18,30,26];g.n=7;PT.set(TB.ht.view(g,0));PT.draw()", 600); shot('ht_1', 'T', "=>{const q=T3.htR();return BX(0,0,q,q)}"); shot('ht_2', 'B')
@game('om')
def _():
    start('om'); ff("v=>v.turn===0&&v.n[v.from]>3&&v.n[v.from]<9&&v.hand.length>3", 'om'); shot('om_0', 'T'); R = "=>IT3(i=>i.id===2,.24,.4)"; b = shot('om_1', 'T', R); tap(b, 500); b = shot('om_2', 'T', R); slow(); tap(b, 1300); shot('om_3', 'B')
@game('lb')
def _():
    start('lb'); ff("v=>v.turn===0&&v.rk<0&&v.phase!=='doubt'&&v.hand.some((c,i)=>i&&(c>>2)===(v.hand[i-1]>>2))", 'lb'); J("const h=PT.v.hand;const i=h.findIndex((c,i)=>i&&(c>>2)===(h[i-1]>>2));window.__c=[h[i-1],h[i]]"); shot('lb_1', 'B', "=>{const L=__c.map(c=>document.querySelector('.ptM [data-c=\"'+c+'\"]').getBoundingClientRect());return [L[0].left,L[0].top-4,Math.max(...L.map(b=>b.right))-L[0].left,L[0].height]}"); J("__c.forEach(c=>document.querySelector('.ptM [data-c=\"'+c+'\"]').click())"); b = shot('lb_2', 'B', '.ptK .btn.pri'); slow(); tap(b, 1200); shot('lb_0', 'T')
    norm(); ff("(v,g)=>v.ask&&v.last&&v.last.p!==0&&v.hand.filter(c=>c>>2===v.last.rk).length+v.last.n>4", 'lb'); b = shot('lb_3', 'B', '.ptK [data-x=call]'); slow(1); tap(b, 1100); shot('lb_4', 'T')
@game('dk')
def _():
    start('dk'); C = "=>{const c=T3.cell(__i);return BX(c[0],c[1],c[3]*.42,c[2]*.42)}"; ff("v=>v.turn===0&&v.b.filter(k=>k===99).length>24", 'dk'); J("window.__i=PT.v.b.findIndex((k,i)=>k===99&&i>13)"); b = shot('dk_1', 'T', C); slow(); tap(b, 1400); shot('dk_2', 'T', C)
    norm(); ff("v=>v.turn===0&&v.moves.some(m=>m.x===1&&m.f!=null)&&v.b.filter(k=>k===99).length<20&&v.cap.flat().length>2", 'dk'); shot('dk_0', 'T'); print('  dk', ev("JSON.stringify(PT.v.moves.filter(m=>m.x)[0])")); J("window.__m=PT.v.moves.find(m=>m.x===1);window.__i=__m.f"); b = shot('dk_3', 'T', C); tap(b, 500); J("window.__i=__m.t"); b = shot('dk_4', 'T', C); slow(); tap(b, 1300); shot('dk_5', 'T', C)
@game('cc')
def _():
    start('cc'); C = "=>{const [x,z]=T3.ccP(__i);return BX(x,z,.26,.26,.2)}"; ff("(v,g,i)=>v.turn===0&&i>20&&v.moves.some(m=>m.j&&TB.cc.path(PT.ccG(v),m).length>2&&CC.dist(m.f,CC.tip[3])-CC.dist(m.t,CC.tip[3])>4)", 'cc'); shot('cc_0', 128); J("const v=PT.v;window.__m=v.moves.filter(m=>m.j).map(m=>[TB.cc.path(PT.ccG(v),m).length>2?CC.dist(m.f,CC.tip[3])-CC.dist(m.t,CC.tip[3]):-9,m]).sort((a,b)=>b[0]-a[0])[0][1];window.__i=__m.f"); b = shot('cc_1', 128, C); tap(b, 600); J("window.__i=__m.t"); b = shot('cc_2', 128, C); slow(); tap(b, 2600); shot('cc_3', 128, C)
@game('gm')
def _():
    start('gm'); C = "=>{const c=document.querySelector('.gmC canvas').getBoundingClientRect(),n=PT.v.n||15,co=S.coord?.55:0,p=.62+co*.75,z=c.width/(n-1+2*p),i=__i,x=i%n,y=i/n|0;return [c.left+(p+x-.5+co*0)*z,c.top+(p+y-.5)*z,z,z]}"
    ff("(v,g,i)=>v.turn===0&&v.mv.length>12&&v.mv.length<30", 'gm'); shot('gm_0', 166); J("const v=PT.v,g=TB.gm.of(v);const L=await Eng.call('gm','gmr',{g,ms:900});window.__i=L[0].i", 300); b = shot('gm_1', 166, C); tap(b, 500); b = shot('gm_2', 'B', '.ptK .btn.pri'); slow(); tap(b, 1000); shot('gm_3', 166, C)
@game('mj')
def _():
    start('mj'); ff("(v,g,i)=>v.act&&i>50&&v.drawn!=null", 'mj'); shot('mj_0', 'T'); J("window.__k=mjDiscards(PT.v.V)[0].k"); b = shot('mj_1', 'B', "=>{const e=[...document.querySelectorAll('.mjH [data-c]')].find(x=>+x.dataset.c===__k).getBoundingClientRect();return [e.left,e.top,e.width,e.height]}"); tap(b, 500); b = shot('mj_2', 'B', '.ptK [data-x=play]')
    ff("v=>v.ask&&v.ask.some(a=>a.a==='pon'||a.t==='pon')", 'mj', mx=2500); b = shot('mj_3', 'B', '.ptK [data-x=cl]'); slow(); tap(b, 1300); shot('mj_4', 'B', '.mpMe')
@game('xm')
def _():
    start('xm'); ff("(v,g,i)=>v.act&&i>8&&v.drawn!=null", 'xm'); shot('xm_0', 'T'); J("const a=TB.xm.ai(PT.H.g,0,3,Math.random);window.__k=a.k!=null?a.k:a.d;window.__a=JSON.stringify(a)"); print('  xm', ev('__a')); b = shot('xm_1', 'B', "=>{const e=[...document.querySelectorAll('.xmH [data-c],.xmH [data-k]')].find(x=>+(x.dataset.c||x.dataset.k)===__k).getBoundingClientRect();return [e.left,e.top,e.width,e.height]}"); tap(b, 500); shot('xm_2', 'B', '.ptK .btn.pri'); ff("v=>v.ask&&v.ask.some(a=>a.a==='hu')", 'xm', n=200); shot('xm_3', 'B', '.ptK .danger2')
@game('hd')
def _():
    start('hd'); ff("v=>v.phase!=='pick'&&v.turn===0&&v.hand.some(c=>hdT(v,c).length===1&&hdP(v,c))&&v.hand.length<6&&v.hand.length>3", 'hd'); shot('hd_0', 'T'); J("window.__c=PT.v.hand.find(c=>hdT(PT.v,c).length===1&&hdP(PT.v,c))"); b = shot('hd_1', 'B', CR('__c')); tap(b, 500); shot('hd_2', 'T', "=>IT3(i=>i.id===PT.hdM[0],.3,.42)"); b = shot('hd_3', 'B', '.ptK .btn.pri'); slow(); tap(b, 1500); shot('hd_4', 'T')
@game('br')
def _():
    start('br'); ff("v=>v.phase==='bid'&&BR.hcp(v.hand)>12&&v.turn===0&&v.calls.every(c=>c.b<0)", 'br'); b = shot('br_1', 'B', '.brK .r5 button.on,.brK .r5 [data-n="4"]'); tap(b, 500); b = shot('br_2', 'B', '.brK .btn.pri'); slow(1); tap(b, 900); shot('br_3', 'T')
    norm(); ff("v=>v.phase==='play'&&v.tp===0&&v.ctl===0&&v.dum!==0&&v.tk[0]+v.tk[1]>3&&v.trick&&v.trick.length>1||v.phase==='play'&&v.tp===0&&v.tk[0]>2", 'br'); shot('br_0', 'T'); J("window.__c=PT.v.legal[0]"); b = shot('br_4', 'B', CR('__c')); tap(b, 400); b = box('.ptK .btn.pri'); slow(); tap(b, 1200); shot('br_5', 'T')
@game('ts')
def _():
    start('ts'); ff("v=>v.phase==='tsbet'&&!v.sp", 'ts'); J("const B=TS.best(PT.v.hand,1)[0].R,t=B.map(x=>x.slice());window.__a=t[0][0];window.__b=t[1][0];[t[0][0],t[1][0]]=[t[1][0],t[0][0]];PT.tsR=t;PT.draw()"); b = shot('ts_1', 'B', CR('__b')); tap(b, 400); b = shot('ts_2', 'B', CR('__a')); tap(b, 500); b = shot('ts_3', 'B', '.ptK .btn.pri'); slow(1.6); tap(b, 300)
    for i in range(80):
        a.wait(250)
        if ev("PT.v.sh>=2||!!PT.done"): break
    shot('ts_0', 'T')
PT_ = "=>{const Z=T3.R,o=Z.bd.o,p=o.P[__i],r=(o.kind==='tile'?o.r*.52:o.r*1.05);return BX(p[0],p[1],r,o.kind==='tile'?o.r*.34:r,.2)}"
def step3(k, n, cond, pick, o='{}', y='T', mx=900):   # 選棋 → 點目標 → 結果
    ff(cond, k, o, mx=mx); J("window.__m=PT.v.moves.find(" + pick + ");window.__i=__m.f"); b = shot(f'{k}_{n}', y, PT_); tap(b, 500); J("window.__i=__m.t"); b = shot(f'{k}_{n + 1}', y, PT_); slow(); tap(b, 1100); shot(f'{k}_{n + 2}', y, PT_); norm()
@game('jg')
def _():
    start('jg', "{m:'std'}"); ff("(v,g,i)=>v.turn===0&&i>14", 'jg', "{m:'std'}"); shot('jg_0', 'T'); step3('jg', 1, "(v,g,i)=>v.turn===0&&i>4", "m=>!m.x&&m.t<m.f&&(PT.v.b[m.f]&7)>3", "{m:'std'}"); step3('jg', 4, "v=>v.turn===0&&v.moves.some(m=>m.f-m.t===28)", "m=>m.f-m.t===28", "{m:'std'}")
@game('jq')
def _():
    start('jq', "{m:'an'}"); a.wait(800); ev("()=>{if(!PT.jqL)PT.draw();0}"); J("const L=PT.jqL,H=JQ.HOME[0];window.__q=null;for(const i of [36,42,40,41,44,46])for(const j of [30,31,32,33,34,35]){if(L[i]==null||JQ.CP[i])continue;const x=L[i]%12,y=L[j]%12;if(x!==y&&JQ.legal(x,j)&&JQ.legal(y,i)){__q=[i,j];break}}window.__i=__q[0]"); b = shot('jq_1', 'T', PT_); tap(b, 400); J("window.__i=__q[1]"); b = shot('jq_2', 'T', PT_); tap(b, 500); shot('jq_3', 'B', '.ptK [data-x=alt]'); b = shot('jq_4', 'B', '.ptK [data-x=ok]')
    ff("(v,g,i)=>v.phase==='play'&&v.turn===0&&i>40", 'jq', "{m:'an'}"); shot('jq_0', 'T'); step3('jq', 5, "(v,g,i)=>v.phase==='play'&&v.turn===0&&i>8&&v.moves.some(m=>!m.x&&m.f-m.t>=15&&(m.f-m.t)%5===0)", "m=>!m.x&&m.f-m.t>=15&&(m.f-m.t)%5===0", "{m:'an'}")
@game('wm')
def _():
    start('wm'); ff("(v,g,i)=>v.turn===0&&i>5", 'wm'); shot('wm_0', 'T'); step3('wm', 1, "(v,g,i)=>v.turn===0&&i>2", "m=>!m.x"); step3('wm', 4, "v=>v.turn===0&&v.moves.some(m=>m.x)", "m=>m.x")
@game('pg')
def _():
    start('pg', "{m:'race',s:'full'}"); ff("(v,g,i)=>v.turn===0&&i>17", 'pg', "{m:'race',s:'full'}"); shot('pg_0', 'T'); step3('pg', 1, "(v,g,i)=>v.turn===0&&i>5", "m=>m.f>6&&m.f<26", "{m:'race',s:'full'}")
@game('un')
def _():
    N = "v.phase==='play'&&v.turn===0&&!v.pend"
    start('un', '{n:4,st:0}'); ff("(v,g,i)=>" + N + "&&i>24&&v.hand.length<8", 'un', '{n:4,st:0}'); shot('un_0', 'T'); ff("(v,g,i)=>" + N + "&&i>6&&v.hand.length<8&&v.legal.some(c=>UN.rk(c)<10)", 'un', '{n:4,st:0}'); J("window.__c=PT.v.legal.find(c=>UN.rk(c)<10)"); b = shot('un_1', 'B', CR('__c')); tap(b, 500); b = shot('un_2', 'B', '.ptK .btn.pri'); slow(); tap(b, 900); shot('un_3', 'T')
    norm(); ff("(v,g,i)=>" + N + "&&v.hand.length<8&&v.hand.length>3&&v.legal.some(c=>UN.rk(c)===13)", 'un', '{n:4,st:0}'); J("window.__c=PT.v.legal.find(c=>UN.rk(c)===13)"); b = shot('un_4', 'B', CR('__c')); tap(b, 400); tap(box('.ptK .btn.pri'), 600); shot('un_5', 'B', '.ptK')
    ff("(v,g,i)=>" + N + "&&v.hand.length===2&&v.legal.some(c=>UN.rk(c)<13)", 'un', '{n:4,st:0}', mx=3000); J("PT.sel=[PT.v.legal.find(c=>UN.rk(c)<13)];PT.unS=1;PT.draw()"); shot('un_6', 'B', '.ptK [data-x=say]')
@game('pj')
def _():
    start('pj', "{m:'big'}"); ff("v=>v.phase==='bet'&&v.zh!==0", 'pj', "{m:'big'}"); shot('pj_1', 'B', '.chp'); ff("v=>v.phase==='splitbet'&&PJ.split(v.hand).length>2&&v.zh!==0&&new Set(v.hand.map(c=>PJ.TY[c])).size>3&&(([f,b])=>PJ.ev(b[0],f[1]).s<=PJ.ev(f[0],b[1]).s)([PJ.split(v.hand)[0].F,PJ.split(v.hand)[0].B])", 'pj', "{m:'big'}"); J("PT.draw()"); b = shot('pj_2', 'B', '.pjG:first-child .pjt'); tap(b, 400); b = shot('pj_3', 'B', '.pjG:last-child .pjt'); tap(b, 600); b = shot('pj_4', 'B', '.ptK .btn.pri'); norm(); tap(b, 300)
    for i in range(80):
        a.wait(250)
        if ev("PT.v.sh>=3||!!PT.done"): break
    shot('pj_0', 'T', hold=700)
if __name__ == '__main__':
    if sys.argv[1:]: out = {n: v for n, v in out.items() if n.split('_')[0] not in sys.argv[1:]}
    out.pop('dz_x', 0); a = App(W, HH, scale=1.5, init=DR); ev(JS); J("window.__sp=PT.sp", 0)
    for k in (sys.argv[1:] or list(G)):
        t = time.time()
        try: norm(); G[k]()
        except Exception as e: traceback.print_exc()
        json.dump(out, open(OUT, 'w'), ensure_ascii=False); print(k, round(time.time() - t), '秒', len([n for n in out if n.startswith(k + '_')]), '張')
    print('共', len(out), '張', os.path.getsize(OUT) // 1024, 'KB', [str(e)[:200] for e in a.err if 'proxy' not in str(e) and 'GL Driver' not in str(e) and 'net::' not in str(e)][:4])
