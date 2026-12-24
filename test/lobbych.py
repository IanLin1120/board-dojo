"""線上房間換角色：朋友和房主各自換，對方看得到，開局用新角色（以下沿用 b44 的開房）：兩支手機（房主＋一位朋友）＋一位電腦，全部 AI 代打跑完一局，兩邊最後的狀態要一模一樣"""
import sys, json, time; from h import App
FAKE="window.Room=(code,h)=>{window.__h=h;const R={code,me:'x'+Math.random(),up:true,send(o){(window.__out=window.__out||[]).push(JSON.stringify(o));return Promise.resolve(true)},close(){}};setTimeout(()=>h.up(true),30);return R};"
A=App(412,892,scale=1); B=App(412,892,scale=1,p=A.p)
for x in (A,B): x.ev("IDB.del('kv','mo:save');S.voice=false;S.nxSec='0';"+FAKE)
def pump(n=1):
    for _ in range(n):
        for s,d in ((A,B),(B,A)):
            L=s.ev("(()=>{const o=window.__out||[];window.__out=[];return o})()")
            if L: d.ev("L=>L.forEach(s=>window.__h&&window.__h.msg({...JSON.parse(s),k1:'k'}))", L)
        A.wait(120)
A.ev("MN.o={map:'tw',lap:5,dice:2,catch:1,lv:2,veh:'car',bz:38,sh:'heart'};MN.sz=3;MN.link('1ABCDE',true);MN.S=[{u:myUid(),n:'阿房',c:'man',v:'sedan'}];1")
B.ev("S.nick='小B';S.moO={veh:'pumpkin'};MN.link('1ABCDE',false);1")
pump(15)
print('房主看到的座位', A.ev("MN.S.map(s=>s&&s.n)"), '朋友看到的', B.ev("MN.S.map(s=>s&&s.n)"))

print('一開始', A.ev("MN.S.map(s=>s&&s.c)"))
A.ev("MN.lobby(MN.o);1"); B.ev("MN.lobby({...MN.o,...(MN.o||{})});1"); A.wait(500)
print('按鈕', A.ev("!!document.querySelector('[data-wh]')"), B.ev("!!document.querySelector('[data-wh]')"))
for x,c in ((A,'wu'),(B,'ala')):
    x.ev("document.querySelector('[data-wh]').click()"); x.wait(700); x.ev("c=>document.querySelector('[data-ch='+c+']').click()",c); x.wait(300)
    if x is B: x.shot('lb1')
    x.ev("document.querySelector('.shFoot [data-ok]').click()"); x.wait(500); pump(10)
A.shot('lb2'); print('換完', A.ev("MN.S.map(s=>s&&s.c)"), B.ev("MN.S.map(s=>s&&s.c)"), A.ev("[S.cast,(S.moO||{}).cs]"))
A.ev("MN.start();1"); pump(25); print('開局', A.ev("MO.g.P.map(p=>p.id)"), B.ev("MO.g&&MO.g.P.map(p=>p.id)"))
for n,x in (('A',A),('B',B)): print(n,'錯誤',[e for e in x.err if 'GL Driver' not in e and "reading 'up'" not in e][:3])
B.b.close(); A.close()
from PIL import Image
c=Image.new('RGB',(824,892))
for i,n in enumerate(('lb1','lb2')): c.paste(Image.open(f'/tmp/s_{n}.png').convert('RGB').resize((412,892)),(i*412,0))
c.save('/tmp/s_c.jpg',quality=88)
