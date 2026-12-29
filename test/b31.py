"""環遊地王：開局、代打跑完幾回合不出錯，截圖看 3D"""
import sys; from h import App
F=[]
def ok(n,c,x=''): print(('✓ ' if c else '✗ ')+n,'' if c else x); c or F.append(n)
W,H=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (412,892)
a=App(W,H,scale=1)
a.ev("IDB.del('kv','mo:save');S.moSp='fast';S.voice=false;S.nxSec='0'")
a.ev("MO.start({map:'tw',sz:'m',lap:2,dice:2,np:4,lv:3,catch:1})"); a.wait(4000)
ok('場景建好',a.ev("!!(MO.Z&&MO.Z.D.length===4&&MO.Z.tiles.length===36)"),a.err[-3:])
a.shot(f'mo_start_{W}')
a.wait(1500); a.ev("document.querySelector('[data-aim=\"7\"]')&&document.querySelector('[data-aim=\"7\"]').click()"); a.wait(300); a.shot(f'mo_aim_{W}')
a.ev("MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}"); 
# 讓所有地都變成有主人、各種等級，看建築
for i in range(40):
    a.wait(1500)
    if a.ev("!!(MO.g&&MO.g.over)"): break
r=a.ev("[MO.g.P.map(p=>[p.cash,p.pos,p.laps,p.items.length,p.out]),MO.g.log.length,MO.g.T.filter(x=>x.own>=0).length]"); print(r)
ok('有人買地、會繼續玩',r[2]>0 and r[1]>10,r)
a.shot(f'mo_play_{W}')
E2=[e for e in a.err if 'GL Driver' not in e]; print('錯誤',E2[:6]); print('失敗',F); a.close(); sys.exit(bool(F or E2))
