"""環遊地王線上聊天：預設句、自己打字、髒話、對方看得到對話框（以下沿用 b44 的開房）：兩支手機（房主＋一位朋友）＋一位電腦，全部 AI 代打跑完一局，兩邊最後的狀態要一模一樣"""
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
A.ev("MN.start();1"); pump(20)
print('朋友開局', B.ev("!!(MO.g&&MO.el)"), B.ev("MO.mine()"), B.ev("MO.g&&MO.g.P.map(p=>p.veh)"))

for x in (A,B): x.ev("window.__bb=[];{const b=MO.bubble;MO.bubble=function(i,s){__bb.push([i,String(s)]);return b.apply(this,arguments)}};0")
def tap(x,js): x.ev(js); x.wait(300); pump(8)
print('按鈕', A.ev("!!document.querySelector('.mtC')"), B.ev("!!document.querySelector('.mtC')"))
A.ev("document.querySelector('.mtC').click()"); A.wait(700); print('線上聊天視窗', A.ev("[document.querySelectorAll('.mtQ button').length,!!document.querySelector('[data-rec]'),!!document.querySelector('#mnT')]")); A.shot('cn1')
tap(A,"document.querySelector('.mtQ button').click()"); print('朋友收到預設句', B.ev("[MN.chat.map(m=>m.x),__bb.filter(b=>b[1]==='大家好！')]"), '自己看到', A.ev("__bb.filter(b=>b[1]==='大家好！')"))
B.wait(1000); B.ev("document.querySelector('.mtC').click()"); B.wait(600); tap(B,"(()=>{document.querySelector('#mnT').value='等等我去倒水';document.querySelector('[data-snd]').click()})()"); print('房主收到自己打的', A.ev("MN.chat.map(m=>m.x)"), A.ev("__bb.slice(-2)")); B.wait(1000)
tap(B,"(()=>{const n=document.querySelector('#mnT');if(n){n.value='幹你娘';document.querySelector('[data-snd]').click()}else MT.post('幹你娘')})()"); print('髒話沒有送到', A.ev("MN.chat.map(m=>m.x)"))
for n,x in (('A',A),('B',B)): print(n,'錯誤',[e for e in x.err if 'GL Driver' not in e][:3])
A.close(); B.close()
