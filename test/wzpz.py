"""五子棋題目在畫面上實際下到底：正解、其他解、亂下。wzpz.py [題數]"""
import sys,random
from h import *
n=int(sys.argv[1]) if len(sys.argv)>1 else 24; a=App(356,732,scale=1); a.ev("S.sound=false;S.voice=false;0"); random.seed(3)
ids=a.ev("()=>PZ.all('wz').map(p=>[p.id,p.cat,p.mn,p.ok,p.sol])"); print(len(ids)); bad=0; T={}
def wait(): 
    for _ in range(60):
        a.wait(120)
        if not a.ev("PZ.cur.busy"): return
def play(i,first=None):
    a.ev("i=>{PZ.open(PZ.all('wz').find(p=>p.id===i));0}",i); a.wait(150)
    for k in range(14):
        st=a.ev("[PZ.cur.st,PZ.cur.msg&&PZ.cur.msg.t,PZ.cur.msg&&(PZ.cur.msg.d||'')]")
        if st[0]!='play': return st,k
        mv=first if first and k==0 else a.ev("()=>{const c=PZ.cur,p=c.p,G=St.pos(c.s),g=G.gm(),me=G.P.stm>0?1:2,E=GMX.make(g);let r=null;for(let n=1;n<=p.mn&&!r;n++){GMW.n=0;r=GMW.win(E,me,n,GMW.Q(p.cat))}return r?G.sq(r[0]):null}")
        if not mv: return ['無路',None,''],k
        a.ev("m=>{PZ.play(m);0}",mv); wait()
    return ['太長',None,''],k
for q in random.sample(ids,n):
    r,k=play(q[0]); T[q[1]]=T.get(q[1],0)+1
    if r[0]!='done' or not a.ev("!PZ.cur.fail"): bad+=1; print('✗',q[:4],r,k)
    for o in q[3]:
        r,k=play(q[0],o)
        if r[0]!='done' or not a.ev("!PZ.cur.fail"): bad+=1; print('✗ 列出的解',q[:4],o,r,k)
print(T); w={}
for q in random.sample(ids,10):
    mv=a.ev("i=>{const p=PZ.all('wz').find(x=>x.id===i),G=St.pos(St.make('wz',p.init)),E=GMX.make(G.gm()),L=[];for(let j=0;j<225;j++)if(!E.b[j]&&E.near[j]&&!p.ok.includes(G.sq(j)))L.push([E.pow(j,G.P.stm>0?1:2),G.sq(j)]);L.sort((x,y)=>y[0]-x[0]);return L[0][1]}",q[0])
    a.ev("i=>{PZ.open(PZ.all('wz').find(p=>p.id===i));0}",q[0]); a.wait(100); a.ev("m=>{PZ.play(m);0}",mv); wait(); print('  錯手',q[1],q[2],mv,a.ev("()=>{const m=PZ.cur.msg||{};return [PZ.cur.st,m.t,String(m.d||'').replace(/<[^>]+>/g,'').slice(0,60)]}"))
print('問題',bad,[e[:200] for e in a.err if 'GL Driver' not in e][:4]); a.close()
