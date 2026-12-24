"""平衡：每位角色、每台座駕平均拿到多少資產（4 人平均應該是 .25）。bal25.py 局數 圈數 own|pub|mix 地圖 種子檔尾碼"""
import sys, json, collections, math
from h import App
from sim import JS
n,lap,mode=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; maps=(sys.argv[4] if len(sys.argv)>4 else 'tw,jp,eu,us,af,cn').split(','); tag=sys.argv[5] if len(sys.argv)>5 else mode
JS=JS.replace("g.o.dice=2;g.o.catch=true;","g.o.dice=2;g.o.catch=true;g.P.forEach(p=>{const w=MOD.VOWN[p.id],N=MOD.VPUB,f=cfg.mode;p.veh=f==='own'?w:f==='pub'?N[Math.random()*N.length|0]:f==='none'?'zz':Math.random()<.5?w:N[Math.random()*N.length|0]});")
JS=JS.replace("g.P.forEach(p=>ST.wr[p.id]","g.P.forEach(p=>{(ST.rw=ST.rw||[]).push([p.id,p.veh,p.out?0:Math.max(0,MOD.worth(g,p))/tot,W[0]===p?1:0])}); g.P.forEach(p=>ST.wr[p.id]")
a=App(412,892,scale=1); r=a.ev(JS,dict(n=n,lap=lap,np=4,maps=maps,lv=2,ids=[],mode=mode)); print('異常',r['bad'],[e for e in a.err if 'GL Driver' not in e][:2]); a.close()
json.dump(r['ST']['rw'],open(f'/tmp/bal_{tag}.json','w'))
