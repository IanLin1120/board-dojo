"""玩家檔案、大廳、加入房間：對方離線、沒填、舊版、只給好友看、完全沒回應，都不會一直轉圈。wait28.py"""
import sys,time
from net import *
bad=0
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,'' if c else str(x)[:300],flush=True); bad+=not c
a=mk(w=356,h=732,scale=2); b=mk(a.p)
def until(x,js,ms=12000):
    t=time.time()
    while time.time()-t<ms/1000:
        if x.ev(js): return True
        x.wait(100)
    return False
for x,n in ((a,'小明'),(b,'阿華')): x.ev("n=>{S.nick=n;S.lbOk=3;S.sound=false;S.voice=false;S.t3d=false;S.ntf={ask:1};saveS();LB.open2('fr')}",n); until(x,"()=>LB.sv>0")
ua,ub=a.ev("LB.me"),b.ev("LB.me"); until(a,"()=>Object.keys(LB.P).length===1")
sp="()=>[!!document.querySelector('.pfS .spin'),(document.querySelector('.soW')||{}).innerText||'',document.querySelectorAll('.soG button').length]"
def view(nm,want,t,shot=0):
    a.ev("()=>{sheets.filter(s=>s!==LB.sh).forEach(s=>s.close());PF.V={}}"); a.wait(400); a.ev("u=>PF.view(u)",ub); t0=time.time(); r=None
    while time.time()-t0<t+1.5:
        a.wait(200); r=a.ev(sp)
        if want in r[1] or want=='連結' and r[2]: break
    ok(f'{nm}（{time.time()-t0:.1f} 秒）',(want in r[1] or want=='連結' and r[2]>0) and not r[0],r)
    if shot: a.shot(f'wt{shot}')
view('陌生人、沒放連結','沒有放社群連結',1)
b.ev("()=>{S.pf={bio:'嗨',ln:[{k:'ig',v:'abc'}],vis:'all'};saveS();LB.pres()}"); until(a,"()=>Object.values(LB.P)[0].ln"); view('陌生人、公開連結','連結',5.5)
b.ev("()=>{S.pf.vis='fr';saveS();LB.pres()}"); a.wait(4200); a.ev("()=>{Object.values(LB.P)[0].ln=1}"); view('只給好友看、我不是好友','只開放給他的好友',6,1)
b.ev("()=>{PF.give=async()=>{}}"); a.ev("()=>{Object.values(LB.P)[0].ln=1}"); view('有連結但他的 App 完全沒回應','沒有回應',9,2)
a.ev("u=>LB.add(u)",ub); until(b,f"()=>LB.D.F['{ua}']"); b.ev("()=>document.querySelector('[data-ok]')&&document.querySelector('[data-ok]').click()"); until(a,f"()=>(LB.D.F['{ub}']||{{}}).st==='ok'"); b.ev("()=>LB.down()"); until(a,"u=>0||!Object.keys(LB.P).length",4000); a.wait(500); a.ev("()=>{LB.P={};LB.FP={}}"); view('好友離線','不在線上',2,3)
# 大廳連不上
a.ev("()=>{sheets.slice().forEach(s=>s.close());LB.live=()=>false;LB.w0=0;LB.open2('room')}"); a.wait(600); ok('剛開始還在轉',a.ev("!!document.querySelector('.lbSv .spin')")); a.wait(12600); ok('大廳 12 秒連不上就說連不上',a.ev("(document.querySelector('.lbSv')||{}).innerText").startswith('連不上'),a.ev("(document.querySelector('.lbSv')||{}).innerText")); a.shot('wt4')
print([e[:200] for x in (a,b) for e in x.err if 'GL' not in e][:4]); print('問題',bad); b.close(); a.close()
