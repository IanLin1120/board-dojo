"""環遊地王畫面：shotm.py 前綴 地圖 人數 直橫 [額外 JS]"""
import sys
from h import App
p,mp,n,o=sys.argv[1:5]; X=sys.argv[5] if len(sys.argv)>5 else ''; w8=int(sys.argv[6]) if len(sys.argv)>6 else 1500
W,H=(412,892) if o=='p' else (892,412)
a=App(W,H,scale=2); a.ev("IDB.del('kv','mo:save');S.voice=false;0")
a.ev("MO.turn=async()=>{await new Promise(r=>setTimeout(r,600000))};MO.start({map:'%s',lap:15,dice:2,np:%s,lv:2,catch:1});0"%(mp,n)); a.wait(5500)
a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close());0")
if X: a.ev(X+';0')
a.wait(w8); a.shot(p); print([e for e in a.err if 'GL Driver' not in e][:5]); a.close()
