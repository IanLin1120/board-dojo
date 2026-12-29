"""拍說明書的圖 → web/guide.json。全部是示範資料。需要先 python3 web/build.py。
用法 guide_shots.py [組別,組別…]（不寫就全部重拍）。組別：home play eng ana pz learn mj tb1 tb2 tb3 mo1 mo2 mo3 mo4 net soc hl rec set"""
import sys, os, json, base64, io, traceback; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'test'))
from h import *; from PIL import Image
OUT = os.path.join(H, '..', 'web', 'guide.json'); only = sys.argv[1].split(',') if len(sys.argv) > 1 else None
out = json.load(open(OUT)) if only and os.path.exists(OUT) else {}
W0, H0 = 356, 732; X = "sheets.slice().forEach(x=>x===MO.me||x.close());"; a = None
def go(j, t=700): a.ev('async()=>{' + X + j + '}'); a.wait(t)
def J(j, t=300): a.ev('async()=>{' + j + '}'); a.wait(t)
def LAND(on): a.ev("()=>{PT.el&&PT.close()}"); a.pg.set_viewport_size({'width': H0, 'height': W0} if on else {'width': W0, 'height': H0}); a.wait(400)
def cap(n, sel=None, h=310, ring=None, dy=0, y=None, pad=5, q=64):
    """拍整個畫面（不裁切）：sel 是要捲到中間的東西，ring 是要圈起來的東西；h、dy、y 是以前裁切用的，現在不看"""
    r = a.ev('''([s,g,p])=>{const r0=sheets.length?sheets[sheets.length-1].el:document,f=s=>{if(!s)return null;const m=s.match(/^(.*)::(.*)$/),L=m?[...r0.querySelectorAll(m[1])].filter(x=>x.textContent.includes(m[2])):[...r0.querySelectorAll(s)].concat([...document.querySelectorAll(s)]);return L.find(x=>x.getBoundingClientRect().width)||null};const e=f(s);if(s&&!e)return 0;if(e)e.scrollIntoView({block:'center'});const R=x=>{const b=x.getBoundingClientRect();return [b.left,b.top,b.width,b.height]};const q=f(g);return [e?R(e):[0,0,innerWidth,innerHeight],q?R(q):null]}''', [sel, ring, pad])
    if not r: print('找不到', n, sel); return
    a.wait(320); v = a.pg.viewport_size; W, HH = v['width'], v['height']; b, g = r
    if sel or ring:   # 捲動之後位置會變，重新量
        g = a.ev('''s=>{if(!s)return null;const r0=sheets.length?sheets[sheets.length-1].el:document,e=[...r0.querySelectorAll(s)].concat([...document.querySelectorAll(s)]).find(x=>x.getBoundingClientRect().width);if(!e)return null;const b=e.getBoundingClientRect();return [b.left,b.top,b.width,b.height]}''', ring)
    im = Image.open(io.BytesIO(a.pg.screenshot())).convert('RGB'); w = 470 if W < HH else 860; im = im.resize((w, round(w * im.height / im.width)), Image.LANCZOS); f = io.BytesIO(); im.save(f, 'WEBP', quality=q, method=6); o = {'s': 'data:image/webp;base64,' + base64.b64encode(f.getvalue()).decode(), 'r': round(im.width / im.height, 3)}
    if g: x0, y0, x1, y1 = max(3, g[0] - pad), max(3, g[1] - pad), min(W - 3, g[0] + g[2] + pad), min(HH - 3, g[1] + g[3] + pad); o['b'] = [round(z, 2) for z in (x0 / W * 100, y0 / HH * 100, (x1 - x0) / W * 100, (y1 - y0) / HH * 100)]
    out[n] = o
def G(name):
    def d(f): F.append((name, f)); return f
    return d
F = []
@G('home')
def _():
    J("S.game='';DB.stat={go2:[12,5,1],xq2:[8,6,0],pte:[9,14,0],pb2:[6,7,0]};DB.prog={};LES.go.slice(0,9).forEach(l=>DB.prog['go|'+l.id]=1);showTab('Home')", 1500); cap('home', y=0, h=350); J("setGame('go');showTab('Home')", 900); cap('tabs', y=732 - 300, h=300, ring='#tabbar')
    J("for(const [g,M] of [['go','Q16 D4 Q3 D17 F17 C14'],['xq','h2e2 h9g7 h0g2']]){const q=PL.fresh(g,{init:g==='go'?{n:19}:undefined,me:0});for(const m of M.split(' '))St.play(q.s,m);PL.st[g]=Object.assign({an:{},J:[],open:0},q)}setGame('go');showTab('Home')", 1200); cap('cont', '.cnR', h=250, dy=30, ring='.cnR .cnX')
@G('play')
def _():
    go("setGame('go');showTab('Play');PL.setup()", 900); cap('play_new', y=92, h=380); go("const q=PL.fresh('go',{init:{n:19},me:0,lv:4});for(const m of 'Q16 D4 Q3 D17 F17 C14'.split(' '))St.play(q.s,m);PL.start(q);", 5200); cap('play', '#plB canvas', h=430, dy=-24)
    go("PL.cur().rec=true;PL.render()", 4500); cap('play_rec', '#plB canvas', h=430, dy=-60, ring='[data-p=rec]'); cap('play_why', '.rec.on', h=320); go("$('#pgPlay .pgBody').scrollTop=0"); cap('play_tenuki', '.tk', h=250); J("[...document.querySelectorAll('#pgPlay button')].find(x=>/分支/.test(x.textContent)).click()", 2500); cap('play_tree', '.trR', h=390); go("PL.more()", 700); cap('play_more', y=96, h=420); go("setGame('wz');showTab('Play');PL.setup()", 900); cap('wz_new', y=150, h=420)
@G('eng')
def _(): go("setGame('go');engSheet('go')", 700); cap('eng', y=90, h=400)
@G('ana')
def _():
    go("setGame('go');AN.st.go=null;showTab('Ana')", 800); cap('ana_home', '.optCard', h=370, dy=70)
    go("AN.load(Rec.parse('go','(;SZ[19]KM[7.5];B[pd];W[dp];B[pq];W[dc];B[qk];W[nc];B[pf];W[pb];B[qc];W[kc];B[fq];W[cn];B[jp];W[qn];B[qo];W[pn])'),'示範棋譜');AN.go(9)", 5000); cap('ana', '.navR', h=430, dy=-120, ring='.navR'); cap('ana_rev', '[data-g=rev]', h=260, ring='[data-g=rev]')
