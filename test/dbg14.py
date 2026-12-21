from h import App
FAKE="window.Room=(code,h)=>{window.__h=h;const R={code,me:'x',up:true,send(o){return Promise.resolve(true)},close(){}};setTimeout(()=>h&&h.up(true),30);return R};"
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;"+FAKE)
a.ev("MO.setup()"); a.wait(1200); a.shot('su')
a.ev("sheets.slice().forEach(x=>x.close());MN.lobby({map:'jp',lap:20,dice:2,veh:'sedan'});1"); a.wait(600); a.shot('lb1')
a.ev("MN.link('3KQ7XA',true);MN.S=[{u:myUid(),n:'因因',c:'man',v:'sedan'},{u:'zz',n:'小明',c:'gin',v:'car'}];MN.sz=4;MN.lob();1"); a.wait(600); a.shot('lb2')
a.ev("MN.chat=[{i:1,n:'小明',x:'你這塊地好貴',at:0},{i:0,n:'你',x:'哈哈哈',me:1,at:0},{i:1,n:'小明',a:'data:,',d:3.2,at:0}];sheets.slice().forEach(x=>x.close());MN.chatOpen();1"); a.wait(600); a.shot('ch')
print([e for e in a.err if 'GL' not in e][:3]); a.close()
