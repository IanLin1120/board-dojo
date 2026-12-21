import sys
from h import App
W,H=(412,892) if sys.argv[1]=='p' else (892,412)
a=App(W,H,scale=1); a.ev("S.voice=false;S.nxSec='0'")
for k in sys.argv[2].split(','):
    a.ev(f"sheets.slice().forEach(x=>x.close());PT.open('{k}',{{lv:2}});sheets.filter(x=>x!==PT.me).slice().forEach(x=>x.close());CLK.afk(true)"); a.wait(9000)
    a.shot(f'{sys.argv[1]}_{k}'); a.ev("CLK.afk(false);PT.close()"); a.wait(500)
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
