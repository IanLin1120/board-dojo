"""環遊地王：各地區建築一到五級，看整張地圖；輪到你時的操作列"""
import sys; from h import App
W,H=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (412,892)
a=App(W,H,scale=1); a.ev("IDB.del('kv','mo:save');S.moSp='fast';S.voice=false")
for mp in sys.argv[3:] if len(sys.argv)>3 else ['tw','jp','eu']:
    a.ev(f"MO.close&&MO.el&&MO.close();MO.mount((()=>{{const g=MOD.make({{map:'{mp}',sz:'m',lap:20}},[0,1,2,3].map(Cast.at),Math.random);g.o.dice=2;g.o.catch=true;g.o.lv=2;g.turn=0;g.started=1;g.first=0;let k=0;g.T.forEach(x=>{{if(x.t==='prop'){{x.own=k%4;x.lv=(k%6);k++;}}}});return g}})())"); a.wait(5000)
    a.ev("MO.view='a'"); a.wait(1500); a.shot(f'mo_all_{mp}_{W}')
    a.ev("MO.view='f'"); a.wait(1200); a.ev("document.querySelector('[data-aim=\"6\"]')&&document.querySelector('[data-aim=\"6\"]').click()"); a.wait(400); a.ev("document.querySelector('[data-m=roll]')&&document.querySelector('[data-m=roll]').click()"); a.wait(700); a.shot(f'mo_me_{mp}_{W}')
print('錯誤',[e for e in a.err if 'GL Driver' not in e][:5]); a.close()