@G('pz')
def _():
    go("setGame('go');PZ.cur=null;showTab('Pz')", 1200); cap('pz_list', '.lvSeg', h=370, dy=110)
    go("PZ.open(PZ.all('go').find(p=>p.type==='life'&&p.reg.length>5&&p.first==='kill'&&p.lv===1))", 600); J("const c=PZ.cur;const s=c.s,m=c.p.reg.find(x=>x!==c.p.sol[0]&&St.legal(s,x));await PZ.play(m)", 2500); cap('pz_bad', '[data-z=cont]', h=420, dy=-110, ring='[data-z=cont]')
    go("PZ.open(PZ.cur.p);PZ.ai()", 1500); a.tap('.sheet [data-v="+"]'); a.wait(1500); cap('pz_ai', '.trC', h=390, dy=-30); cap('pz_tree', '.trR', h=390); a.wait(8000); go("DLY.open('go')", 1800); cap('daily', y=80, h=350)
@G('learn')
def _():
    go("setGame('go');showTab('Learn')", 900); cap('learn', y=70, h=400); go("[...document.querySelectorAll('#lnTools button')].find(x=>/定石/.test(x.textContent)).click()"); J("JO.open('33dbl')", 1800); cap('joseki', y=70, h=640); J("JO.back(); LN.mode='fu'; LN.render(); $('#pgLearn .pgBody').scrollTop = 0", 1500); cap('josfu', y=70, h=640)
MJT = "const g=MjGame({base:3,per:1,seed:9});g.dealer=0;g.deal();g.tg=[0,0,1,0];g.wait={};for(let i=0;i<240&&g.phase!=='end';i++){if(g.phase==='draw')g.draw();else if(g.phase==='act')g.discard(mjAiDiscard(g,g.turn,2));else{const A=[1,2,3].map(j=>(g.last.p+j)%4).map(q=>{const c=mjClaims(g.hands[q],g.melds[q],g.last.k,q===(g.last.p+1)%4).filter(x=>x.a!=='hu');const r=c.length&&mjAiClaim(g,q,c,2);return r&&r.a!=='hu'?[q,r]:null}).filter(Boolean);if(A[0])g.claim(A[0][0],A[0][1]);else g.pass()}if(g.disc[0].length>5&&g.turn===0&&g.phase==='act')break}PT.open('mj',{resume:g,lv:2})"
@G('mj')
def _():
    J("S.mjRec=true"); LAND(1); go(MJT, 9000); cap('mj_tb'); J("PT.tok+=9"); a.pg.set_viewport_size({'width': W0, 'height': H0}); a.wait(1500); J("PT.mjRecs(PT.v)", 900); cap('mj', y=60, h=440); J(X + "S.mjRec=false;PT.close()"); go("setGame('mj');AN.mjLoad({hand:MJ.parse('1123萬456筒789條東東中中白北9筒'),melds:[]})", 2500); cap('mj_ana', y=128, h=450)
def TB(k, js, n, t=6500, o='{}'): go(f"PT.open('{k}',{{o:{o},lv:2}});PT.tok+=9;" + js, t); cap(n); J("PT.close()", 300)
@G('tb1')
def _():
    go("showTab('Home')", 900); cap('pt_home', '[data-pty=te]', h=400); LAND(1)
    TB('te', "const g=PT.H.g;Object.assign(g,{btn:3,street:1,h:[[0,42],[5,9],[20,30],[33,44]],bd:[2,41,27],bet:[0,0,60,0],put:[60,60,120,60],s:[7940,7940,7880,7940],fold:[false,false,false,true],cur:60,turn:0,ph:'bet',la:['','過牌','下注','棄牌'],ag:2,act:[0,1,1,1],mr:60});PT.sent=null;PT.msg='';PT.set(TB.te.view(g,0));PT.A.te('hint',null,PT.v)", 'pt_te', 7000, '{lim:1,bb:20}')
    TB('b2', "const v=PT.v;v.turn=0;v.first=false;v.last=[16,17];v.by=3;v.n=[13,6,1,9];v.lt=[0,0,1,0];PT.draw()", 'pt_b2', 7000); TB('s7', "for(let i=0;i<400&&!(PT.H.g.turn===0&&i>25);i++){const g=PT.H.g,p=g.turn;try{TB.s7.act(g,p,TB.s7.ai(g,p,2,Math.random))}catch(e){break}}PT.set(TB.s7.view(PT.H.g,0))", 's7'); TB('bj', "", 'bj', 7000)
@G('tb37')
def _():
    LAND(1); FF = "const fw=(c)=>{for(let n=0;n<60;n++){if(f1(c))return 1;PT.H.g=TB[PT.k].make(Math.random,PT.H.o||{})}return 0},f1=(c)=>{const T=TB[PT.k],g=PT.H.g,R=Math.random;for(let i=0;i<2000;i++){if(T.end(g))return 0;const L=T.need(g);if(!L.length){T.step(g,R);continue}if(L.includes(0)&&c(T.view(g,0),g))break;T.act(g,L[0],T.ai(g,L[0],2,R),R)}PT.reset();PT.set(T.view(g,0));PT.hold=0;return 1};"
    TB('dz', FF + "fw(v=>v.phase!=='bid'&&v.lord===0&&v.last&&v.last.length>3&&v.hand.length<17);await sleep(1500);PT.draw();T3.R.dirty=1", 'pt_dz', 5000); TB('ts', FF + "fw(v=>v.phase==='tsbet'&&!v.sp);PT.A.ts('hint',null,PT.v)", 'pt_ts', 5000)
    TB('br', FF + "fw(v=>v.phase==='play'&&v.tp===0&&v.tk[0]+v.tk[1]>2)", 'pt_br', 6000); TB('hd', FF + "fw(v=>v.phase!=='pick'&&v.turn===0&&v.hand.length<9&&v.hand.some(c=>hdT(v,c).length&&hdP(v,c)));const v=PT.v;PT.A.card=0;PT.sel=[v.hand.find(c=>hdT(v,c).length&&hdP(v,c))];PT.draw()", 'pt_hd', 5000)
@G('bd38')
def _():
    LAND(0); FF = "const f1=(c)=>{const T=TB[PT.k],g=PT.H.g,R=Math.random;for(let i=0;i<900;i++){if(T.end(g))return 0;const L=T.need(g);if(L.includes(0)&&c(T.view(g,0),g,i))break;T.act(g,L[0],T.ai(g,L[0],2,R),R)}PT.reset();PT.set(T.view(g,0));PT.hold=0;return 1},fw=(c)=>{for(let n=0;n<60;n++){if(f1(c))return 1;PT.H.g=TB[PT.k].make(Math.random,PT.H.o||{})}return 0};"
    TB('jg', FF + "fw((v,g,i)=>v.turn===0&&i>12&&v.moves.some(m=>m.x));const m=PT.v.moves.find(m=>m.x);PT.sel=[m.f];await sleep(1200);PT.draw()", 'pt_jg', 5000, "{m:'std'}"); TB('jq', FF + "fw((v,g,i)=>v.phase==='play'&&v.turn===0&&i>26&&v.moves.some(m=>m.x));const m=PT.v.moves.find(m=>m.x);PT.sel=[m.f];await sleep(1200);PT.draw()", 'pt_jq', 5000, "{m:'an'}")
    TB('wm', FF + "fw((v,g,i)=>v.turn===0&&i>8);PT.sel=[PT.v.moves[0].f];await sleep(1200);PT.draw()", 'pt_wm', 5000); TB('pg', FF + "fw((v,g,i)=>v.turn===0&&i>15);PT.sel=[PT.v.moves[0].f];await sleep(1200);PT.draw()", 'pt_pg', 5000, "{m:'race',s:'full'}")
