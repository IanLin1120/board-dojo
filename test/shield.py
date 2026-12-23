"""防護罩第一圈收購、超前被攔、出獄補發的畫面和規則。shield.py"""
from vt import VA; from hud import MK
from PIL import Image
R=[]
def ok(n,v,x=''): R.append(bool(v)); print('✓' if v else '✗',n,x if not v or x else '',flush=True)
a=VA(356,732,scale=1.5); a.ev("S.voice=false;S.sound=false;0"); a.ev("()=>{window.__turn=MO.turn;MO.saleDay=async()=>{MO.g.sale=1};MO.dzCheck=async()=>{};MO.evPlay=async()=>{};0}"); a.ev(MK,["tw",.18,""]); a.wait(2500); print("開好",flush=True); NR="()=>{const r=MO.Z&&MO.Z.r;if(r&&!r.__o){r.__o=r.render;r.render=()=>{}}}"; YR="()=>{const r=MO.Z&&MO.Z.r;if(r&&r.__o){r.render=r.__o;delete r.__o}}"; a.ev(NR)
def PIC(f): a.ev(YR); a.wait(500); a.pg.screenshot(path=f); a.ev(NR)
CS="const cs=()=>{sheets.slice().forEach(t=>t!==MO.me&&t.close())};"
SET="const g=MO.g,p=g.P[0],q=g.P[1];MO.afk=0;MO.rq=null;g.P.forEach(z=>{z.laps=0;z.out=false;z.skip=0;delete z.cell;delete z.cmp;delete z.spL;z.items=[];z.fx={}});p.cash=60000;p.shield=1;const x=g.T.filter(t=>t.t==='prop')[4];x.own=1;x.lv=0;x.angel=0;"
a.ev("()=>{"+CS+"cs();"+SET+"window.__x=x;window.__p=MO.prop(p,x);0}"); a.wait(900); PIC('/tmp/s_sh1.png')
T=a.ev("sheets[sheets.length-1].el.innerText.replace(/\\n+/g,' ')"); ok('第一圈防護罩：說明能收購','還可以花' in T and '第一圈也行' in T,T[:150])
a.ev("()=>{[...sheets[sheets.length-1].el.querySelectorAll('button')].find(b=>/防護罩/.test(b.textContent)).click();0}")
a.wait(6000); a.wait(300); PIC('/tmp/s_sh2.png'); T=a.ev("sheets[sheets.length-1].el.innerText.replace(/\\n+/g,' ')"); ok('用掉後跳出收購','要收購嗎' in T,T[:120])
a.ev("()=>{[...sheets[sheets.length-1].el.querySelectorAll('button')].find(b=>/^收購/.test(b.textContent)).click();0}"); a.wait(6000); ok('收購成功、旗標清掉',a.ev("[__x.own===0,MO.g.P[0].shield===0,MO.g.P[0].shT===undefined,MOD.tk1(MO.g.P[0])]")==[True]*4,a.ev("[__x.own,MO.g.P[0].shield,MO.g.P[0].shT,MOD.tk1(MO.g.P[0])]"))
a.ev("()=>{"+CS+"cs();"+SET+"p.cash=2000;x.own=1;window.__x=x;window.__p=MO.prop(p,x);0}"); a.wait(900); T=a.ev("sheets[sheets.length-1].el.innerText.replace(/\\n+/g,' ')"); ok('現金不夠會寫差多少','現金還差' in T,T[:130]); a.ev("()=>{[...sheets[sheets.length-1].el.querySelectorAll('button')].find(b=>/照付/.test(b.textContent)).click();0}"); a.wait(4000)
# 超前
r=a.ev("()=>{"+CS+"cs();"+SET+"p.laps=5;q.laps=3;g.P[2].laps=3;g.P[3].laps=3;p.pos=0;g.P.slice(1).forEach(z=>z.pos=0);const o=[MOD.lapGap(g,p),MOD.spdP(g,p),MOD.lockN(g,p,'jail'),MOD.lockN(g,p,'hosp'),MOD.lockN(g,q,'jail')];p.laps=3;o.push(MOD.spdP(g,p),MOD.lockN(g,p,'jail'));p.laps=5;window.__c0=p.cash;window.__l=MO.lock(p,'jail');return o}"); ok('領先兩圈：會被攔、關兩回合；平手不會',r[0]==2 and r[1]>.3 and r[2:5]==[2,1,1] and r[5:]==[0,1],r)
a.wait(700); PIC('/tmp/s_sh3.png'); a.wait(6000); ok('進監獄停兩回合',a.ev("[MO.g.P[0].skip,MO.g.P[0].cell,MO.g.P[0].cmp,MOD.cmpV(MO.g.P[0])]")==[2,'jail',1,18000],a.ev("[MO.g.P[0].skip,MO.g.P[0].cell,MO.g.P[0].cmp,MOD.cmpV(MO.g.P[0])]"))
a.ev("()=>{MO.info(MO.g.P[0]);0}"); a.wait(900); PIC('/tmp/s_sh4.png'); T=a.ev("sheets[sheets.length-1].el.innerText.replace(/\\n+/g,' ')"); ok('狀態寫剩兩回合和補發','剩 2 回合' in T and '補發 $18,000' in T); a.ev("()=>{sheets[sheets.length-1].close();0}"); a.wait(400)
for i in (1,0):
    a.ev("()=>{window.__t=__turn(MO.g.P[0]);0}"); a.wait(5000); ok(f'休息後剩 {i} 回合',a.ev("MO.g.P[0].skip")==i,a.ev("MO.g.P[0].skip"))
a.ev("()=>{window.__c0=MO.g.P[0].cash;window.__n0=MO.g.P[0].items.length;MO.ask=async()=>new Promise(()=>{});__turn(MO.g.P[0]);0}"); a.wait(2600); PIC('/tmp/s_sh5.png'); a.wait(5000); ok('出獄補發薪水和道具',a.ev("[MO.g.P[0].cash-__c0,MO.g.P[0].items.length-__n0,MO.g.P[0].cmp===undefined]")==[18000,1,True],a.ev("[MO.g.P[0].cash-__c0,MO.g.P[0].items.length-__n0,MO.g.P[0].cmp]"))
e=[x[:200] for x in a.err if 'GL Driver' not in x and 'readback' not in x]; ok('沒有錯誤',not e,e[:3]); print(sum(R),'/',len(R)); a.close()
im=[Image.open(f'/tmp/s_sh{i}.png').convert('RGB').resize((356,732)) for i in range(1,6)]; o=Image.new('RGB',(356*5,732))
for i,m in enumerate(im): o.paste(m,(356*i,0))
o.save('/tmp/s_sh.jpg',quality=85)
