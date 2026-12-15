const L=require('./lib.js'),fs=require('fs');const R=L.mkRand(20261215);const n=9,B0=L.GoBoard(n);const P=(x,y)=>B0.at(x,y),inb=(x,y)=>x>=0&&y>=0&&x<n&&y<n;
const ri=k=>Math.floor(R()*k),N4=[[0,1],[1,0],[0,-1],[-1,0]],N8=[...N4,[1,1],[1,-1],[-1,1],[-1,-1]];
const key=c=>c[0]+','+c[1],uk=s=>s.split(',').map(Number);
function build(blob,inner,gaps,dc){const S=new Set(blob.map(key)),ring=new Set();for(const c of blob)for(const d of N8){const q=[c[0]+d[0],c[1]+d[1]];if(inb(...q)&&!S.has(key(q)))ring.add(key(q));}
 const g=gaps(ring).filter(k=>ring.has(k));g.forEach(k=>ring.delete(k));const all=new Set([...S,...ring,...g]),out=new Set();for(const k of all){const c=uk(k);for(const d of N8){const q=[c[0]+d[0],c[1]+d[1]];if(inb(...q)&&!all.has(key(q)))out.add(key(q));}}
 const B=L.GoBoard(n),ac=3-dc;for(const k of out)B.set(P(...uk(k)),ac);for(const k of ring)B.set(P(...uk(k)),dc);for(const [c,t] of inner)if(S.has(key(c))&&!B.c[P(...c)]){const p=P(...c),v=t?dc:ac;if(!B.legal(p,v))return null;const before=B.key();if(B.play(p,v)>0)return null;}
 for(const h of B.groups())if(!B.libs(h).length)return null;B.M.fill(0,0,6);const reg=[...S,...g].map(k=>P(...uk(k)));return {B,reg,ring:[...ring].map(k=>P(...uk(k))),dc};}
function test(X,first,nm){const {B,reg,ring,dc}=X;if(!ring.length)return null;let tgt=0,bs=0;for(const p of ring)if(B.c[p]===dc){const h=B.hd[p];if(B.sz[h]>bs){bs=B.sz[h];tgt=p;}}if(bs<3)return null;const col=first==='kill'?3-dc:dc;B.M[1]=col;
 const rs=[0,1,2].map(km=>L.goSolve(B,{target:tgt,region:reg,first,komaster:km,limit:60000}));if(rs.some(r=>r.over||!r.win))return null;const o=L.goSolve(B,{target:tgt,region:reg,first:first==='kill'?'live':'kill',limit:60000});if(o.over||o.win===false)return null;
 const ok=[];for(const p of reg){if(B.c[p]||!B.legal(p,col))continue;const Y=L.GoBoard(n).copy(B);Y.play(p,col);const r=L.goSolve(Y,{target:tgt,region:reg,first:first==='kill'?'live':'kill',limit:60000});if(r.over)return null;if(first==='kill'?r.kill:!r.kill)ok.push(p);}if(ok.length!==1)return null;
 return {init:{n,b:B.pts.filter(p=>B.c[p]===1).map(B.name),w:B.pts.filter(p=>B.c[p]===2).map(B.name),stm:col,komi:7.5},tgt:B.name(tgt),reg:reg.map(B.name),first,sol:rs[0].pv.map(B.name),nodes:rs[0].nodes,empt:reg.filter(p=>!B.c[p]).length,name:nm};}
const out=[],seen=new Set();const push=(r,cat,lv)=>{if(!r)return false;const k=JSON.stringify(r.init);if(seen.has(k))return false;seen.add(k);out.push({...r,cat,lv});return true;};
// 經典局形
const SH={'直三':[[0,0],[1,0],[2,0]],'曲三':[[0,0],[1,0],[0,1]],'丁四':[[0,0],[1,0],[2,0],[1,1]],'刀把五':[[0,0],[1,0],[0,1],[1,1],[2,0]],'梅花五':[[1,0],[0,1],[1,1],[2,1],[1,2]],'葡萄六':[[0,0],[1,0],[0,1],[1,1],[2,1],[1,2]]};
for(const [nm,s] of Object.entries(SH))for(const [ox,oy,w] of [[3,3,'中央'],[3,0,'邊上'],[0,0,'角上']])for(const first of ['kill','live']){const blob=s.map(([x,y])=>[x+ox,y+oy]);const X=build(blob,[],()=>[],first==='kill'?2:1);if(X){const r=test(X,first,`${nm}（${w}）`);if(r)push(r,'經典局形',s.length<4?1:s.length<5?1:2);}}
console.error('classic',out.length);const wr=()=>fs.writeFileSync(__dirname+'/go.json',JSON.stringify(out));wr();
// 隨機生成
const want={1:16,2:22,3:20,4:16},have={1:0,2:0,3:0,4:0};let t0=Date.now();const LIM=(+process.argv[2]||420)*1000;
while(Date.now()-t0<LIM&&Object.keys(want).some(k=>have[k]<want[k])){const corner=R()<.6,sz=4+ri(5),st=corner?[ri(2),ri(2)]:[3+ri(3),ri(2)],blob=[st],S=new Set([key(st)]);let gg=0;while(blob.length<sz&&gg++<300){const c=blob[ri(blob.length)],d=N4[ri(4)],q=[c[0]+d[0],c[1]+d[1]];if(!inb(...q)||S.has(key(q))||q[1]>2&&!(corner&&q[0]<2)||q[1]>4||q[0]>6)continue;S.add(key(q));blob.push(q);}
 const inner=[];for(let i=ri(4);i>0;i--)inner.push([blob[ri(blob.length)],R()<.35]);const gn=ri(3),first=R()<.5?'kill':'live';let X;try{X=build(blob,inner,r=>{const a=[...r],o=[];for(let i=0;i<gn;i++)o.push(a[ri(a.length)]);return o;},first==='kill'?2:1);}catch(e){continue;}if(!X)continue;const r=test(X,first,'');if(!r)continue;const len=r.sol.length;if(len<3)continue;
 const d=Math.log(r.nodes+1)+len*.45,lv=d<4.6?1:d<6.4?2:d<8.2?3:4;if(have[lv]>=want[lv])continue;if(push(r,(corner?'角上':'邊上')+(first==='kill'?'殺棋':'做活'),lv)){have[lv]++;wr();}}
console.error(have,out.length);fs.writeFileSync(__dirname+'/go.json',JSON.stringify(out));
