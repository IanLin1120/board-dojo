"""大富翁：真人操作（選點數、儀表板、買地、升級、道具屋、用道具、選目標），一直點第一個選項玩一陣子"""
import sys; from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.nxSec='0'")
a.ev("MO.sp=()=>.25;MO.mount((()=>{const g=MOD.make({map:'jp',sz:'s',lap:3},[0,1,2,3].map(Cast.at),Math.random);g.o.dice=2;g.o.catch=true;g.o.lv=2;g.turn=0;g.P[0].items=['builder','rob','block'];return g})())"); a.wait(4500)
shots=set(); n=0
for i in range(220):
    a.wait(350)
    k=a.ev("""(()=>{const s=sheets[sheets.length-1];if(s&&s!==MO.me&&s.body){const b=s.body.querySelector('[data-c]:not([data-c=no]),[data-b]:not([disabled]):not([data-b="-1"]),[data-t]:not([data-t="-1"]),[data-f],[data-sw]');const t=s.body.closest('.sheet')?.querySelector('.shT,h2,header')?.textContent||'';if(b){b.click();return 'sheet:'+t.slice(0,12)}s.close();return 'close'}if(MO.rq&&MO.rq.st==='idle'&&!MO.rq.busy){if(MO.rq.p.items.length&&Math.random()<.3){document.querySelector('[data-it="0"]').click();return 'item'}const b=document.querySelector('[data-aim="8"]');b&&b.click();document.querySelector('[data-m=roll]').click();return 'aim'}if(MO.rq&&MO.rq.st==='gauge'){document.querySelector('[data-m=roll]').click();return 'stop'}return MO.g.over?'over':''})()""")
    if k and k.startswith('sheet') and k not in shots and len(shots)<6: shots.add(k); a.shot(f'mh_{len(shots)}'); print(k)
    if k=='over': break
print(a.ev("[MO.g.P.map(p=>[p.cash,p.laps,p.items]),MO.g.log.filter(x=>x.i===0).slice(-12).map(x=>x.t)]"))
print('錯誤',[e for e in a.err if 'GL Driver' not in e][:6]); a.close()
