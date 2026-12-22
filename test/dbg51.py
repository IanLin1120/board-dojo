import sys
from h import App
W,H=(412,892) if sys.argv[1]=='p' else (892,412)
a=App(W,H,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false")
for n in sys.argv[2].split(','):
    a.ev("MO.el&&MO.close&&MO.close();MO.start({map:'af',lap:15,dice:2,np:%s,lv:2,catch:1})"%n); a.wait(5000)
    a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close())"); a.wait(400)
    a.shot(f'hud_{sys.argv[1]}{n}')
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
