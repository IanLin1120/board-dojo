"""實景動畫演到一半：按跳過、直接離開遊戲、切到背景，都不能卡住或留下東西"""
from vt import VA; from hud import MK
bad=0
def ok(n,c,x=''):
    global bad; bad+=not c; print('✅' if c else '❌',n,'' if c else x,flush=True)
def go():
    a=VA(356,732,scale=1); a.ev("S.voice=false;S.sound=false;0"); a.ev(MK,['tw',.18,'']); a.wait(3500); a.on(); a.step(600); return a
def play(a,js,t=3):
    a.ev("js=>{window.__dn=0;Promise.resolve(eval(js)).then(()=>{__dn=1}).catch(e=>{__dn='x '+(e.stack||e)});0}",js)
    for i in range(80):
        a.step(200,50)
        if a.ev("!!(GND.X&&GND.X.v)&&GND.X.t")>t: return True
    return False
a=go()
ok('演到一半',play(a,"MO.disaster('quake',MO.g.P[0])")); a.ev("document.querySelector('.gnSk').click()"); a.step(6000,50); ok('跳過後回到棋盤',a.ev("[GND.on|0,IM.on|0,MO.Z.hold|0,!!document.querySelector('.gnSk,.gnCv.on')]")==[0,0,0,False],a.ev("[GND.on|0,IM.on|0,MO.Z.hold|0]")); a.step(9000,50); ok('天災繼續結算完',a.ev("__dn")==1,a.ev("__dn"))
ok('第二次照樣能演',play(a,"MO.disaster('wind',MO.g.P[2])",2)); a.ev("MO.close()"); a.step(4000,50); ok('演到一半離開：畫面收乾淨',a.ev("[GND.on|0,IM.on|0,!!MO.el,!!document.querySelector('.gnSk,.gnCv,.imL')]")==[0,0,False,False],a.ev("[GND.on|0,IM.on|0,!!MO.el,!!document.querySelector('.gnSk,.gnCv,.imL')]"))
e=[e[:200] for e in a.err if 'GL Driver' not in e and 'willRead' not in e and 'KHR' not in e]; ok('沒有錯誤',not e,e[:4]); a.close()
a=go(); ok('末日演到一半',play(a,"(MO.doomK='comet',MO.doom())")); a.ev("MO.close()"); a.step(4000,50); a.ev("()=>{window.__T.on=0}"); a.wait(300); a.ev(MK,['jp',.18,'']); a.wait(3500); ok('離開後能再開一局',a.ev("!!(MO.el&&MO.Z&&MO.Z.D.length===4)")); e=[e[:200] for e in a.err if 'GL Driver' not in e and 'willRead' not in e and 'KHR' not in e]; ok('沒有錯誤',not e,e[:4]); a.close()
a=go(); a.ev("()=>{S.moSp='fast';MO.fxOn=()=>false}"); a.ev("()=>{window.__g=0;const p=GND.play;GND.play=async(...x)=>{__g++;return p(...x)}}"); play(a,"MO.disaster('quake',MO.g.P[0])",99); ok('動畫關掉時不演實景',a.ev("__g")==0 and a.ev("__dn")==1,a.ev("[__g,__dn]")); a.close(); print('問題',bad)
