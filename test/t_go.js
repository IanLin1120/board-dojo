const fs=require('fs');const D=__dirname+'/../web/eng/';const src=['e0_search','e3_go'].map(f=>fs.readFileSync(D+f+'.js','utf8')).join('\n');
const {GoBoard,GoMCTS,goSolve,goTactic}=new Function(src+';return {GoBoard,GoMCTS,goSolve,goTactic}')();
const show=(B,own)=>{for(let y=0;y<B.n;y++)console.log(Array.from({length:B.n},(_,x)=>own?(own[B.at(x,y)]>.3?'#':own[B.at(x,y)]<-.3?'o':'.'):'.XO'[B.c[B.at(x,y)]]).join(' '));};
// 題圖
const B=GoBoard(9);for(const s of 'D3 E3 F4 G4 G3 G2 H2 H1'.split(' '))B.set(B.parse(s),1);for(const s of 'C4 D4 E4 F5 G5 H6 H4 H3 J2 C3 C2 C1'.split(' '))B.set(B.parse(s),2);B.M[1]=1;show(B);
const reg='D1 E1 F1 G1 D2 E2 F2 F3 J1'.split(' ').map(B.parse);
for(const km of [0,1,2]){let t=Date.now(),r=goSolve(B,{target:B.parse('G3'),region:reg,first:'live',komaster:km,limit:3e6});console.log('live',km,r.win,r.over,r.nodes,r.pv.map(B.name).join(' '),Date.now()-t);}
// 每個第一手
for(const p of reg){const X=GoBoard(9).copy(B);if(!X.legal(p,1))continue;X.play(p,1);const r=goSolve(X,{target:B.parse('G3'),region:reg,first:'kill',limit:3e6});console.log(B.name(p),r.kill?'死':'活',r.over?'?':'' ,r.pv.map(B.name).join(' '));}
for(const n of [9,13,19]){const X=GoBoard(n),A=GoMCTS(n);X.play(X.parse(n===9?'E5':'D4'),1);const t=Date.now(),r=A.search(X,{ms:2000});console.log(n,r.sims,'win',r.win.toFixed(2),r.score.toFixed(1),r.moves.slice(0,4).map(m=>X.name(m.m)+':'+m.v+':'+m.win.toFixed(2)).join(' '));}
// 自戰：強 vs 弱
let w=0;for(let g=0;g<4;g++){const X=GoBoard(9),A=GoMCTS(9);let ps=0,k=0;while(ps<2&&k++<120){const strong=(X.M[1]===1)===(g%2===0);const r=A.search(X,{sims:strong?1500:80,ms:1e5});const m=r.moves[0].m;ps=m?0:ps+1;X.play(m,X.M[1]);}const o=A.ownership(X,200);const bw=o.score>7.5;if(bw===(g%2===0))w++;if(!g){show(X);console.log(o.score);}}console.log('strong wins',w,'/4');