@G('tl39')
def _():
    LAND(1); FF = "const f1=(c)=>{const T=TB[PT.k],g=PT.H.g,R=Math.random;for(let i=0;i<900;i++){if(T.end(g))return 0;const L=T.need(g);if(!L.length){T.step(g,R);continue}if(L.includes(0)&&c(T.view(g,0),g,i))break;T.act(g,L[0],T.ai(g,L[0],2,R,20),R)}PT.reset();PT.set(T.view(g,0));PT.hold=0;return 1},fw=(c)=>{for(let n=0;n<60;n++){if(f1(c))return 1;PT.H.g=TB[PT.k].make(Math.random,PT.H.o||{})}return 0};"
    TB('un', FF + "fw((v,g,i)=>v.phase==='play'&&v.turn===0&&i>18&&v.legal.some(c=>UN.rk(c)<13)&&v.hand.length>4&&v.hand.length<9);PT.sel=[PT.v.legal.find(c=>UN.rk(c)<13)];PT.draw()", 'pt_un', 6000, '{n:4,st:0}'); TB('pj', FF + "fw((v,g,i)=>v.phase==='splitbet'&&v.zh!==0);PT.draw()", 'pt_pj', 6000, "{m:'big'}")
@G('hm40')
def _():   # 個人的家：六套佈置的預覽圖（HR.photo 拍的）、說明書三張
    LAND(0); J("S.hmT=1;S.nick='小滿';S.cast=['man','wu','ala','gin'];await HOM.load();HOM.D.nm=''")
    for k in ('cozy', 'nord', 'jp', 'club', 'star', 'cafe', 'bare'):
        J(f"if(HOM.el)HOM.close();HOM.D.h=HR.clean({{...HPS.{k},m:'{'n' if k in ('club', 'star') else 's' if k == 'jp' else 'd'}'}});await HOM.mine()", 5200); u = a.ev("()=>{HR.leave('me');return HR.photo(840,560)}"); im = Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB').resize((420, 280), Image.LANCZOS); f = io.BytesIO(); im.save(f, 'WEBP', quality=72, method=6); out['hp_' + k] = {'s': 'data:image/webp;base64,' + base64.b64encode(f.getvalue()).decode(), 'r': 1.5}
    J("if(HOM.el)HOM.close();HOM.D.h=HR.clean({...HPS.cozy,m:'d'});await HOM.mine();await sleep(3500);const Z=HR.Z;Object.assign(Z,{zm:1.7,px:.4,pz:-1.2,mvd:1});HR.lim();HR.go('me',0,0,[Z.h.I.findIndex(i=>i.k==='sofa3'),1])", 9000); cap('hm_me')
    J("HOM.editOn();HOM.ed.g='seat';HOM.panel()", 9000); cap('hm_ed', ring='.hmP'); J("HOM.editOff();HOM.close();HOM.D.h=HR.clean({...HPS.club,m:'n'});await HOM.mine();await sleep(3000);const Z=HR.Z;Object.assign(Z,{zm:1.6,px:-.8,pz:.6,mvd:1});HR.lim();HR.leave('me');const I=Z.h.I,W=I.map((x,i)=>x.k==='wing'?i:-1).filter(i=>i>=0);for(const [j,[u,n]] of [['wu','悟空'],['ala','阿拉丁'],['gin','金爺']].entries()){await HR.guest('g'+j,u,{n,x:5,z:6});HR.Z.P['g'+j].seen=Date.now();HR.go('g'+j,0,0,[W[j],0])}HOM.tags()", 9000); J("HOM.vo('g0','hi0');HOM.vo('g1','nice0');document.querySelectorAll('.hmSy').forEach(e=>e.replaceWith(e.cloneNode(true)))", 700); cap('hm_vs'); J("HOM.D.h=null;HOM.close()")
@G('tb2')
def _():
    LAND(1); TB('n9', "const g=PT.H.g;g.tot=84;g.turn=0;g.hands[0]=[51-48+0,37,12,26,47];g.used=[20,33,9];g.last={p:3,c:9};PT.sent=null;PT.set(TB.n9.view(g,0));PT.sel=[37];PT.draw()", 'pt_n9', 7000, '{z:1}'); TB('ht', "const g=PT.H.g;g.pile=[3,18,30,26];g.n=7;g.fl=4;g.phase='slap';PT.htP=1;PT.set(TB.ht.view(g,0));PT.hs={t0:performance.now(),k:4};PT.draw()", 'pt_ht', 7000, '{sp:1}'); TB('om', "", 'om', 7000)
    TB('lb', "const v=PT.v;Object.assign(v,{turn:-1,phase:'doubt',ask:true,rk:7,last:{p:3,n:2,rk:7},pile:6,cl:6,n:[v.hand.length,20,17,3]});PT.show=null;PT.said={3:'兩張 8'};PT.draw()", 'pt_lb', 7000, '{decks:2}')
    go("CH.solo('te',{lim:1,bb:20})[0]=0;PT.open('te',{o:{lim:1,bb:20},lv:2});PT.tok+=9", 6000); J("PT.hold=0;PT.done={w:2,t:'月牙 贏了 800',sub:'底池 800：月牙，同花 A 大',d:[-400,0,800,-400]};PT.msg='';PT.draw()", 900); cap('pt_chip'); J("S.bank={};PT.close()")
@G('tb3')
def _():
    J("S.ptSp='fast';PT.open('dk',{o:{rule:'an',rook:1},lv:2})"); J("const r=T3.R.r.render;T3.R.r.render=()=>{};for(let i=0;i<500;i++){const v=PT.v;if(v&&v.turn===0&&v.cap.flat().length>5&&v.chain<0&&v.moves.some(x=>x.x===1))break;if(v&&v.turn===0&&!PT.sent&&v.moves.length)await PT.do({m:v.moves[Math.random()*v.moves.length|0]});await sleep(40)}T3.R.r.render=r;const v=PT.v,m=v.moves.find(x=>x.x===1);if(m)PT.A.dk('cell',{dataset:{i:m.f}},v)", 11000); cap('pt_dk', y=140, h=470); J("PT.close()")
    go("PT.open('cc',{o:{n:3,long:0},lv:2});PT.tok+=9;const g=PT.H.g,R=mkRand(5);for(let i=0;i<60;i++){if(i>17&&g.turn===0)break;const p=g.turn;TB.cc.act(g,p,TB.cc.ai(g,p,3,R),R)}PT.set(TB.cc.view(g,0));const c={};PT.v.moves.forEach(m=>c[m.f]=(c[m.f]||0)+1);PT.sel=[+Object.entries(c).sort((x,y)=>y[1]-x[1])[0][0]];PT.draw()", 7000); cap('pt_cc', y=150, h=430); J("PT.close();PT.open('dk',{o:{rule:'an',rook:1},lv:2})", 5000); J("Cast.set(2,'laugh');PT.emoTray(true)", 6000); cap('pt_emo', y=300, h=432); J("PT.close()"); LAND(1); TB('xm', "", 'xm', 7000); LAND(0); go("showTab('Set')", 700); cap('pt_set', '[data-sw=t3d]', h=400, dy=90)
