"""環遊地王：天神多給窮人一個祝福、惡魔多給有錢人一個詛咒、怨氣 30/45/60/80%、末日一定有房子倒（真的畫面跑一次，看有沒有錯誤）"""
from h import App
from hud import MK
a=App(356,732,scale=1); a.ev(MK,['tw',.2,'']); a.wait(6000); a.ev("(()=>{MO.sp=()=>.25;MO.rq=null;const g=MO.g;g.turn=1;g.fo={tn:99,l:'',t:-99,b:-99};g.P.forEach(p=>p.items=[]);MO.draw()})()")
def run(js,t=90):
    a.ev("()=>{window.__d=0;(async()=>{"+js+"})().then(()=>{window.__d=1}).catch(e=>{window.__d='錯誤 '+e.message})}")
    for _ in range(t*2):
        a.wait(500); d=a.ev("window.__d")
        if d: return d
    return '逾時'
L="MO.g.log.slice(-14).map(x=>x.t).filter(x=>/額外|放過|末日結果|怨氣/.test(x))"
for i in range(3): print('天神',run("await MO.god()"),a.ev(L)[-1:])
for i in range(3): print('惡魔',run("await MO.jinx()"),a.ev(L)[-2:])
print('怨氣',a.ev("(()=>{const g=MO.g,p=g.P[1],o=[];g.P.forEach(q=>{q.wk=0;q.woe=0});p.cash=10;g.T.forEach(x=>{if(x.own===1)x.own=-1,x.lv=0});for(let i=0;i<5;i++){MOD.woeTick(g,p);o.push(p.woe)}return o})()"))
g=a.ev("(()=>{const g=MO.g;g.P.forEach(p=>p.laps=5);g.endF=0;return MOD.woeGo(g,g.P[1])})()"); print('80% 馬上爆發',g); assert g
a.ev("(()=>{const g=MO.g;g.dm=null;MOD.dmPlan(g);g.dm.who=1;g.T.forEach(x=>{if(x.t==='prop'){x.lv=0;x.own=-1}});const P=g.T.filter(x=>x.t==='prop');[0,2,3].forEach((o,i)=>{P[i].own=o;P[i].lv=1})})()"); print('末日（每人只有一棟）',run("await MO.doom()",150),a.ev(L)[-2:],a.ev("MO.g.P.map(p=>p.woe)")); a.shot('bless')
print([e for e in a.err if 'GL Driver' not in e and 'KHR' not in e and 'WebSocket' not in e][:4]); a.close()
