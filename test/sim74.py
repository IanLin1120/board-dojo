"""環遊地王 v3.29 平衡：圈數差距、末日前後的資產差距、決勝圈破產。sim74.py 局數 圈數 人數 [地圖]；OV=覆蓋的 JS（例如關掉新規則來比較），NM=名稱"""
import sys, os, time, statistics as st, collections
from h import App
import sim62
JS=sim62.JS
JS=JS.replace("const dl=[]; let dn=0;","const dl=[]; let dn=0; const LGS=[],DG=[],BR=[]; let wA=null; const _dm=MO.doom; MO.doom=async(...z)=>{const L=()=>g.P.filter(q=>!q.out).map(q=>MOD.worth(g,q)),a=L(); const r=await _dm(...z); const b=L(); if(b.length>1)DG.push([Math.max(...a)-Math.min(...a),Math.max(...b)-Math.min(...b)]); return r};",1)
JS=JS.replace("MO.after(p);} }catch(e)","{const A=g.P.filter(q=>!q.out).map(q=>q.laps);LGS.push(Math.max(...A)-Math.min(...A))} MO.after(p);} }catch(e)",1)
JS=JS.replace("H,HP,end:","LGS,DG,lg:g.lgC||0,sp:g.spN||0,eq:g.eqH||[],H,HP,end:",1)
JS=JS.replace("  {const W=g.P.slice()","  MO.doom=_dm; {const W=g.P.slice()",1)
def run(n,lap,np,maps,ov=''):
    a=App(412,892,scale=1)
    if ov: a.ev('()=>{'+ov+'}')
    R=[]; bad=set(); t=time.time()
    while len(R)<n: r=a.ev(JS,dict(n=min(20,n-len(R)),lap=lap,np=np,maps=maps,lv=2)); R+=r['R']; bad|=set(r['bad'])
    a.close(); return R,bad,time.time()-t
def show(nm,R,bad,sec,lap):
    n=len(R); L=[v for x in R for v in x['LGS']]; D=[d for x in R for d in x['DG']]; q=lambda f:sum(map(f,R))/n; w=lambda v:f'{v/1e4:.1f}'
    print(f"【{nm}】{n} 局 {sec:.0f} 秒 異常 {sorted(bad)[:4]}")
    print(f"  圈數差：平均 {st.mean(L):.2f}，差兩圈以上的時間 {sum(v>=2 for v in L)/len(L):.1%}，三圈以上 {sum(v>=3 for v in L)/len(L):.1%}；送回起點每局 {q(lambda x:x['lg']):.2f} 次，超前被攔每局 {q(lambda x:x['sp']):.2f} 次")
    if D: print(f"  末日前後最多和最少的差（萬）：前 平均 {w(st.mean(a for a,b in D))} 最大 {w(max(a for a,b in D))}；後 平均 {w(st.mean(b for a,b in D))} 最大 {w(max(b for a,b in D))}；末日後超過 15 萬的 {sum(b>150000 for a,b in D)/len(D):.1%}；要重新分配的末日 {q(lambda x:len(x['eq'])):.2f}/{q(lambda x:len(x['DG'])):.2f} 次")
    f5=lap-5; b=[v for x in R for v in x['busts']]; print(f"  有人破產的局 {q(lambda x:bool(x['busts'])):.0%}；最後 5 圈有人破產的局 {q(lambda x:any(v>f5 for v in x['busts'])):.0%}；每局破產 {len(b)/n:.2f} 次（最後 5 圈 {sum(v>f5 for v in b)/n:.2f}）；只剩一人提早結束 {q(lambda x:x['why']!='跑完圈數'):.0%}；破產在第幾圈 {dict(sorted(collections.Counter(b).items()))}")
    E=[sorted(x['end'],reverse=True) for x in R]; H=[(x['HP'][len(x['HP'])//2-1],x['end']) for x in R if len(x['HP'])>3]; rk=lambda W,i:sorted(range(len(W)),key=lambda j:-W[j]).index(i)
    print(f"  結算：第一名 {w(st.mean(e[0] for e in E))} 萬，最後（沒破產）{w(st.mean(min(v for v in e if v>0) for e in E))} 萬；半場第一名最後贏 {sum(rk(e,W.index(max(W)))==0 for W,e in H)/len(H):.0%}，半場最後一名最後贏 {sum(rk(e,W.index(min(W)))==0 for W,e in H)/len(H):.0%}；平均 {q(lambda x:x['turns']):.0f} 回合",flush=True)
if __name__=='__main__':
    n,lap,np=map(int,sys.argv[1:4]); maps=(sys.argv[4] if len(sys.argv)>4 else 'tw,jp,eu,us,af,cn').split(','); show(os.environ.get('NM','目前'),*run(n,lap,np,maps,os.environ.get('OV','')),lap)