MOK = "S.moO={map:'tw',veh:'cloud',bz:28,sh:'',lap:20,np:4,dice:2,lv:2,catch:1};"
def MOG(m, t=.18, v=''):
    from hud import MK
    J(X + "MO.el&&MO.close()"); a.ev(MK, [m, t, v]); a.wait(5500); J("MO.g.o.lap=20;MO.g.ms=null;MO.msNew();MO.g.tk=3;MO.draw()", 500)
@G('mo1')
def _():
    go(MOK + "MO.setup()", 1000); cap('mo_set', y=60, h=420, ring='.moQk'); J("MO.qkGo(sheets[sheets.length-1].body,'who')", 1300); cap('mo_who', y=112, h=470, ring='.moWd'); J("MO.qkGo(sheets[sheets.length-1].body,'sh')", 1200); cap('mo_shape', '.moSh', h=300, dy=20); J("MO.qkGo(sheets[sheets.length-1].body,'veh')", 1200); cap('mo_veh', '.moVeh', h=300, dy=10); MOG('tw')
    J("const g=MO.g;g.turn=0;MO.focus(0);MO.rq={p:g.P[0],aim:7,st:'idle',res(){}};MO.draw()", 2600); cap('mo_roll', y=732 - 390, h=390, ring='.moR'); J("MO.g.P[0].dk=2;MO.rq.aim=-2;MO.bar()", 500); cap('mo_par', y=732 - 400, h=400, ring='.moPar'); J("MO.g.P[0].dk=0;MO.rq.aim=7;MO.bar()", 300); J("MO.autoRoll(MO.rq);MO.cdS.left=9.4;MO.cdS.used=20", 900); cap('mo_time', y=732 - 230, h=230, ring='.moR'); J("clearInterval(MO.rq.ti);MO.cdPill('');MO.rq=null;MO.draw()")
    J("const g=MO.g,x=g.T.find(x=>x.t==='prop'&&x.own<0)||g.T.find(x=>x.t==='prop');x.own=-1;x.lv=0;g.P[0].cash=52000;MN.quiet=1;MO.prop(g.P[0],x)", 1300); cap('mo_buy', y=732 - 440, h=440); J(X, 600); J("const g=MO.g,x=g.T.find(x=>x.t==='prop'&&x.own>0&&x.lv>1&&x.lv<5);MO.tileInfo(x.i)", 1200); cap('mo_tile', y=732 - 430, h=430)
@G('mosm')
def _():
    MOG('ck'); J("document.querySelectorAll('.moSay,.moBn').forEach(e=>e.remove());MO.focus(1)", 2200); cap('mo_sm', y=90, h=500); J(X + "MO.close()")
@G('mo2')
def _():
    MOG('jp'); J("MO.sp=()=>9;MO.show('ch',{n:'參加夏日祭典，拿到獎金 $5,000',g:1})", 2600); cap('mo_card', y=190, h=430); J("MO.close()"); MOG('tw'); J("const g=MO.g;g.P[0].cash=60000;MN.quiet=1;MO.shop(g.P[0])", 1500); cap('mo_shop', y=90, h=460); J(X, 500)
    J("MO.msSheet()", 900); cap('mo_ms', y=90, h=460); J(X, 400); J("MO.info(MO.g.P[1])", 900); cap('mo_info', y=200, h=440); J(X, 400); J("MO.svOn()", 3000); J("const Z=MO.Z,L=Z.geo.userData.lms,p=L[3]||L[0],q=GEO.fl(Z.geoGeo,p[0],p[1]),k=Z.geoK;MO.svDown(q[0]*k+.2,q[1]*k+.1)", 3500); cap('mo_sight', y=200, h=460, ring='[data-m=sv]'); J("MO.svOff();MO.close()"); J("MO.g=null"); J("S.nick='小宇'"); go("MN.o={map:'eu',lap:18,bz:38,sh:'star',veh:'car',dice:2,catch:1,lv:2};MN.lobby(MN.o);MN.on=true;MN.host=true;MN.up=true;MN.code='1K7QMX';MN.S=[{u:myUid(),n:'小宇',c:'stu',v:'car'},{u:'x',n:'阿明',c:'man',v:'scoot'},{u:'y',n:'小美',c:'pri',v:'pumpkin'}];MN.lob()", 1200); cap('mo_net', y=80, h=470); J("MN.on=false;MN.host=false;MN.S=[];" + X)
@G('mo3')
def _():
    MOG('eu'); J("const g=MO.g;MO.doLab=1;MO.labIn&&MO.labIn({i:2})", 200) if False else None
    MOG('eu'); J("const g=MO.g,p=g.P[2];p.cell='lab';p.skip=1;p.at='ufo';const [x,z]=MO.spot(2,p.pos);MO.Z.D[2].G.position.set(x,(MO.gyL?MO.gyL():MO.Z.D[2].G.position.y),z);const G=MO.Z.lab.G.position;MO.cs={t:1e15,v:new THREE.Vector3(G.x,.9,G.z),el:.4,f:8,yaw:Math.PI,q:4}", 2500); cap('mo_lab', y=235, h=410)
    MOG('tw'); J("MO.g.o.map='tw';MG.run('tw',4321,MO.g.P.map((q,i)=>({q,me:i===0,v:i?MG.ai('tw',2):null})))", 16000); cap('mo_mg', y=0, h=560); J(X + "MO.close()")
    MOG('jp'); J("MO.rideFx&&0;const g=MO.g,p=g.P[0];g.turn=0;const t=g.T.findIndex(x=>x.t==='rail');p.pos=t;const [x,z]=MO.spot(0,t);MO.Z.D[0].G.position.x=x;MO.Z.D[0].G.position.z=z;MO.focus(0,true);MO.draw()", 3000); J("MN.quiet=1;MO.ride(MO.g.P[0],MO.g.T[MO.g.P[0].pos].t)", 1300); cap('mo_ride', y=732 - 470, h=470); J(X + "MO.close()")
