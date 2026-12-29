"""環遊地王平衡模擬（有錢人和窮人的差距、有沒有機會翻身）。sim62.py 局數 圈數 人數 [地圖] ；OV=覆蓋用的 JS（放舊規則來比較）"""
import sys, os, json, time, statistics as st
from h import App
from sim import JS
JS=JS.replace("H.push([top+1,","HP.push(g.P.map(q=>q.out?0:Math.max(0,MOD.worth(g,q)))); H.push([top+1,",1).replace("const H=[];","const H=[],HP=[]; ST.bal=ST.bal||{};",1).replace("H}); }","H,HP,end:g.P.map(q=>q.out?0:Math.max(0,MOD.worth(g,q))),bn:g.bal?[g.bal.a||0,g.bal.b||0,g.bal.d||0]:[0,0,0]}); }",1)
def run(n,lap,np,maps,ov=''):
    a=App(412,892,scale=1)
    if ov: a.ev('()=>{'+ov+'}')
    R=[]; bad=set(); t=time.time()
    while len(R)<n: r=a.ev(JS,dict(n=min(20,n-len(R)),lap=lap,np=np,maps=maps,lv=2)); R+=r['R']; bad|=set(r['bad'])
    a.close(); return R,bad,time.time()-t
def show(nm,R,bad,sec):
    n=len(R); q=lambda f:sum(map(f,R))/n; E=[sorted(x['end'],reverse=True) for x in R]; pc=lambda v:f'{v:.0%}'
    mid=[x for x in R if len(x['HP'])>3]; H=[(x['HP'][len(x['HP'])//2-1],x['end']) for x in mid]; rk=lambda W,i:sorted(range(len(W)),key=lambda j:-W[j]).index(i)
    last=[(W.index(min(W)),e) for W,e in H]; top=[(W.index(max(W)),e) for W,e in H]; gm=[]
    for x in R:
        g=[min([v for v in W if v>0] or [0])/max(1,max(W)) for W in x['HP'][2:]]; gm+=g
    sw=[sum(1 for a,b in zip(x['HP'][2:],x['HP'][3:]) if a.index(max(a))!=b.index(max(b))) for x in R]
    print(f"\n【{nm}】{n} 局，{sec:.0f} 秒，異常 {sorted(bad)[:4]}")
    print(f"  平時最後一名的資產是第一名的 {pc(st.mean(gm))}（中位 {pc(st.median(gm))}）　結算時 {pc(st.mean(e[-1]/max(1,e[0]) for e in E))}　第二名是第一名的 {pc(st.mean(e[1]/max(1,e[0]) for e in E))}")
    print(f"  換第一名的次數 每局 {st.mean(sw):.1f}　半場第一名最後贏 {pc(sum(rk(e,i)==0 for i,e in top)/len(top))}　半場最後一名：最後贏 {pc(sum(rk(e,i)==0 for i,e in last)/len(last))}、前兩名 {pc(sum(rk(e,i)<2 for i,e in last)/len(last))}")
    print(f"  有人破產的局 {pc(q(lambda x:bool(x['busts'])))}　每局破產 {q(lambda x:len(x['busts'])):.2f} 次（前 5 圈 {q(lambda x:sum(b<=5 for b in x['busts'])):.2f}）　跑完圈數 {pc(q(lambda x:x['why']=='跑完圈數'))}　平均 {q(lambda x:x['turns']):.0f} 回合")
    print(f"  世界末日 每局 {q(lambda x:len(x['dl'])):.1f} 次，第一次平均第 {st.mean([x['dl'][0] for x in R if x['dl']] or [0]):.1f} 圈，完全沒有 {pc(q(lambda x:not x['dl']))}　救濟金 {q(lambda x:x['bn'][0]):.1f} 次、讓地 {q(lambda x:x['bn'][1]):.1f} 次、末日前送房 {q(lambda x:x['bn'][2]):.1f} 次")
    # 同一個人連續幾圈都不到第一名的一半（有錢人和窮人固定下來的感覺）
    LS=[]; S5=0; deep=0; tot=0
    for x in R:
        best=0
        for i in range(len(x['end'])):
            c=0
            for W in x['HP'][2:]:
                if W[i]<=0: c=0; continue
                tot+=1; deep+=W[i]<max(W)*.25; c=c+1 if W[i]<max(W)*.5 else 0; best=max(best,c)
        LS.append(best); S5+=best>=5
    print(f"  最慘的人連續落後（不到第一名一半）平均 {st.mean(LS):.1f} 圈　有人連續 5 圈以上的局 {pc(S5/n)}　資產不到第一名四分之一的時間 {pc(deep/max(1,tot))}　半場時最後一名和第一名差 {st.mean(max(W)-min([v for v in W if v>0] or [0]) for W,_ in H)/1e4:.0f} 萬")
    json.dump([[x['HP'],x['end']] for x in R],open('/tmp/sim_'+nm+'.json','w'))
    import collections; bc=collections.Counter(b for x in R for b in x['busts']); print('  破產在第幾圈', dict(sorted(bc.items())), '結算時沒破產的最後一名／第一名', pc(st.mean(min(v for v in e if v>0)/max(1,e[0]) for e in E)))
    K=max(len(x['H']) for x in R); print('  圈：平均資產／第一名／最後一名（萬）', ' '.join(f"{k+2}:{st.mean(v[3] for v in V)/1e4:.0f}/{st.mean(v[1] for v in V)/1e4:.0f}/{st.mean(v[2] for v in V)/1e4:.0f}" for k in range(0,K,3) for V in [[x['H'][k] for x in R if len(x['H'])>k]]))
if __name__=='__main__':
    n,lap,np=map(int,sys.argv[1:4]); maps=(sys.argv[4] if len(sys.argv)>4 else 'tw,jp,eu,us,af').split(','); show(os.environ.get('NM','目前'),*run(n,lap,np,maps,os.environ.get('OV','')))
