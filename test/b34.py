"""大富翁：全部交給 AI，跑完一整局（小地圖 3 圈），途中各種事件都不能出錯，最後有結算"""
import sys; from h import App
F=[]
def ok(n,c,x=''): print(('✓ ' if c else '✗ ')+n,'' if c else x); c or F.append(n)
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.nxSec='0'")
a.ev("MO.sp=()=>.12;MO.start({map:'"+(sys.argv[1] if len(sys.argv)>1 else 'world')+"',sz:'s',lap:3,dice:2,np:4,lv:3,catch:1});setTimeout(()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}},3000)")
seen=set()
for i in range(150):
    a.wait(2000)
    try: r=a.ev("[!!MO.g.over,MO.g.log.slice(-40).map(x=>x.t)]")
    except Exception as e: print('ev',e); break
    for t in r[1]:
        for k in ['買下','升到','過路費','機會','命運','道具','使用','監獄','醫院','彩池','收購','貸款','賣掉','破產','起點','飛','地標','路障','地雷','失敗']:
            if k in t: seen.add(k)
    if r[0]: break
ok('一局玩得完',a.ev("!!MO.g.over"),a.ev("[MO.g.P.map(p=>[p.laps,p.tn,p.out]),MO.g.turn]"))
ok('有結算畫面',a.ev("!!document.querySelector('.moEnd')"))
print('出現過的事件',sorted(seen)); a.shot('mo_end')
E2=[e for e in a.err if 'GL Driver' not in e]; print('錯誤',E2[:6]); print('失敗',F); a.close(); sys.exit(bool(F or E2))
