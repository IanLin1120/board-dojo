import sys
from h import App
W,H=(412,892) if sys.argv[1]=='p' else (892,412)
a=App(W,H,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.nxSec='0'")
a.ev("MO.start({map:'"+(sys.argv[2] if len(sys.argv)>2 else 'tw')+"',lap:15,dice:2,np:4,lv:2,catch:1})"); a.wait(int(sys.argv[3]) if len(sys.argv)>3 else 6000)
a.shot('mo_'+sys.argv[1])
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
