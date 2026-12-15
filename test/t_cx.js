const fs=require('fs');const D=__dirname+'/../web/eng/';const src=['e0_search','e1_chess','e2_xq'].map(f=>fs.readFileSync(D+f+'.js','utf8')).join('\n');
const {Chess,Xiangqi,makeSearch}=new Function(src+';return {Chess,Xiangqi,makeSearch}')();
function perft(G,d){if(!d)return 1;let n=0;for(const m of G.legal()){G.make(m);n+=perft(G,d-1);G.unmake();}return n;}
const c=Chess();const eq=(n,a,b)=>console.log(a===b?'ok':'FAIL',n,a,b);
eq('start4',perft(c,4),197281);c.setFen('r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1');const h=c.P.h1;eq('kiwi3',perft(c,3),97862);eq('hash',c.P.h1,h);c.setFen('8/2p5/3p4/KP5r/1R3p1k/8/4P1P1/8 w - - 0 1');eq('p3 4',perft(c,4),43238);c.setFen('r3k2r/Pppp1ppp/1b3nbN/nP6/BBP1P3/q4N2/Pp1P2PP/R2Q1RK1 w kq - 0 1');eq('p4 3',perft(c,3),9467);
const x=Xiangqi();eq('xq1',perft(x,1),44);eq('xq2',perft(x,2),1920);eq('xq3',perft(x,3),79666);
x.setFen('r1ba1a3/4kn3/2n1b4/pNp1p1p1p/4c4/6P2/P1P2R2P/1CcC5/9/2BAKAB2 w - - 0 1');eq('xq-mid2',perft(x,2),1128);eq('xq-mid3',perft(x,3),43929);
for(const [G,f] of [[c,'rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1'],[c,'r1bqkb1r/pppp1ppp/2n2n2/4p2Q/2B1P3/8/PPPP1PPP/RNB1K1NR w KQkq - 0 1'],[c,'8/8/8/8/8/4k3/4p3/4K3 b - - 0 1'],[x,'rnbakabnr/9/1c5c1/p1p1p1p1p/9/9/P1P1P1P1P/1C5C1/9/RNBAKABNR w - - 0 1'],[x,'3k5/9/9/9/9/9/9/9/4R4/4K4 w - - 0 1']]){G.setFen(f);const S=makeSearch(G),t=Date.now(),r=S({ms:2000,multi:3});console.log(Date.now()-t,'ms nodes',r.nodes,r.map(q=>G.san(q.m)+' '+q.s+' d'+q.d+' '+q.pv.map(G.uci).join(' ')).join(' | '));}
