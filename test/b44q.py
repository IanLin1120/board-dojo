"""環遊地王線上：兩支手機（房主＋一位朋友）＋一位電腦，全部 AI 代打跑完一局，兩邊最後的狀態要一模一樣"""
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
for x in (A,B): x.ev("MO.sp=()=>.08;MO.afk=1;MG.run=()=>new Promise(r=>setTimeout(()=>r(Math.round(Math.random()*100)),300+Math.random()*2500));{const o=MO.decAll;MO.decAll=async(...a)=>{const f=MO.afk;MO.afk=0;try{const v=await o(...a);(window.__V=window.__V||[]).push(v);return v}finally{MO.afk=f}}};if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})};1")
st="JSON.stringify([MO.g.P.map(p=>[p.cash,p.pos,p.out]),MO.g.T.map(x=>[x.own,x.lv])])"
for x in (A,B): x.ev("MO.Z.r.render=()=>{};MO.fxOn=()=>false;0")
t0=time.time(); k0=0
while time.time()-t0<540:
    pump(8)
    k0+=1
    if k0%25==0: print(round(time.time()-t0),A.ev('[MO.g.turn,MOD.top(MO.g)+1,MO.g.dec.length,MO.g.bal,(MO.g.log.slice(-1)[0]||{}).t]'),B.ev('[MO.g.turn,MO.g.dec.length]'),flush=True)
    oa,ob=A.ev("!!(MO.g&&MO.g.over)"),B.ev("!!(MO.g&&MO.g.over)")
    if oa and ob: break
print('兩邊都結束', oa, ob, '選擇數', A.ev("MO.g.dec.length"), B.ev("MO.g.dec.length"))
SA,SB=A.ev(st),B.ev(st); print('狀態一致', SA==SB); print('小遊戲分數一致',A.ev('window.__V')==B.ev('window.__V'),A.ev('window.__V')); print('格數與形狀',A.ev('[MO.g.T.length,MO.L.sh]'),B.ev('[MO.g.T.length,MO.L.sh]')); print('任務',A.ev('MO.g.P.map(p=>p.mok)'),B.ev('MO.g.P.map(p=>p.mok)'))
if SA!=SB: print(SA[:400]); print(SB[:400])
B.ev("MN.chatOpen();MN.post('哈囉');1"); pump(5); print('聊天收到', A.ev("MN.chat.map(m=>m.x)"))
for n,x in (('A',A),('B',B)): print(n,'錯誤',[e for e in x.err if 'GL Driver' not in e][:4])
B.b.close(); A.close()