@G('mo4')
def _():
    MOG('tw'); J("MT.open()", 900); cap('mo_chat', y=732 - 400, h=400); J(X, 400); J("MO.rq=null;MPZ.ask()", 900); cap('mo_pause', y=732 - 400, h=400); J(X, 400)
    # 天災、末日、天神都在實景舞台上演，用虛擬時鐘推到想要的那一刻再拍
    from vt import VA
    for n, mp, js, t in (('mo_dis', 'tw', "GND.play('quake',{nm:'地震',T:MO.g.P[0],sd:3})", 5.6), ('mo_doom', 'jp', "GND.play('alien',{nm:'外星人入侵地球',sd:3})", 8.4), ('mo_bless', 'tw', "GND.play('god',{nm:'天使',k:'angel',T:MO.g.P[0],sd:3})", 5.4)):
        v = VA(356, 732, scale=2, p=a.p); v.ev("([m])=>{IDB.del('kv','mo:save');S.voice=false;S.sound=false;S.gnd=true;MO.start({map:m,lap:20,dice:2,np:4,lv:2,catch:1})}", [mp]); v.wait(5000); v.on(); v.step(1500, 50); v.ev("()=>{MO.tok++;MO.turn=async()=>{};const T=__T,d0=T.dr;T.dr=()=>{const X=GND.X;if(X&&X.v)T.r0(X.s,X.cam);else d0()}}"); v.ev("js=>{eval(js);0}", js)
        for _k in range(400):
            v.step(66, 33)
            if v.ev("GND.X&&GND.X.v?GND.X.t:0") >= t: break
        v.ev("()=>{__T.dr()}"); im = Image.open(io.BytesIO(v.pg.screenshot())).convert('RGB'); v.close(); im = im.resize((470, round(470 * im.height / im.width)), Image.LANCZOS); b = io.BytesIO(); im.save(b, 'WEBP', quality=64, method=6); out[n] = {'s': 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode(), 'r': round(im.width / im.height, 3)}
    # 監獄：警車沿著虛擬道路開到一半
    from hud import MK
    v = VA(356, 732, scale=2, p=a.p); v.ev("S.voice=false;S.sound=false;0"); v.ev(MK, ['tw', .18, '']); v.wait(3500); v.on(); v.step(1200)
    v.ev("()=>{const g=MO.g,p=g.P[0];g.turn=0;p.pos=3;const d=MO.Z.D[0],s=MO.spot(0,3);d.G.position.x=s[0];d.G.position.z=s[1];MO.focus(0);MO.home();MO.draw();(async()=>{p.pos=MO.L.spur.jail.i;p.skip=1;p.at='jail';p.cell='jail';await MO.jump(0,p.pos,'🚓')})()}")
    for _k in range(300):
        v.step(66, 33); q = v.ev("()=>{const S=MO.L.spur.jail,P=MO.L.P[S.i],p=MO.Z.D[0].G.position;return [(p.x-P[0])*S.u[0]+(p.z-P[1])*S.u[1],MO.Z.D[0].ride||0]}")
        if q[1] and -.9 < q[0] < 2: break
    v.ev('()=>{__T.dr()}'); im = Image.open(io.BytesIO(v.pg.screenshot())).convert('RGB'); v.close(); im = im.resize((470, round(470 * im.height / im.width)), Image.LANCZOS); b = io.BytesIO(); im.save(b, 'WEBP', quality=64, method=6); out['mo_jail'] = {'s': 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode(), 'r': round(im.width / im.height, 3)}
RCD = '''DB.recs=['go','xq','wz','chess','go'].map((g,i)=>{const s=St.make(g);return {id:'r'+i,g,t:Date.now()-i*9e6,s:{...s,mv:Array(30+i*7).fill('x')},r:{w:i%2},me:0,lv:2+i%3,net:i==2}});DB.ptr=[['te',600],['te',-1050],['te',-250],['b2',120],['dk',0],['s7',30],['om',0]].map(([k,d],i)=>({id:'p'+i,k,t:Date.now()-i*47e5,n:21+i*3,net:i==4?1:0,lv:2,w:d>0?0:1,d,fav:i==1,sc:i==0?86:null,nm:['小宇','金爺','月牙','椒椒']}));await IDB.put('kv','mo:recs',[{id:'1',at:Date.now()-3e6,map:'tw',t:'🇹🇼 台灣・小滿、金爺、月牙、椒椒',w:'20 圈跑完',pl:0,as:512300,lap:20,g0:'{}',dec:Array(88).fill(1)},{id:'2',at:Date.now()-9e7,map:'jp',t:'🇯🇵 日本・小滿、金爺、月牙、椒椒',w:'只剩一人',pl:2,as:188400,lap:15,g0:'{}',dec:Array(51).fill(1)}]);'''
LBS = "window.P0=(n,c,k,nn,m,st)=>({n,c,at:1,seen:Date.now()+1e7,iv:3e5,rm:k&&{c:'1K7QMX',k,n:nn,m,s:1,st}});S.lbOk=3;S.nick='小宇';LB.live=()=>true;LB.up=async()=>{};await LB.load();LB.P={A:P0('阿明','man','b2',2,4,0),B:P0('小美','pri','mj',3,4,0),C:P0('老王','cai','xq',2,2,1),D:P0('婷婷','stu')};const t=Date.now();LB.H=[['A','阿明','man','大家好，有人要玩大老二嗎？'],['B','小美','pri','我我我！等我一下'],['A','阿明','man','',{c:'1K7QMX',k:'b2',n:2,m:4,s:1,st:0}],['D','婷婷','stu','剛剛那局好刺激 😂']].map((x,i)=>({id:i,u:x[0],n:x[1],c:x[2],x:x[3],rm:x[4],at:t-6e4*(9-i)}));LB.me='72BUTDLNYYSH';LB.D.F={A:{n:'阿明',c:'man',st:'ok'},D:{n:'婷婷',c:'stu',st:'ok'},E:{n:'小明',c:'jun',st:'in'}};LB.D.un={D:2};LB.sv=1;LB.SV={1:{n:5,at:Date.now()}};Object.values(LB.P).forEach(p=>{p.v=2;p.b=''});LB.num=i=>({1:5,2:78,3:100})[i]||0"
@G('net')
def _():
    J(LBS, 400)
    for t, n in (('room', 'lb_room'), ('chat', 'lb_chat'), ('fr', 'lb_fr')): go(f"LB.open2('{t}')", 1000); cap(n, y=70, h=460)
    go("INV.room('1K7QMX','b2')", 500); a.pg.wait_for_function("document.querySelector('.ivC img')", timeout=60000); a.wait(800); cap('net_card', '.ivC img', h=430)
    go("SCAN.start=()=>{};SCAN.open();SCAN.hi=10;SCAN.lo=.6;SCAN.hw=true;SCAN.zoom(1);const c=await INV.card({t:'　',s:'阿明 邀你來一局',l:'房　號',b:'1K7QMX',c:PGS.b2.c,u:INV.url('1K7QMX','b2'),ids:['man','pri','cai']});const v=$('.scV'),r=v.getBoundingClientRect(),f=$('.scM').getBoundingClientRect(),k=2,q=document.createElement('canvas');q.width=r.width*k;q.height=r.height*k;const x=q.getContext('2d'),z=f.width*k*.84/700,l=x.createLinearGradient(0,0,q.width,q.height);l.addColorStop(0,'#c99a68');l.addColorStop(.5,'#b58352');l.addColorStop(1,'#9c6b40');x.fillStyle=l;x.fillRect(0,0,q.width,q.height);x.strokeStyle='rgba(80,48,24,.28)';for(let i=0;i<9;i++){x.lineWidth=2+i%3;x.beginPath();for(let y=-10;y<=q.height+20;y+=20)x.lineTo(i*q.width/8+Math.sin(y*.008+i*1.7)*9,y);x.stroke()}x.translate((f.left+f.width/2-r.left)*k,(f.top+f.height/2-r.top)*k);x.scale(z,z);x.translate(-540,-1085);x.shadowColor='rgba(30,14,4,.55)';x.shadowBlur=60;x.shadowOffsetY=24;x.beginPath();x.roundRect(0,0,1080,1668,54);x.fillStyle='#120d0a';x.fill();x.shadowColor='transparent';x.clip();x.drawImage(c,0,0);q.style.cssText='position:absolute;inset:0;width:100%;height:100%';$('.scV video').replaceWith(q)", 900); cap('scan', '.scV', h=460)
    go("NET.lobby('b2')", 700); cap('net', y=80, h=440); J("TN.open('b2',{},2);TN.seats[1]={u:'x',n:'阿明',c:'jiao',seen:Date.now()};TN.seats[2]={u:'y',n:'小美',c:'mi',seen:Date.now()};document.querySelector('.sheet .shBody').innerHTML='<div class=ntW><div class=lbl>把房號告訴朋友</div><div class=ntC>1K7QMX</div><div id=ntP>'+TN.seatsHTML()+'<button class=btn>▶ 開始（3 人，缺的 1 位由電腦補）</button></div></div>'", 700); cap('net_wait', '.ntW', h=380); J('TN.off()')
    go("Object.assign(TN,{on:true,host:true,st:true,k:'te',o:{lim:1,bb:20},me:0,seats:[{u:myUid(),n:'小宇',c:'stu'},{u:'x',n:'阿明',c:'man'},{u:'y',n:'小美',c:'pri'},{ai:1,n:'',c:'yue'}]});PT.net={sc:[8200,7600,8000,8200]};VK.sheet()", 700); cap('ppl', '[data-k]', h=360); J("PT.net=null;TN.off()")
