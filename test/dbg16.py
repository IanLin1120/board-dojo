from h import App
a=App(412,892,scale=1); a.ev("S.voice=false;window.Room=(c,h)=>{setTimeout(()=>h.up(true),30);return {code:c,send(){return Promise.resolve(1)},close(){}}}")
a.ev("MN.lobby({map:'tw',lap:20,dice:2,veh:'car'});MN.link('1FVSWG',true);MN.S=[{u:myUid(),n:'因因',c:'man',v:'car'}];MN.sz=4;MN.lob();1"); a.wait(700); a.shot('r1')
a.ev("MN.invite()"); a.wait(4000); a.shot('r2')
a.ev("sheets.slice().forEach(x=>x.close());MN.leave();MN.lobby({map:'tw',lap:20,dice:2,veh:'car'});1"); a.wait(500); a.shot('r3')
print([e for e in a.err if 'GL' not in e][:3]); a.close()
