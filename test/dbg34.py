from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false")
a.ev("MO.start({map:'af',lap:15,dice:2,np:4,lv:2,catch:1})"); a.wait(4000)
print(a.ev("(async()=>{const t=performance.now();await MO.anim(1000,()=>{});return [performance.now()-t, MO.sp(), String(MO.sp).slice(0,120)]})()"))
a.close()
