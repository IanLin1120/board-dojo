"""歡樂牌桌：機器人透過真正的按鈕把每種遊戲玩到結束。時間加速。用法：b5.py 局數 2d|3d [遊戲,..]"""
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from h import *
FAST="{const st=window.setTimeout;window.setTimeout=(f,t,...a)=>st(f,t>60?t/14:t,...a)}"
BOT='''(()=>{const q=s=>document.querySelector(s);window.BOT=()=>{const v=PT.v,k=PT.k;if(!v||PT.done||PT.sent)return;const E=s=>{const b=q('.ptM '+s)||q('.ptB '+s);if(b&&!b.disabled){b.click();return true}return false},R=Math.random;
if(k==='b2'&&v.turn===0){E('[data-x=hint]');if(PT.sel.length)E('[data-x=play]');else if(v.last)E('[data-x=pass]');else throw Error('領牌沒有提示')}
else if(k==='s7'&&v.turn===0){E('[data-x=hint]');E('[data-x=play]')}
else if(k==='bj'){if(v.phase==='bet'&&!v.bets[0])E('[data-x=bet]');else if(v.turn===0){const b=BJ.best(v.hands[0],v.deal[0],v.hands[0].length===2);E(b==='H'?'[data-x=hit]':b==='S'?'[data-x=stay]':'[data-x=dbl]')}}
else if(k==='om'&&v.turn===0){if(R()<.1)E('[data-x=shuf]');const i=R()*v.n[v.from]|0;if(T3.on()){T3.onPick&&T3.onPick(i);T3.onPick&&T3.onPick(i)}else{const B=()=>document.querySelectorAll('.ptB [data-x=take]')[i];B()&&B().click();B()&&B().click()}}
else if(k==='lb'){if(v.ask)E(R()<.25?'[data-x=call]':'[data-x=nocall]');else if(v.turn===0){PT.sel=[];let c=v.rk>=0?v.hand.find(c=>lr(c)===v.rk):null;if(c==null)c=v.hand[0];E('[data-c="'+c+'"]');if(PT.rk==null&&v.rk<0)E('[data-x=rk]');E('[data-x=play]')}}
else if(k==='xm'){if(v.ask)E(v.ask[0].a==='hu'||R()<.5?'[data-x=cl]':'[data-x=cpass]');else if(v.act){if(E('[data-x=zimo]'))return;const d=v.rate[0].k;if(E('[data-c="'+d+'"]'))E('[data-x=play]')}}
else if(k==='dk'&&v.turn===0&&v.moves.length){const m=v.chain>=0?v.moves[0]:v.moves[R()*v.moves.length|0];if(R()<.04)E('[data-x=hint]');if(m.stop)E('[data-x=stop]');else{const C=i=>T3.on()?T3.onCell&&T3.onCell(i):E('[data-x=cell][data-i="'+i+'"]');if(m.i!=null)C(m.i);else{if(v.chain<0)C(m.f);C(m.t)}}}
else if(k==='n9'&&v.turn===0){E('[data-x=hint]');if(PT.sel.length)(E('.ptK [data-x=go].pri')||E('[data-x=go]'))}
else if(k==='ht'&&PT.hs&&!PT.hs.did){const hit=(v.top>>2)===(v.cnt-1)%13,t=q('.htT');if(t&&R()<(hit?.2:.004)){const b=t.getBoundingClientRect(),x=b.left+b.width/2+(R()<.06?b.width*.8:0),y=b.top+b.height/2;t.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true,clientX:x,clientY:y}))}}
else if(k==='cc'&&v.turn===0&&!PT.anim){E('[data-x=hint]');const t=PT.hint&&PT.hint[1];if(t!=null){if(T3.on())T3.onStar&&T3.onStar.tap(t);else{const b=q('.ptB [data-i="'+t+'"]');b&&b.dispatchEvent(new MouseEvent('click',{bubbles:true}))}}}
else if(k==='gm'&&v.turn===0){const c=[...v.b.keys()].filter(i=>!v.b[i]&&!v.fb.includes(i)),r=TB.gm.ai({...TB.gm.of(v),turn:0},0,2,R);PT.sel=[r.i!=null&&!v.b[r.i]?r.i:c[0]];PT.hint=null;GMU.go()}
else if(k==='te'&&v.act){const r=R();if(r<.1)E('[data-x=hint]');if(r<.2&&v.to)E('[data-x=fold]');else if(r>.75&&E('[data-x=raise]'));else E('[data-x=call]')}
else if(k==='mj'){if(v.ask)E(v.ask[0].a==='hu'||R()<.6?'[data-x=cl]':'[data-x=cpass]');else if(v.act){if(v.self.length&&E('[data-x=self]'))return;const d=mjDiscards(v.V)[0].k;if(E('[data-c="'+d+'"]'))E('[data-x=play]')}}};
window.PLAY=async([k,n,o])=>{const log=[];PT.open(k,o||{});for(let r=0;r<n;r++){if(PT.done){if(PT.hold)q('.ptB').click();(q('.pty [data-x=again]')||q('.pty [data-x=rebuy]')).click()}let t=0;while(!PT.done&&t++<9000){await new Promise(z=>setTimeout(z,4));BOT()}if(!PT.done)return log.concat('第'+(r+1)+'局卡住 '+JSON.stringify({v:PT.v,sent:PT.sent}).slice(0,500));const d=PT.done.d;if(d&&k!=='bj'&&d.reduce((a,b)=>a+b,0)!==0)log.push('分數不平 '+d);log.push(PT.done.t.slice(0,14))}return log}})()'''
OPT={'gm':{'gr':'no33','op':'free','sz':15},'te':{'lim':1,'bb':20},'dk':{'rule':'std','rook':0},'dk2':{'rule':'an','rook':1},'lb':{'decks':1},'lb2':{'decks':2},'om':{'jk':1},'om2':{'jk':2},'n9':{'z':0},'n92':{'z':1},'ht':{'sp':2},'cc':{'n':2,'long':0},'cc3':{'n':3,'long':1}}
if __name__=='__main__':
    R=[]; G=sys.argv[3].split(',') if len(sys.argv)>3 else ['b2','s7','bj','om','om2','lb','lb2','xm','mj','dk','dk2','n9','n92','ht','cc','cc3','gm','te']; d3=sys.argv[2]=='3d'; n=int(sys.argv[1])
    a=App(*((800,360) if 'land' in sys.argv else (360,780)),scale=1,init=FAST); a.ev(f"()=>{{for(const k in PGS)(S.ptSeen=S.ptSeen||{{}})[k]=1;S.t3d={'true' if d3 else 'false'};S.sound=false;S.voice=false}}"); a.ev(BOT)
    if d3: a.ev('async()=>{const Z=await T3.init();Z.r.render=()=>{}}')   # 軟體模擬的 GPU 很慢，只驗流程與物件，不真的畫
    for g in G:
        k=g[:2]; L=a.ev('x=>PLAY(x)',[k,n,{'o':OPT.get(g,OPT.get(k,{})),'lv':3 if k=='cc' else 2}]); ok=len(L)==n and not any('卡住' in x or '不平' in x for x in L); R.append(ok); print('✓' if ok else '✗','3D' if d3 else '平面',g,L[:8],flush=True); a.ev("()=>PT.close()"); a.wait(200)
    E=[x for x in a.err if 'GL Driver' not in x]; print(E[:5]); R.append(not E); a.close(); print(sum(R),'/',len(R)); sys.exit(0 if all(R) else 1)
