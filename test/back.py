"""翻盤率：半場、最後一圈開始時的名次 → 結算名次；天罰、祝福次數。back.py 局數 圈數 [人數] [地圖]"""
import sys,re,collections; from h import App; from sim import JS
JS=JS.replace("const ST={","const LG={},WX=[];const lg0=MO.log;MO.log=(i,t)=>{for(const k of ['天罰','天神祝福','天神出手','逆轉','躲過','小確幸','撿到','遙遙領先','最後衝刺'])if(String(t).includes(k))LG[k]=(LG[k]||0)+1;return lg0(i,t)};const ST={",1)
JS=JS.replace("lastTop=top; const W=","lastTop=top; WX[n]=WX[n]||[];WX[n][top]=g.P.map(q=>q.out?-1:Math.round(MOD.worth(g,q)));const W=",1)
JS=JS.replace("R.push({turns,","R.push({fin:g.P.map(q=>q.out?-1:Math.round(MOD.worth(g,q))),wx:WX[n]||[],pun:g.wrN||0,bl:g.P.map(q=>q.blN||0),turns,",1).replace("return {R,ST,bad:[...bad]}","MO.log=lg0;return {R,ST,LG,bad:[...bad]}",1)
def run(a,n,lap,np=4,maps='eu,tw,af,us',show=True):
    r=a.ev(JS,dict(n=n,lap=lap,np=np,maps=maps.split(','),lv=2,ids=[])); R=[x for x in r['R'] if x['why']=='跑完圈數']; m=len(R) or 1
    def st(k):
        w=l=n0=far=farw=0; ld=0
        for x in R:
            v=x['wx'][k] if k<len(x['wx']) else None
            if not v: continue
            n0+=1; o=sorted(range(np),key=lambda i:-v[i]); f=sorted(range(np),key=lambda i:-x['fin'][i]); w+=f[0]==o[-1]; ld+=f[0]==o[0]; l+=f.index(o[-1])
            if v[o[-1]]<.45*v[o[0]]: far+=1; farw+=f[0]==o[-1]
        return f"第一名守住 {ld/max(1,n0):.0%}・最後一名逆轉奪冠 {w/max(1,n0):.1%}・最後一名平均終點名次 {1+l/max(1,n0):.2f}・遙遙落後 {far} 局逆轉 {farw/max(1,far):.1%}"
    fr=sorted((min(x['fin'])/max(1,max(x['fin'])) for x in R)); print(f'== {lap} 圈 {m}/{n} 局跑完 異常',r['bad']); print(' 第3圈',st(3)); print(' 半場 ',st(lap//2)); print(' 剩一圈',st(lap-1)); print(' 結算時最後一名／第一名 中位',round(fr[len(fr)//2],2),'第一名資產中位',sorted(max(x['fin']) for x in R)[m//2],'破產局',sum(1 for x in R if x['busts'])); print(' 每局次數',{k:round(v/n,2) for k,v in r['LG'].items()},'天罰分布',sorted(collections.Counter(x['pun'] for x in R).items())); return r
if __name__=='__main__':
    a=App(412,892,scale=1)
    for lap in map(int,sys.argv[2].split(',')): run(a,int(sys.argv[1]),lap)
    print([e for e in a.err if 'GL Driver' not in e][:3]); a.close()
