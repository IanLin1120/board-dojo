"""跑一段環遊地王，記錄每個人說了什麼：多久說一句、同一個人多久會重複同一句、對話有沒有接起來；再檢查輪到我的提醒。chatter.py [虛擬分鐘]"""
from vt import *; import sys,time,collections
mins=float(sys.argv[1]) if len(sys.argv)>1 else 8
a=VA(scale=.3); a.ev("IDB.del('kv','mo:save');localStorage.removeItem('mtBag');S.voice=false;S.sound=false;S.nxSec='0';S.moSp='mid';0"); a.ev("MO.start({map:'jp',lap:20,dice:2,np:4,lv:3,catch:1,bz:28});0"); a.wait(5000); a.on(); a.ev("{const b=Date.now()-__T.t;Date.now=()=>Math.round(b+__T.t)};0")
a.ev("""()=>{window.__B=[];const b=MO.bubble;MO.bubble=function(i,s){__B.push([Math.round(__T.t/1000),i,String(s)]);return b.apply(this,arguments)};window.__G=[];const g=MT.god;MT.god=(id,m)=>{__G.push([Math.round(__T.t/1000),id]);return g(id,m)};window.__M=[];const m=MT.mine;MT.mine=()=>{const n=thudN;m();setTimeout(()=>__M.push([Math.round(__T.t/1000),thudN-n]),900)};MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}}""")
for s in range(int(mins*60/2)):
    a.step(2000,50); a.ev("()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}}")
    if a.ev("!MO.g||!!MO.g.over"): break
B=a.ev("__B"); print('句數',len(B),'平均幾秒一句',round(s*2/max(1,len(B)),1),'天神惡魔',a.ev("__G"))
for i in range(4):
    L=[x[2] for x in B if x[1]==i]; gap=[]; last={}
    for k,x in enumerate(L):
        if x in last: gap.append(k-last[x])
        last[x]=k
    print(i,a.ev("i=>MO.g.P[i].id",i),'說了',len(L),'句，不同的',len(set(L)),'重複間隔最短',min(gap) if gap else '沒有重複', [x for x,c in collections.Counter(L).most_common(3) if c>2])
print(a.ev("([...B])=>B",[[f'{t}s P{i}：{x}' for t,i,x in B[:24]]]) if 0 else '\n'.join(f'{t}s P{i}：{x}' for t,i,x in B[:26]))
a.ev("MO.afk=0"); 
for s in range(120):
    a.step(1000,50)
    if a.ev("__M.length"): break
print('輪到我提醒',a.ev("__M"),'（第二個數字＝震動次數）'); print([e[:260] for e in a.err if 'GL Driver' not in e][:5]); a.close()