@G('nrm')
def _():   # 線上棋類的對局室、說句話
    J("S.nick='小宇';S.cast=['stu','jie','niu','man'];NET.R={code:'1K7QMX',send:async()=>true,close(){},on:()=>true,onFor:()=>0};NET.up=true;NET.host=true;NET.peer='阿明';NET.pu='x';NET.pc='jun';const q=PL.fresh('go',{init:{n:19,komi:7.5},me:0});for(const m of 'Q16 D4 Q3 D17 F17 C14 K17 R6 O3 R10 C6 F3'.split(' '))St.play(q.s,m);q.net={code:'1K7QMX',host:true,peer:'阿明',pu:'x',c:'jun'};NET.q=q;q.tc=TC.get('go','g20');CK.init(q);q.ck.L=[{m:742000,e:2},{m:815000,e:2}];setInterval(()=>{NET.seen=Date.now()},500);NET.seen=Date.now();NR.open(q);NCH.add({i:1,n:'阿明',x:'請多指教',at:Date.now()});NCH.add({i:0,me:1,n:'你',x:'👏 好棋！',at:Date.now()});NCH.add({i:1,n:'阿明',x:'',a:'data:audio/wav;base64,AAAA',d:3.2,at:Date.now()})", 1200); cap('net_rm')
    J("NCH.open()", 900); cap('net_say'); J("sheets[sheets.length-1].close()", 400); J("NET.R=null;NET.q=null;NR.close();NR.drop()", 400)
    J("S.goN=19;NET.lobby('go')", 900); cap('net_tc', '.tcG', ring='.tcG')
