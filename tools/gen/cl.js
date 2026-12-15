const L=require('./lib.js'),fs=require('fs');const g=process.argv[2],LIM=(+process.argv[3]||420)*1000;const G=g==='chess'?L.Chess():L.Xiangqi(),S=L.makeSearch(G),R=L.mkRand(g==='chess'?777:999);
const V=p=>Math.abs(G.val[Math.abs(p)]),mateN=s=>s>29000?Math.ceil((30000-s)/2):0;const out=[],seen=new Set(),have={};const t0=Date.now();const want=g==='chess'?{m1:6,m2:16,m3:14,m4:10,win:26}:{m1:6,m2:18,m3:16,m4:12,win:20};
const S0=G.fen();let games=0;while(Date.now()-t0<LIM&&Object.keys(want).some(k=>(have[k]||0)<want[k])){G.setFen(S0);games++;let ply=0;const got={};while(ply++<160){if(G.over())break;const r=S({ms:ply<8?30:60,multi:ply<14?4:2,depth:ply<8?3:5});if(!r.length)break;
   const b=r[0],c=r[1];const mn=mateN(b.s);if(ply>14){const gap=c?b.s-c.s:9999;let kind=mn?(mn<4?'m'+mn:mn<7?'m4':''):(b.s>180&&b.s<900&&gap>190?'win':'');const only=c?!mateN(c.s)||mateN(c.s)>mn+1:true;
     if(kind&&!got[kind]&&(have[kind]||0)<want[kind]&&(mn?only:true)){const fen=G.fen(),v=S({ms:1500,multi:2,fresh:true});const b2=v[0],c2=v[1];const m2=mateN(b2.s),k2=m2?(m2<4?'m'+m2:m2<7?'m4':''):(b2.s>170&&b2.s<1000&&(!c2||b2.s-c2.s>170)?'win':'');
       if(k2===kind&&b2.m===b.m&&(!m2||!c2||!mateN(c2.s))&&!seen.has(fen)){/* 勝勢題：解必須有多步 */ const cap=G.b[(b2.m>>7)&127],trivial=kind==='win'&&(b2.pv.length<3||cap&&V(cap)>V(G.b[b2.m&127])+50&&!G.attacked((b2.m>>7)&127,-G.P.stm));const inc=G.inCheck(G.P.stm)&&G.legal().length<3;
         if(!trivial&&!inc){seen.add(fen);have[kind]=(have[kind]||0)+1;got[kind]=1;out.push({init:{fen},kind,mn:m2,sol:b2.pv.map(G.uci),s:b2.s,cap:cap?1:0});}}G.setFen(fen);}}
   let k=0;if(ply<14)k=Math.floor(R()*r.length);else if(R()<.16&&r[1])k=1;if(R()<.07){const A=G.legal();G.make(A[Math.floor(R()*A.length)]);}else G.make(r[k].m);}
 if(games%10===0)console.error(g,games,JSON.stringify(have));}
fs.writeFileSync(__dirname+'/'+g+'.json',JSON.stringify(out));console.error('done',g,games,have);
