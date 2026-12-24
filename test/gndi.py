"""實景動畫接進遊戲：從遊戲裡真的觸發天災、末日、天神、惡魔。
1) 演完棋盤有還原 2) 開著實景和關掉實景，牌局結果一模一樣 3) 過程中的字幕和按鈕不重疊 。gndi.py [寬x高] [地圖] [項目…]"""
import sys,time,json
from vt import VA,sheet; from hud import MK
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '356x732').split('x')); mp=sys.argv[2] if len(sys.argv)>2 else 'tw'
IT=sys.argv[3:] or ['quake','wind','meteor','doom:wave','doom:twist','god','jinx','visit1','visit0']
JS={'quake':"MO.disaster('quake',MO.g.P[0])",'wind':"MO.disaster('wind',MO.g.P[0])",'meteor':"MO.disaster('meteor',MO.g.P[2])",'god':'MO.god()','jinx':'MO.jinx()','visit1':'MO.visit(true)','visit0':'MO.visit(false)'}
R={}; F=[]; bad=0
for on in (1,0):
    a=VA(W,H,scale=1); a.ev("S.voice=false;S.sound=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if W>H else "")); a.ev(MK,[mp,.18,'']); a.wait(3500); a.on(); a.step(600)
    a.ev("on=>{S.gnd=!!on;const T=__T,d0=T.dr;T.dr=()=>{const X=GND.X;if(X&&X.v)T.r0(X.s,X.cam);else d0()};MO.choose=async(p,L)=>0;if(MO.dec)MO.dec=async()=>null;MO.decAll=async()=>[];window.__inf=[];const c=console.info;console.info=(...a)=>{__inf.push(a.join(' ').slice(0,300));c(...a)};let sd=5;MO.rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;MO.seed=x=>{sd=x}}",on)
    for n,it in enumerate(IT):
        js=JS.get(it) or f"(MO.doomK='{it[5:]}',MO.doom())"; t0=time.time()
        a.ev("([js,s])=>{MO.seed(s);window.__dn=0;window.__mx=0;Promise.resolve(eval(js)).then(()=>{window.__dn=1}).catch(e=>{window.__dn='x '+(e.stack||e)});0}",[js,77+n]); t=0; sh=0; seen=0; ov=[]
        while a.ev("window.__dn===0") and t<60000:
            a.step(400,50); t+=400
            q=a.ev("GND.X&&GND.X.v?GND.X.t:-1")
            if on and q>0: seen=1
            if on and it in('god','jinx','visit0') and q>3 and not sh: sh=1; a.ev("__T.dr()"); f=f'/tmp/s_i{n}.png'; a.pg.screenshot(path=f); F.append(f); ov=a.ev("(()=>{const V=['.mtG span','.gnSk','.moBn'].map(s=>[...document.querySelectorAll(s)]).flat().filter(e=>e.offsetWidth&&+getComputedStyle(e.closest('.mtG')||e).opacity>.3).map(e=>[e.className||e.tagName,e.getBoundingClientRect()]),R=[];V.forEach(([a,p],i)=>V.slice(i+1).forEach(([b,q])=>{if(Math.min(p.right,q.right)-Math.max(p.left,q.left)>2&&Math.min(p.bottom,q.bottom)-Math.max(p.top,q.top)>2)R.push(a+'×'+b)}));V.forEach(([a,p])=>{if(p.left<0||p.right>innerWidth+1||p.bottom>innerHeight+1)R.push(a+' 超出畫面')});return R})()")
            if on and it not in('god','jinx','visit0','visit1') and seen and q<0 and sh<1: sh=1; a.step(700); F.append(a.pic(f'i{n}'))
        a.step(900,50); st=a.ev("[__dn,MO.Z.hold|0,IM.on|0,GND.on|0,MO.evOn|0,!!document.querySelector('.gnCv.on:not(.go),.gnSk,.imL'),MO.el.classList.contains('imm'),MO.Z.ev?1:0]"); g=a.ev("JSON.stringify([MO.g.P.map(p=>[p.cash,p.fx,p.items,p.at,p.skip,p.pos]),MO.g.T.map(x=>[x.own,x.lv,x.gold,x.fest]),(MO.g.sc||[]).length])"); R[(it,on)]=g
        ok=st[0]==1 and not any(st[1:]) and (seen or not on) and not ov
        if not on: ok=ok and R[(it,1)]==g
        bad+=not ok; print('OK ' if ok else 'BAD','實景' if on else '簡單',it,'遊戲內',round(t/1000,1),'秒',st if not ok else '',ov,'' if on or R[(it,1)]==g else '結果不同', a.ev("__inf.splice(0).filter(x=>/實景|末日|神靈/.test(x)).slice(0,3)"),round(time.time()-t0),flush=True)
        if not on and R[(it,1)]!=g: print(R[(it,1)][:600]); print(g[:600]); break
    print('記憶體',a.ev("JSON.stringify(MO.Z.r.info.memory)"),[e[:260] for e in a.err if 'GL Driver' not in e and 'willRead' not in e][:5]); a.close()
print('問題',bad)
if F: sheet(F,'/tmp/s_gndi.jpg',5 if H>W else 3,380 if H>W else 640)
