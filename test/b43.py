"""環遊地王回放（長局）：6 圈、含世界末日與第 3 圈特賣，回放要一模一樣；中途存檔再接續也能玩完。用法 b43.py [map] [np] [lap]"""
import sys, os; os.environ['NODRAW']='1'; from h import App
mp=sys.argv[1] if len(sys.argv)>1 else 'tw'; np=int(sys.argv[2]) if len(sys.argv)>2 else 5; lap=int(sys.argv[3]) if len(sys.argv)>3 else 6
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');IDB.del('kv','mo:recs');S.voice=false;S.nxSec='0'")
a.ev("([m,n,l])=>{MO.sp=()=>.03;MO.start({map:m,lap:l,dice:2,np:n,lv:3,catch:1});setTimeout(()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}},1500)}",[mp,np,lap])
def run():
    for i in range(220):
        a.wait(1500)
        if a.ev("!!(MO.g&&MO.g.over)"): return True
    return False
st="JSON.stringify([MO.g.P.map(p=>[p.cash,p.pos,p.out,p.laps,p.items]),MO.g.T.map(x=>[x.own,x.lv])])"; lg="MO.g.log.map(x=>x.t)"
print('局結束', run()); A=a.ev(st); LA=a.ev(lg); print('選擇', a.ev("MO.g.dec.length"), '末日', sum('世界末日' in x for x in LA), '特賣', sum('全員特賣' in x for x in LA), a.ev("MO.g.over.why"))
a.wait(1500); a.ev("MO.replay(MO.lastRec)"); a.wait(1500)
print('回放結束', run()); B=a.ev(st); LB=a.ev(lg); print('一致', A==B)
if A!=B:
    for i,(x,y) in enumerate(zip(LA[::-1],LB[::-1])):
        if x!=y: print(i,'\n原',LA[::-1][max(0,i-3):i+3],'\n播',LB[::-1][max(0,i-3):i+3]); break
print('錯誤',[e for e in a.err if 'GL Driver' not in e][:4]); a.close()
