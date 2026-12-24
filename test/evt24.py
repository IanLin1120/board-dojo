"""命運的節奏（v3.24）：跑很多局，檢查末日時機、好壞交錯、間隔、傷害一次比一次大、對窮人友善。evt24.py 局數 圈數 人數"""
import sys, statistics as st, collections
from h import App; from sim import JS
n,lap,np=[int(x) for x in (sys.argv[1:4] or [40,20,4])]
# 記下每一次末日每個人掉了多少
J=JS.replace("MO.descend=async","const dmx=[]; const dm0=MO.doom; MO.doom=async(...a)=>{const g=MO.g,W=g.P.map(q=>q.out?0:Math.max(0,MOD.worth(g,q))),cv=MOD.curse(g).v,who=g.dm.who; await dm0(...a); const V=g.P.map(q=>q.out?0:Math.max(0,MOD.worth(g,q))); dmx.push([g.dm.n,W,V,cv,who])}; MO.descend=async",1).replace("H}); }","H,h:g.fo?g.fo.h||[]:[],np:g.P.length,dm:dmx.splice(0),c:g.dz.c||0,tn:g.fo?g.fo.tn:0}); }",1)
a=App(412,892,scale=1); r=a.ev(J,dict(n=n,lap=lap,np=np,maps='tw,jp,eu,us,af'.split(','),lv=2)); R=r['R']; bad=0
def ok(m,c,x=''):
    global bad; print(('✅ ' if c else '❌ ')+m,x if x!='' else ''); bad+=not c
ok('沒有算錯',not r['bad'],r['bad'])
D=[[h for h in x['h'] if h[0]=='doom'] for x in R]; first=[d[0][2] for d in D if d]; gap=[b[2]-c[2] for d in D for c,b in zip(d,d[1:])]
ok('第一次末日在第 4～5 圈（最晚順延到 6）',all(4<=f<=6 for f in first) and sum(f<=5 for f in first)>=.93*len(first),collections.Counter(first)); ok('之後每隔 3～5 圈',all(3<=g<=6 for g in gap) and sum(g<=5 for g in gap)>=.9*len(gap),collections.Counter(gap)); print('   每局末日次數',collections.Counter(len(d) for d in D),'倒數',lap)
seq=[[h[0] for h in x['h']] for x in R]; ok('沒有連續兩次壞事',all(not(p!='good' and q!='good') for s in seq for p,q in zip(s,s[1:]))); ok('末日之後第一件大事一定是天神',all(q=='good' for s in seq for p,q in zip(s,s[1:]) if p=='doom'))
dt=[(p[0],q[0],(q[1]-p[1])) for x in R for p,q in zip(x['h'],x['h'][1:])]; b2=[t for p,q,t in dt if {p,q}=={'good','bad'}]; ok('天神和惡魔至少隔三輪（每輪每人走一次）',all(t>=2*3 for t in b2),f'最短 {min(b2 or [0])} 次、中位 {st.median(b2 or [0])} 次'); print('   末日 → 天神 隔幾次',sorted(t for p,q,t in dt if p=='doom')[:6],'中位',st.median([t for p,q,t in dt if p=='doom'] or [0]))
C=collections.Counter(z for s in seq for z in s); print('   每局：',{k:round(v/n,1) for k,v in C.items()},'個人天災',round(sum(x['c'] for x in R)/n,1))
S=collections.defaultdict(lambda:[[],[],[]]); cur=0; tot=0
for x in R:
    for k,W,V,cv,who in x['dm']:
        A=sorted([(w,v) for w,v in zip(W,V) if w>0],reverse=True); 
        if len(A)<2: continue
        k=min(k,4); S[k][0].append(1-A[0][1]/A[0][0]); S[k][1].append(1-A[-1][1]/A[-1][0]); S[k][2].append(1-sum(v for _,v in A)/sum(w for w,_ in A)); tot+=1; cur+=who>=0
L=[(k,st.mean(S[k][0]),st.mean(S[k][1]),st.mean(S[k][2]),len(S[k][0])) for k in sorted(S)]
for k,t,p,m,c in L: print(f'   第 {k}{"＋" if k==4 else ""} 次末日（{c}）：第一名少 {t:.0%}、最後一名少 {p:.0%}、全部少 {m:.0%}')
ok('一次比一次嚴重',all(b[3]>a_[3] for a_,b in zip(L,L[1:]))); ok('第一次不會太慘（第一名少不到四成）',L[0][1]<.4); ok('有錢人每次都比窮人慘',all(t>p+.08 for _,t,p,_,_ in L)); print('   由怨氣引來的末日',f'{cur/max(1,tot):.0%}')
print('問題',bad,[e[:200] for e in a.err if 'GL Driver' not in e][:3]); a.close()
