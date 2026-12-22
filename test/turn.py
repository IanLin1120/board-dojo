"""輪到我時的介面：turn.py p|l"""
import sys
from h import App
o=sys.argv[1]; W,H=(412,892) if o=='p' else (892,412)
a=App(W,H,scale=2); a.ev("IDB.del('kv','mo:save');S.voice=false;0")
a.ev("MO.start({map:'tw',lap:15,dice:2,np:%s,lv:2,catch:1});MO.g.turn=0;MO.g.P[0].items=['remote','turtle','mega'];0"%(sys.argv[2] if len(sys.argv)>2 else 4)); a.wait(8000)
a.shot('tn1'+o)
a.ev("MO.rq&&(MO.rq.aim=7,MO.bar());0"); a.wait(400); a.shot('tn2'+o)
a.ev("MO.g.pot=5000;MO.shop(MO.g.P[1]&&Object.assign(MO.g.P[0],{items:[]}),1);0"); a.wait(900); a.shot('tn3'+o); a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close());0"); a.wait(500)
a.ev("MO.prop(MO.g.P[0],MO.g.T.find(x=>x.t==='prop'));0"); a.wait(900); a.shot('tn4'+o); a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close());0"); a.wait(500)
a.ev("MO.show('ch',{n:'中了統一發票二獎，得到 $2,000',g:1});0"); a.wait(700); a.shot("tn5"+o)
print([e for e in a.err if 'GL Driver' not in e][:5]); a.close()
