window.__e=[];addEventListener('error',e=>__e.push(String(e.message)));
S.onboard=true;S.autoUpd=false;S.voice=false;S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));sheets.slice().forEach(s=>s.close());saveS();
PT.open('te',{o:{lim:1,bb:20},lv:2});await sleep(14000);return JSON.stringify({err:__e,el:!!PT.el,size:[innerWidth,innerHeight]});