@G('soc')
def _():
    J(LBS + ";LB.sv=1;LB.SV={1:{n:5,at:Date.now()},2:{n:78,at:Date.now()},3:{n:100,at:Date.now()}};Object.values(LB.P).forEach(p=>{p.v=2;p.b=''});const D=864e5;Object.assign(LB.D.F.D,{at:Date.now()-99*D,pl:36,hi:Date.now()-3e5,b:'週末都在下棋，歡迎來挑戰！',ln:SOC.clean([{k:'ig',v:'ting.go'},{k:'li',v:'ting1234'},{k:'th',v:'ting.go'},{k:'yt',v:'https://www.youtube.com/@tinggo'}])});LB.D.F.A.at=Date.now()-40*D;S.pf={bio:'下棋、打牌都可以，輸了請我喝珍奶！',ln:SOC.clean([{k:'ig',v:'xiaoyu.go'},{k:'li',v:'xiaoyu88'}]),vis:'all'};LB.tx=async()=>'{}';const f0=LB.fmt;LB.fmt=u=>u.length<5?'8KQM-W3TZ-H5PD':f0(u)", 400)
    go("LB.open2('room')", 700); J("LB.num=i=>({1:5,2:78,3:100})[i]||0;LB.list=()=>[1,2,3,4];LB.servers()", 900); cap('lb_sv'); go("PF.edit()", 900); cap('pf_edit'); go("PF.V.D={at:1,b:LB.D.F.D.b,ln:LB.D.F.D.ln,st:{g:128,w:75}};PF.view('D')", 900); cap('pf_view', ring='.soG')
    J("const mk=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));return c.toDataURL('image/jpeg',.7)};const [im]=await INV.faces(['stu']);const th=mk(320,240,g=>{const l=g.createLinearGradient(0,0,0,240);l.addColorStop(0,'#8fc7e8');l.addColorStop(1,'#f7dcae');g.fillStyle=l;g.fillRect(0,0,320,240);g.drawImage(im,60,30,210,210)});const t=Date.now();LB.D.M.D=[{id:'1',x:'昨天那盤好精彩！',at:t-9e5},{id:'2',me:1,x:'我有剪成短片 😂',at:t-8e5,ok:1},{id:'3',me:1,x:'',md:{k:'img',id:'0'.repeat(16),sz:2e5,w:320,h:240,ty:'image/jpeg',th},at:t-7e5,ok:1,got:1},{id:'4',me:1,x:'',md:{k:'rec',id:'1'.repeat(16),sz:2e4,ty:'application/gzip',g:'xq',s:'小宇 對 婷婷・昨天'},at:t-6e5,ok:1,got:1},{id:'5',x:'',rm:{c:'1K7QMX',k:'mo',n:2,m:4,s:1,st:0},at:t-3e5}];LB.P.D.rm=null;DMM.fill=async()=>{}"); go("LB.dm('D')", 900); J("$('[data-a=plus]',LB.dsh.body).click()", 500); cap('dm', ring='.dmA'); J(X, 400); J("S.dmTip=1;LB.D.M.D=LB.D.M.D.slice(0,2).concat([{id:'6',me:1,x:'明天三點下棋嗎',at:Date.now()-6e4,ok:1,got:1}])"); go("LB.dm('D')", 900); J("LB.menu('D','6')", 700); cap('dm_menu')
    J(X, 400); J("LB.D.M.D=[{id:'1',x:'昨天那盤好精彩！',at:Date.now()-9e5},{id:'7',x:'要不要買，私下交易',at:Date.now()-5e4}]"); go("LB.dm('D')", 700); J("GUARD.report('D','7')", 800); cap('dm_rep')
    go("LB.D.M.D=LB.D.M.D.concat(Array.from({length:40},(_,i)=>({id:'z'+i,x:'a',at:1})));FC.open('D')", 5000); cap('fc')
    go("await FO.load();FO.on=true;const U=i=>'ABCDEFGHJK'[i].repeat(12),s=St.make('xq');['h2e2','h9g7','h0g2','i9h9'].forEach(m=>St.play(s,m));[['ask','xq','紅方怎麼突破這個陣形','婷婷','stu',s],['puz','mj','清一色，聽哪幾張？','老王','cai',{h:[0,0,0,1,2,3,4,5,6,7,8,8,8]}],['tip','mo','開局先搶車站的好處','小美','pri',null],['ask','go','這塊黑棋還能活嗎','阿明','man',St.make('go',{n:9,b:['C7','C6','D5'],w:['D7','D6','E5']})]].forEach(([k,g,ti,n,c,q],i)=>{const u=U(i),pid=u+'-0000000'+i;FO.P[pid]={pid,u,n,c,g,k,ti,x:i?'':'我試了幾種走法都被擋下來，有人知道怎麼繼續嗎？',q,im:'',at:Date.now()-i*47e6-1e6}});const p0=U(0)+'-00000000';const ra=U(3)+'-11111111',rb=U(2)+'-11111112';FO.R={[p0]:{[ra]:{pid:p0,rid:ra,to:'',u:U(3),n:'阿明',c:'man',x:'先出車，速度最快',mv:['i0h0'],at:Date.now()-4e5},[rb]:{pid:p0,rid:rb,to:ra,u:U(2),n:'小美',c:'pri',x:'我也覺得車先動',mv:null,at:Date.now()-2e5}}};FO.D.nt=[['at','小美','pri',2,'我也覺得車先動','紅方怎麼突破這個陣形',12],['re','阿明','man',3,'黑棋跳一手就活了','這塊黑棋還能活嗎',95],['jo','老王','cai',1,'聽三六九條','清一色，聽哪幾張？',400],['fr','阿宏','jun',4,'','',2100]].map(([k,n,c,u,x,ti,m],i)=>({k,id:'n'+i,pid:k==='fr'?'':p0,rid:rb,u:U(u),n,c,x,ti,at:Date.now()-m*6e4,sn:i>1?1:0,rd:i>1?1:0}));window.P1=p0;LB.open2('fo')", 1000); cap('fo_list'); go("FO.view(P1)", 1000); J("$('.foRh').scrollIntoView({block:'end'});$('.foBd').scrollIntoView({block:'start'})", 500); cap('fo_view', '.foRs'); J("IS_APP;NB.ntf=()=>{};NB.ntfBat=()=>{};NB.ntfApp=NB.ntfSys=()=>{};NB.ntfSt=()=>JSON.stringify({run:true,up:true,ago:8,free:true,off:[],maker:'OPPO'});S.ntf={bg:1,on:1,ask:1}"); go("NT.open()", 800); cap('nt_list');
@G('hl')
def _():
    rec = json.load(open(os.path.join(H, '..', 'test', 'data', 'hl_mj.json')))
    J(RCD); a.ev("async c=>{c.id='hx';c.t=Date.now()-5e5;await IDB.put('kv','ptr:hx',await REC.pack(c));DB.ptr=[{id:'hx',k:c.k,t:c.t,n:c.F.length,net:0,lv:2,w:0,d:30,nm:c.nm},...DB.ptr]}", rec); go("HL.home()", 900); cap('hl_home', ring='.hgR'); go("HL.open(REC.all().find(x=>x.id==='hx'))", 1500); cap('hl', ring='.hgP')
    a.ev("async()=>{const x=REC.all().find(y=>y.id==='hx'),H=await HL.of(x);await FILM.game(x,H,0)}"); J("const v=$('.fmP video');v.controls=false;v.pause();v.currentTime=9.3", 1500); cap('hl_film'); J(X + "DB.ptr=[];DB.recs=[];await IDB.put('kv','mo:recs',[])")
@G('rec')
def _():
    J(RCD); go("showTab('Home');REC.sheet()", 1200); cap('rec_all', y=96, h=470); J("document.querySelector('.sheet [data-f=te]').click()", 700); cap('rec_list', y=96, h=430, ring='[data-pk]'); J(X + "DB.ptr=[];DB.recs=[];await IDB.put('kv','mo:recs',[])")
    LAND(1); go("S.cast=['stu','bao','jie','dj'];S.ptSp='fast';S.t3d=false;PT.open('b2',{lv:2})", 2500); a.ev("async()=>{for(let i=0;i<4000&&!PT.done;i++){const v=PT.v;if(v&&v.turn===0&&!PT.sent){const g=b2g(v);PT.do({c:i%3?B2.ai(g,0,1,Math.random):(v.last?null:B2.ai(g,0,1,Math.random))})}await sleep(40)}}"); a.pg.wait_for_function("document.querySelector('.ptE')", timeout=60000); J('S.t3d=true;PT.draw()', 6000); cap('rec_end')
    J("PT.close();await sleep(600);const c=await REC.load(REC.list()[0].id);window.XR=c;await RV.open(c)", 1200); J(X + "await RP.open(XR,0);RP.play(false);const x=XR.rv.L.find(y=>y.g<3);RP.seek(x?x.f:RP.n>>1)", 4000); cap('rec_play'); LAND(0); J("RV.open(XR)", 1200); cap('rec_rv', y=80, h=430)
