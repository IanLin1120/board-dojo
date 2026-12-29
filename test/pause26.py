"""環遊地王暫停：按鈕、選時間、停住、回來、補償（單機）"""
import sys; from h import App
Z=eval(sys.argv[1]) if len(sys.argv)>1 else [(356,732),(732,356)]
for w,h in Z:
    a=App(w,h,scale=2)
    a.ev("(()=>{S.voice=false;S.nxSec='0';IDB.del('kv','mo:save');const g=MOD.make({map:'tw',lap:20,np:4,veh:'car',dice:2},MO.ids(),Math.random);g.o.dice=2;MO.mount(g)})()")
    for _ in range(90):
        a.wait(1000)
        if a.ev("!!(MO.rq&&document.querySelector('.moPa')&&!document.querySelector('.imm'))"): break
    a.wait(1200); a.shot(f'pz_btn_{w}')
    r=a.ev("(()=>{const R=s=>{const r=document.querySelector(s).getBoundingClientRect();return[r.left,r.top,r.right,r.bottom].map(x=>+x.toFixed(1))};const b=document.querySelector('.moPa');return{ms:R('.moMs'),pa:R('.moPa'),over:[b.scrollWidth-b.clientWidth]}})()"); print(w,h,r)
    m,p=r['ms'],r['pa']; assert (w>h and p[1]>m[3] and abs(p[0]-m[0])<1.5) or p[0]>m[2] and abs(p[1]-m[1])<1.5 and abs(p[3]-m[3])<1.5, '沒有排在任務右邊'
    c=a.ev("MO.g.P.map(p=>p.cash)"); a.ev("document.querySelector('.moPa').click()"); a.wait(600); a.shot(f'pz_ask_{w}')
    a.ev("document.querySelector('.hldGo').click()"); a.wait(900); a.shot(f'pz_on_{w}')
    L=a.ev("MO.cdS.left"); a.wait(2500); assert abs(a.ev("MO.cdS.left")-L)<.3,'倒數沒有停住'; assert a.ev("(MO.roll(),!!MO.rq)"),'暫停中還能擲骰'
    a.ev("document.querySelector('[data-pz=back]').click()"); a.wait(700); a.shot(f'pz_back_{w}'); d=a.ev("MO.g.P.map(p=>p.cash)"); print('  補償',[y-x for x,y in zip(c,d)]); assert [y-x for x,y in zip(c,d)]==[0,15000,15000,15000]
    a.wait(3500); print('  輪到我',a.ev("!!MO.rq"),'倒數',a.ev("MO.cdS&&Math.ceil(MO.cdS.left)"),'按鈕',a.ev("document.querySelector('.moPa').textContent"),'決定',a.ev("JSON.stringify(MO.g.dec)")); assert a.ev("MPZ.why()!==''")
    # 別人的回合暫停：約在下一回合開始時發
    a.ev("(()=>{const g=MO.g;g.P[0].pzU=g.P[0].pzT=0;g.P.forEach(p=>p.laps=3);MO.sp=()=>.5;const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})})()")
    for _ in range(80):
        a.wait(400); a.ev("sheets.filter(s=>s!==MO.me&&!s.closed).forEach(s=>s.close())")
        if a.ev("MO.g.turn!==0&&!MO.g.over&&!sheets.filter(s=>s!==MO.me&&!s.closed).length"): break
    c=a.ev("[MO.g.tk,...MO.g.P.map(p=>p.cash)]"); a.ev("MPZ.go(30)"); a.wait(600); t=a.ev("MO.g.tk"); a.wait(3000); assert t==a.ev("MO.g.tk"),'沒停住'; a.ev("MPZ.back(0)"); print('  約定',a.ev("JSON.stringify(MO.g.pzL)"),'現在',t)
    for _ in range(80):
        a.wait(300); a.ev("sheets.filter(s=>s!==MO.me&&!s.closed).forEach(s=>s.close())")
        if a.ev("!!MO.g.P[0].pzU"): break
    print('  發了',a.ev("MO.g.P[0].pzU"),'第',a.ev("MO.g.tk"),'回合前'); print([e for e in a.err if 'GL Driver' not in e][:3]); a.close()
