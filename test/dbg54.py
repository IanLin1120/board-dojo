import sys
from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false")
for mp in sys.argv[1].split(','):
    a.ev("MO.el&&MO.close&&MO.close();MO.start({map:'%s',lap:15,dice:2,np:2,lv:2,catch:1})"%mp); a.wait(4500)
    a.ev("MO.turn=async()=>{await new Promise(r=>setTimeout(r,60000))};0"); a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close());MO.view='a';MO.zm=.75"); a.wait(2500); a.shot('ov_'+mp)
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