@G('set')
def _():
    go("S.aikey='';S.palette='earth';showTab('Set')", 900); cap('set_drop', '[data-seg=drop]', h=340, dy=90); cap('set_look', '[data-look-v=d3]', h=430, dy=110); cap('set_hap', '[data-seg=hapLv]', h=220); cap('set_ai', '#sA', h=330, dy=-20); go("ORI.sheet()", 700); cap('set_ori', y=80, h=430)
    go("showTab('Set');GDR.st={acct:'xiaoyu@example.com',nm:'小宇',last:Date.now()-18e4,sz:214000,dev:'d',auto:true};GDR.can=()=>true;GDR.native=()=>true;GDR.draw()", 700); cap('set_gd', '.gdBox', h=330); J("GDR.st.acct=''"); cap('set_bak', '[data-a=exp]', h=210, dy=30); cap('set_upd', '#updCard', h=330); go("PWA.ua='iPhone';PWA.ios=true;PWA.inapp=false;PWA.go()", 700); cap('pwa', y=70, h=420)
@G('v31')
def _():
    LAND(0); MOG('sea'); CL = "document.querySelectorAll('.moSay,.moBn').forEach(e=>e.remove());"
    J(CL + "const p=MO.g.P[1];p.items=['free','quake','home'];MO.info(p);for(let i=0;i<80&&!document.querySelector('.s3V.ok');i++)await sleep(100)", 1500); cap('mo_info', y=0, h=560, ring='.s3V')
    J("MO.itInfo('quake',MO.g.P[1])", 1200); cap('mo_item', y=0, h=560); J(X, 900)
    J(CL + "S.ovTip=1;document.querySelector('.mo [data-m=view]').click()", 4500); cap('mo_over', y=0, h=560); J("document.querySelector('.mo [data-m=ovx]').click()", 2500)
    J(CL + "const L=MO.L.P[8];MO.man=new THREE.Vector3(L[0],.9,L[1]);MO.mY=MO.Z.yaw;MO.btns()", 3500); J("MO.btns()", 200); cap('mo_hold', y=0, h=560, ring='.mo [data-m=me3]'); J("MO.close()")
@G('v30')
def _():
    LAND(0); go("S.cast=['stu','bao','jie','dj'];S.rub=true;PT.open('mj',{lv:2});for(let i=0;i<100&&!(T3.R&&T3.R.f30&&PT.v);i++)await sleep(100);await sleep(3000);PT.tok+=9", 3000)
    J("const p0=performance.now.bind(performance),r0=window.requestAnimationFrame.bind(window);let v=p0(),l=p0(),k=1;performance.now=()=>{const n=p0();v+=(n-l)*k;l=n;return v};window.requestAnimationFrame=f=>r0(()=>f(performance.now()));RUB.go(24,0);for(let i=0;i<400&&!(RUB.X&&RUB.X.rv<.34&&RUB.X.rv>-.1&&document.querySelector('.rub.r3'));i++)await sleep(40);k=0", 900); cap('pt_rub', y=0, h=560)
@G('v29')
def _():
    CL = "document.querySelectorAll('.moSay,.moBn').forEach(e=>e.remove());"
    MOG('jp'); J(CL + "const g=MO.g;g.P[1].laps=6;g.P[3].laps=9;MO.focus(1);MO.draw();setTimeout(()=>{MO.banner('🏠 '+MO.cn(1)+'落後 3 圈，<b>免費送回起點</b><br><small>多算一圈，薪水照領</small>',9000)},1800)", 2900); cap('mo_lag', y=60, h=420); J(CL + "const g=MO.g;g.P[3].laps=15;MO.draw();MO.focus(0);setTimeout(()=>MO.banner('🔥 決勝 5 圈！<br><small>更容易踩到別人的地，過路費多 15%，每圈再加 15%。小心破產！</small>',9000),1500)", 2700); cap('mo_f5', y=60, h=420)
    J(CL + "const st=setTimeout;window.setTimeout=(f,ms,...r)=>st(f,ms===5200?60000:ms,...r);const g=MO.g;g.P.forEach((p,i)=>{p.skip=0;delete p.cell;p.loan=0;p.cash=[42000,61000,30000,320000][i]});g.T.filter(x=>x.t==='prop').forEach((x,i)=>{x.own=i%5===4?-1:i%2?3:i%3;x.lv=x.own<0?0:x.own===3?[4,3,2,3][i%4]:i%3});const E=MOD.eqPlan(g);MO.eqBoard(E)", 3200); cap('mo_eq', y=100, h=470); J(X + "MO.close()")
    for k, n, w in (('jp', 'mo_mg2', 23000), ('dg', 'mo_mg3', 23000)):
        MOG(k); J("MG.run('%s',4321,MO.g.P.map((q,i)=>({q,me:i===0,v:i?MG.ai('%s',2):null})))" % (k, k), w); cap(n, y=0, h=560); J(X + "MO.close()")
@G('v28')
def _():
    J(LBS + ";LB.D.M.A=[{id:'1',x:'你在玩環遊地王嗎？',at:Date.now()-9e4},{id:'2',me:1,x:'對啊，我第一名 😎',at:Date.now()-6e4,ok:1},{id:'3',x:'等你打完來一局麻將！',at:Date.now()-2e4}]", 400)
    MOG('tw'); J("document.querySelectorAll('.moSay,.moBn').forEach(e=>e.remove());const g=MO.g;g.turn=0;MO.focus(0);MO.rq={p:g.P[0],aim:0,st:'idle',left:21,res(){}};MO.draw();FLT.open('A')", 2600); cap('flt', y=90, h=460, ring='.flW'); J("FLT.close();MO.rq=null;MO.rp={d:[],bar:1,pz:1};MRP.S=Array.from({length:96},(_,i)=>({n:0,i:i%4,lp:1+(i/8|0)}));MRP.i=41;MRP.b=null;MO.bar()", 1500); cap('mo_rp', y=732-300, h=300, ring='.moR8'); J("MO.rp=null;MRP.S=[];MO.close()")
    go(LBS + ";NB.ntf=()=>{};NB.ntfNow=()=>{};NTF.nat=()=>true;S.ntf={bg:1};NB.ntfSt=()=>JSON.stringify({run:true,up:true,ago:3,perm:true,free:true,exact:true,quiet:'',maker:'OPPO',off:[],gn:0,gm:0});NTF.sheet();NTF.tR={at:Date.now(),pop:{ok:true,off:[],perm:true},net:{ok:true,ms:640,run:true}}", 1600); cap('ntf', y=80, h=460, ring='.nfB')
def fresh():
    global a
    if a: a.close()
    a = App(W0, H0, eng=True, scale=2); J("S.sound=false;S.voice=false;S.nxSec='0';S.lbOk=3;for(const k in PGS)(S.ptSeen=S.ptSeen||{})[k]=1;S.ori={}")
T3S = 0
for n, f in F:
    if only and n not in only: continue
    fresh()
    try: f()
    except Exception: print('✗', n); traceback.print_exc(limit=2)
    print(n, len(out), [e[:200] for e in a.err if 'GL Driver' not in e][:3], flush=True); json.dump(out, open(OUT, 'w'))
if a: a.close()
print(len(out), sum(len(x['s']) for x in out.values()) // 1024, 'KB')
