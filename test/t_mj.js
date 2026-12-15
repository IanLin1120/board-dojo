const fs=require('fs');const D=__dirname+'/../web/eng/';const src=['e0_search','e4_mj'].map(f=>fs.readFileSync(D+f+'.js','utf8')).join('\n');
const X=new Function(src+';return {MJ,mjShanten,mjUke,mjTai,mjDiscards,MjGame,mjClaims,mjAiDiscard,mjAiClaim}')();const {MJ}=X;
const sh=(s,m=0)=>X.mjShanten(MJ.cnt(MJ.parse(s)),m);const eq=(n,a,b)=>console.log(JSON.stringify(a)===JSON.stringify(b)?'ok':'FAIL',n,JSON.stringify(a));
eq('win',sh('123萬456萬789筒123條東東東中中'),-1);eq('tenpai',sh('123萬456萬789筒12條東東東中中'),0);eq('1sh',sh('123萬456萬789筒12條東東中中5條'),1);eq('iso',sh('147萬147筒147條東南西北中發白'),10);
eq('uke',X.mjUke(MJ.cnt(MJ.parse('123萬456萬789筒23條東東東中中')),0).T,[[18,4],[21,4]]);
const t=(o)=>{const r=X.mjTai(Object.assign({melds:[],self:false,seat:1,round:0,flowers:[]},o));return r&&[r.tai,r.list.map(x=>x.join('')).join(' ')]};
console.log(t({hand:MJ.parse('123萬456萬789筒123條678條55筒'),tile:20}),t({hand:MJ.parse('111222333444萬555萬東東'),tile:27,self:true}),t({hand:MJ.parse('中中中發發發白白123萬'),melds:[{t:'chi',k:0},{t:'pon',k:27}],tile:2}),t({hand:MJ.parse('東東東南南南西西西北北北中中中發發'),tile:32}));
let st={w:0,d:0,tai:0,n:0,lv:[0,0]},t0=Date.now();
for(let i=0;i<150;i++){const g=X.MjGame({seed:i+1});g.dealer=i%4;g.deal();const LV=[4,1,4,1];let guard=0;while(g.phase!=='end'&&guard++<500){if(g.phase==='draw'){g.draw();continue;}const p=g.turn;
 if(g.phase==='act'){const s=g.drawn!=null?g.canSelf(p):[];if(s.some(q=>q.a==='hu')){g.hu(p,true);break;}const k=s.find(q=>q.a!=='hu');if(k){g.selfKong(k);continue;}const need=17-3*g.melds[p].length;if(g.hands[p].length!==need)throw Error('count '+g.hands[p].length+' '+need);g.discard(X.mjAiDiscard(g,p,LV[p]));continue;}
 if(g.phase==='claim'){let done=false;const A=[1,2,3].map(j=>(g.last.p+j)%4).map(q=>{const c=X.mjClaims(g.hands[q],g.melds[q],g.last.k,q===(g.last.p+1)%4);return c.length?[q,X.mjAiClaim(g,q,c,LV[q])]:null;}).filter(x=>x&&x[1]);const h=A.find(x=>x[1].a==='hu');if(h){g.hu(h[0],false,g.last.p);break;}const b=A.find(x=>x[1].a!=='chi')||A[0];if(b)g.claim(b[0],b[1]);else g.pass();}}
 const tot=g.wall.length+[0,1,2,3].reduce((s,p)=>s+g.hands[p].length+g.disc[p].length+g.flowers[p].length+g.melds[p].reduce((a,m)=>a+(/kong/.test(m.t)?4:3),0),0);if(tot!==144&&!(g.res&&g.res.w>=0&&!g.res.self&&tot===144))console.log('tiles',tot);
 if(g.res.w>=0){st.w++;st.tai+=g.res.tai.tai;st.lv[g.res.w%2]++;if(g.res.d.reduce((a,b)=>a+b)!==0)console.log('sum',g.res.d)}else st.d++;st.n++;}
console.log(st,'avg tai',(st.tai/st.w).toFixed(2),Date.now()-t0,'ms');
