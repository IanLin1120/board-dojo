"""每一種棋的題目在畫面上照正解下到底，要能判定答對；亂下要判定答錯。allpz.py [每種幾題] [遊戲,…]"""
import sys,random
from h import *
n=int(sys.argv[1]) if len(sys.argv)>1 else 6; GS=(sys.argv[2] if len(sys.argv)>2 else 'chess,xq,sg,ot,ck,dk,go,wz').split(','); a=App(356,732,scale=1); a.ev("S.sound=false;S.voice=false;0"); random.seed(11); bad=0
def wait():
    for _ in range(120):
        a.wait(100)
        if not a.ev("PZ.cur.busy"): return
for g in GS:
    ids=a.ev("g=>PZ.all(g).filter(p=>p.type!=='play'&&p.type!=='free').map(p=>[p.id,p.cat])",g); R={'ok':0,'x':0}; W=0
    for q in random.sample(ids,n):
        a.ev("([g,i])=>{S.game=g;PZ.open(PZ.all(g).find(p=>p.id===i));0}",[g,q[0]]); a.wait(120)
        for k in range(12):
            st=a.ev("[PZ.cur.st,PZ.cur.fail||0]")
            if st[0]!='play': break
            mv=a.ev("k=>{const p=PZ.cur.p,s=PZ.cur.s,L=Array.isArray(p.sol)?p.sol:String(p.sol).split(' ');const w=k?L[k*2]:(p.ok?p.ok[0]:L[0]);return w&&St.legal(s,w)?w:null}",k)
            if not mv: mv=a.ev("async()=>{const r=await analyze(PZ.cur.s,{self:true,ms:900,multi:1,eff:0});return r.list[0]&&r.list[0].mv}")
            if not mv: break
            a.ev("m=>{PZ.play(m);0}",mv); wait()
        f=a.ev("[PZ.cur.st,PZ.cur.fail||0,PZ.cur.msg&&PZ.cur.msg.t]"); good=f[0]=='done' and not f[1]
        R['ok' if good else 'x']+=1
        if not good: bad+=1; print('  ✗',g,q,k,f)
    print(g,R,flush=True)
print('問題',bad,[e[:200] for e in a.err if 'GL Driver' not in e][:4]); a.close()
