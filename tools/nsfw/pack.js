// 把 NSFWJS（MIT，Infinite Red）的 MobileNetV2 權重整理成自己的格式 → web/nsfw.bin。node pack.js <nsfwjs 套件目錄>
const fs=require('fs'),D=process.argv[2]+'/dist/models/mobilenet_v2/';const m=require(D+'model.min.js'),M=m.default||m,s0=require(D+'group1-shard1of1.min.js'),B=Buffer.from(s0.default||s0,'base64');
const T={};let off=0;for(const g of M.weightsManifest)for(const w of g.weights){const n=w.shape.reduce((a,b)=>a*b,1);T[w.name]={sh:w.shape,q:w.quantization,b:B.subarray(off,off+n),f(i){return this.b[i]*this.q.scale+this.q.min}};off+=n;}if(off!==B.length)throw Error('長度不合 '+off+' '+B.length);
const out=[],F=a=>out.push(Buffer.from(Float32Array.from(a).buffer)),U=b=>{out.push(Buffer.from(b));const p=(4-b.length%4)%4;if(p)out.push(Buffer.alloc(p));};
/* 卷積＋BN 合併：y = (x*K)*mul + bias */
const conv=(k,bn)=>{const K=T[k],n=T[bn+'/gamma'].b.length,mul=[],bi=[];for(let i=0;i<n;i++){const g=T[bn+'/gamma'].f(i),b=T[bn+'/beta'].f(i),mu=T[bn+'/moving_mean'].f(i),v=T[bn+'/moving_variance'].f(i),s=g/Math.sqrt(v+.001);mul.push(s);bi.push(b-mu*s);}F([K.q.min,K.q.scale]);U(K.b);F(mul);F(bi);};
const names=Object.keys(T);conv('Conv1/kernel','bn_Conv1');conv('expanded_conv_depthwise/depthwise_kernel','expanded_conv_depthwise_BN');conv('expanded_conv_project/kernel','expanded_conv_project_BN');
for(let i=1;i<17;i++){const p='block_'+i+'_';conv(p+'expand/kernel',p+'expand_BN');conv(p+'depthwise/depthwise_kernel',p+'depthwise_BN');conv(p+'project/kernel',p+'project_BN');}conv('Conv_1/kernel','Conv_1_bn');
for(const d of ['dense_1','dense_2','dense_3']){const K=T[d+'/kernel'],b=T[d+'/bias'];F([K.q.min,K.q.scale]);U(K.b);F(Array.from(b.b,(_,i)=>b.f(i)));}
const Z=Buffer.concat(out);fs.writeFileSync(__dirname+'/../../web/nsfw.bin',Z);console.log('nsfw.bin',Z.length,names.filter(n=>/dense/.test(n)).map(n=>n+T[n].sh));
