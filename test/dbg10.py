from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.nxSec='0'")
a.ev(r"""window.__L=[];const l0=MO.loop;MO.loop=function(){__L.push('loop '+new Error().stack.split('\n').slice(2,7).join('|'));return l0.apply(this,arguments)};1""")
a.ev("MO.sp=()=>.12;MO.start({map:'tw',lap:2,dice:2,np:4,lv:3,catch:1})"); a.wait(6000)
for x in a.ev("__L"): print(x[:700])
a.close()
