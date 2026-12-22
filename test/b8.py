"""手機專屬功能（模擬 Java 端）：橫直切換、台灣語音合成與退路、離線 Gemini 下載／講解／看圖"""
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from h import *
a=App(800,360,scale=1,init='''
Object.assign(NB,{orient(x){(window.OR=window.OR||[]).push(x)},ttsVoices(){return JSON.stringify(["cmn-tw-x-ctc-local","cmn-tw-x-ctd-local","cmn-tw-x-cte-local"])},sayV(t){(window.SV=window.SV||[]).push(t)},
synth(id,t,v,p,r){(window.SY=window.SY||[]).push([t,v,p,r]);const n=24000*.5|0,b=new Uint8Array(44+n*2),d=new DataView(b.buffer);const w=(o,s)=>[...s].forEach((c,i)=>b[o+i]=c.charCodeAt(0));w(0,'RIFF');d.setUint32(4,36+n*2,true);w(8,'WAVEfmt ');d.setUint32(16,16,true);d.setUint16(20,1,true);d.setUint16(22,1,true);d.setUint32(24,24000,true);d.setUint32(28,48000,true);d.setUint16(32,2,true);d.setUint16(34,16,true);w(36,'data');d.setUint32(40,n*2,true);for(let i=0;i<n;i++)d.setInt16(44+i*2,Math.sin(i/9)*5000,true);let s='';b.forEach(x=>s+=String.fromCharCode(x));setTimeout(()=>window.Vo&&Vo.wav(id,window.BADV?'':btoa(s)),40)},
nanoStatus(){setTimeout(()=>window.NANO&&NANO.on({t:'st',s:window.NS==null?1:window.NS,n:'nano-v3'}),20)},nanoDown(){let d=0;const z=setInterval(()=>{d+=5e8;if(d>2e9){clearInterval(z);window.NS=3;NANO.on({t:'dl',ok:1})}else NANO.on({t:'dl',d,n:2e9})},150)},nanoAsk(id,p,b){window.NP=[p,b.length];setTimeout(()=>NANO.on({t:'re',id,x:b?'{"fen":"4k3/8/8/8/8/8/8/4K2R w - - 0 1"}':'**重點**：先佔大場。'}),50)}});''')
R=[]
def ok(n,v,x=''): R.append(bool(v)); print('✓' if v else '✗',n,x)
a.ev("()=>{for(const k in PGS)(S.ptSeen=S.ptSeen||{})[k]=1;S.sound=true;S.voice=true;PT.open('b2',{lv:2})}"); a.wait(3500)
ok('進牌桌轉橫式',a.ev('OR')==[1]); ok('預設用手機台灣語音合成',a.ev("!!window.SY&&SY.length>3"),a.ev("SY.slice(0,4)"))
ok('小句音高語速各不同',a.ev("new Set(SY.map(x=>x[2]+'|'+x[3])).size")>6)
t=a.ev("(async()=>{Vo.stop();const t0=Date.now();Vo.say('man','rob',null,0);await sleep(60);await Vo.idle(6000);return Date.now()-t0})()"); ok('逐句播放並等待講完',600<t<4000,t)
a.ev("()=>{window.BADV=1;Vo.wc.clear();Vo.stop();Vo.say('jun','mad',null,0)}"); a.wait(900); ok('合成失敗改用直接唸',a.ev("(window.SV||[]).length>0"),a.ev("window.SV"))
ok('講台語的鐵牛、春嬌嬤不走手機語音',a.ev("(()=>{const n=SY.length;Vo.stop();Vo.say('ma','hu');Vo.say('niu','hu');return SY.length===n})()")); ok('夾雜角色的台語句子都指定走語音包',a.ev("['gin','dj','cai'].every(c=>Array.isArray(VT.N[c])&&VT.N[c].length>3)"))
a.ev('PT.close()'); ok('離開切回直式',a.ev('OR[OR.length-1]')==0)
a.ev("showTab('Set')"); a.wait(400); ok('離線 AI 可下載',a.ev("$('#nanoC').textContent.includes('下載後就能離線')")); a.ev("$('[data-nn=get]').click()"); a.wait(400); ok('顯示下載進度',a.ev("/%/.test($('#nanoC').textContent)"),a.ev("$('#nanoC small').textContent")); a.wait(1200); ok('下載完可以用',a.ev("NANO.ok()&&$('#nanoC').textContent.includes('可以使用')"))
a.ev("setGame('go');showTab('Ana');AN.demo();AN.go(6)"); a.wait(4500); a.ev("(()=>{const q=AN.cur();deepTalk(q.s,q.an[q.s.i])})()"); a.wait(1200); ok('深入解說用離線 Gemini',a.ev("$('#dpT').textContent.includes('先佔大場')&&$('#dpT').textContent.includes('離線')")); ok('問題裡有引擎分析',a.ev("/引擎評估/.test(NP[0])"),a.ev("NP[0].length"))
ok('看圖辨識用離線',a.ev("(async()=>{const c=document.createElement('canvas');c.width=2000;c.height=1500;const d=c.toDataURL('image/jpeg').split(',')[1];const j=await geminiJSON([{text:'x'},{inlineData:{mimeType:'image/jpeg',data:d}}]);return j.fen&&NP[1]>0})()"))
E=[x for x in a.err if 'GL Driver' not in x]; print(E[:4]); ok('沒有錯誤',not E); print(sum(R),'/',len(R)); a.close()
