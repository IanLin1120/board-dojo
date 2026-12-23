window.__e=[];addEventListener('error',e=>__e.push(String(e.message)));addEventListener('unhandledrejection',e=>__e.push('P '+(e.reason&&e.reason.message||e.reason)));
S.onboard=true;S.autoUpd=false;S.voice=false;sheets.slice().forEach(s=>s.close());S.ori={mo:'ORI'};saveS();await IDB.del('kv','mo:save');
MO.start({map:'tw',lap:10,dice:2,np:4,lv:2,catch:1});await sleep(16000);
return JSON.stringify({err:__e,el:!!MO.el,z:!!MO.Z,turn:MO.g&&MO.g.turn,size:[innerWidth,innerHeight],fps:await new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;performance.now()-t<2000?requestAnimationFrame(f):r(n/2)};f()})});
