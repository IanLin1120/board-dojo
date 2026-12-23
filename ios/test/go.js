window.__e=[];addEventListener('error',e=>__e.push(String(e.message)));
S.onboard=true;S.autoUpd=false;sheets.slice().forEach(s=>s.close());saveS();setGame('go');
const q=PL.fresh('go',{init:{n:9},me:0,lv:2});PL.start(q);await sleep(1500);St.play(q.s,'E5');PL.render();PL.st.go=q;PL.go&&PL.go();await sleep(9000);
return JSON.stringify({err:__e,mv:q.s.mv.length,tab:curTab,size:[innerWidth,innerHeight]});
