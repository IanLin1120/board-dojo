// 洗牌隨機性檢查：每張牌落在每個位置的次數（卡方）、相鄰同點／同花／連號的比例是否等於理論值
const fs=require('fs'),P=__dirname+'/../web/eng/',X=new Function(['e0_search','e4_mj','e6_card'].map(f=>fs.readFileSync(P+f+'.js','utf8')).join('\n')+';return {PK,trueR,MjGame}')(),{PK,trueR}=X;
const N=60000,C=Array.from({length:52},()=>new Float64Array(52));let rk=0,su=0,sq=0,seen=new Set;for(let t=0;t<N;t++){const d=PK.shuf(PK.deck(),trueR);if(d.length!==52||new Set(d).size!==52)throw 1;seen.add(d.join());for(let i=0;i<52;i++){C[d[i]][i]++;if(i){rk+=(d[i]>>2)===(d[i-1]>>2);su+=(d[i]&3)===(d[i-1]&3);sq+=Math.abs((d[i]>>2)-(d[i-1]>>2))===1;}}}
let x=0;const e=N/52;C.forEach(r=>r.forEach(v=>x+=(v-e)**2/e));const df=51*51,z=(x-df)/Math.sqrt(2*df),n=N*51;const L=[['相鄰同點',rk/n,3/51],['相鄰同花',su/n,12/51],['相鄰連號',sq/n,2*12*16/(52*51)]];
console.log('卡方 z =',z.toFixed(2),Math.abs(z)<4?'✓':'✗','重複排列',N-seen.size);L.forEach(([a,b,c])=>console.log(a,(b*100).toFixed(2)+'%','理論',(c*100).toFixed(2)+'%',Math.abs(b-c)<.0015?'✓':'✗'));
