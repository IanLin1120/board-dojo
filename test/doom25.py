"""真的從規則觸發三種新末日：街景演完回到地圖，房子和現金照規則扣"""
from vt import VA; from hud import MK
a=VA(356,640,scale=1); a.ev("S.voice=false;S.sound=true;0"); a.ev(MK,['kr',.2,'']); a.wait(4000); a.on(); a.step(400)
for k in ['cold','alien','war','lava']:
    a.ev("k=>{window.__d=0;MO.doomK=k;window.__c0=MO.g.P.map(p=>p.cash);window.__sc=MO.g.sc?MO.g.sc.length:0;MO.doom().then(()=>window.__d=1).catch(e=>window.__d='x '+(e.stack||e));0}",k); t=0; g=0
    while a.ev("window.__d===0") and t<70000: a.step(400,66); t+=400; g=max(g,a.ev("GND.X&&GND.X.v?GND.X.t:0"))
    print(k,t/1000,'秒 街景演到',round(g,1),a.ev("[window.__d,GND.on,IM.on,document.querySelectorAll('.gnIce,.gnTm,.gnCv').length,MO.g.sc.map(e=>e.k).join(),MO.g.P.map((p,i)=>p.cash-__c0[i])]"))
print([x[:200] for x in a.err if 'GL Driver' not in x and 'willRead' not in x and 'KHR' not in x][:4]); a.close()
