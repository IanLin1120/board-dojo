"""直式／橫式：每個遊戲進入對局後的按鈕排版檢查＋截圖"""
import sys
from h import App
from audit import JS
SZ=eval(sys.argv[1]) if len(sys.argv)>1 else ((360,780),(412,892),(780,360),(892,412))
ONLY=sys.argv[2].split(',') if len(sys.argv)>2 else None
BG={'go':'Q16','xq':'h2e2','chess':'e2e4','sg':'c3c4','ot':'d3','ck':'c3d4','wz':'H8','dk':'xb3'}
PTK=['dk','te','gm','mj','xm','b2','s7','bj','n9','ht','cc','om','lb']
ST=[]
for g,m in BG.items():
    ST.append(('棋 '+g,f"sheets.slice().forEach(x=>x.close());setGame('{g}');showTab('Play');PL.start(Object.assign(PL.fresh('{g}',{{init:'{g}'==='go'?{{n:19}}:{{}},me:2}}),{{rec:true}}));PL.user('{m}')",2500))
    ST.append(('分析 '+g,f"sheets.slice().forEach(x=>x.close());setGame('{g}');showTab('Ana');AN.demo&&AN.demo()",1500))
for k in PTK:
    ST.append(('派對 '+k,f"sheets.slice().forEach(x=>x.close());PT.el&&PT.close();S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));PT.open('{k}',{{lv:2}});setTimeout(()=>{{for(let i=0;i<3;i++){{const b=[...document.querySelectorAll('.sheet button')].find(x=>/^(開始|知道了)$/.test(x.textContent.trim()));b&&b.click()}}sheets.filter(x=>x!==PT.me).slice().forEach(x=>x.close())}},900)",4500))
ST.append(('派對選單 te',"PT.more&&PT.more()",500))
ST.append(('環遊地王',"PT.el&&PT.close();sheets.slice().forEach(x=>x.close());IDB.del('kv','mo:save');MO.start({map:'tw',lap:15,dice:2,np:4,lv:2,catch:1});setTimeout(()=>sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close()),4500)",6000))
ST.append(('環遊地王選單',"MO.menu&&MO.menu(true)",500))
ST.append(('環遊地王4人',"MO.close();IDB.del('kv','mo:save');MO.start({map:'af',lap:15,dice:2,np:4,lv:2,catch:1});setTimeout(()=>sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close()),4500)",6000))
if ONLY: ST=[x for x in ST if any(o in x[0] for o in ONLY)]
tot={}
for w,h in SZ:
    a=App(w,h,scale=1); a.ev("S.voice=false;S.nxSec='0'")
    for n,j,t in ST:
        try:
            a.ev(j+";0"); a.wait(t); L=a.ev(JS); a.shot(f"L_{w}x{h}_{n.replace(' ','_')}")
        except Exception as e: L=['!! '+str(e)[:160]]
        for x in L: tot.setdefault(x[:120],[]).append(f'{w}x{h} {n}')
    print(w,h,'錯誤',[x for x in a.err if 'GL Driver' not in x][:4],flush=True); a.close()
for k,v in sorted(tot.items(),key=lambda t:-len(t[1])): print(len(v),k,'@',v[:3])
