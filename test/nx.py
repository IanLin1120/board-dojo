"""自動開下一局：只有賭籌碼的遊戲會倒數；owners 面板、清晰度設定、降畫質判斷。nx.py"""
from h import App
from hud import MK
a=App(356,732,scale=2); a.ev("S.voice=false;S.nxSec='5';S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]))")
R={}
for k in ['te','bj','b2','xm','mj','n9','lb','ht','s7','om','dk','cc','gm']:
    r=a.ev("""async k=>{sheets.slice().forEach(x=>x.close());PT.el&&PT.close();PT.open(k,{lv:2});await sleep(1200);for(let i=0;i<3;i++){const b=[...document.querySelectorAll('.sheet button')].find(x=>/^(開始|知道了)$/.test(x.textContent.trim()));b&&b.click();await sleep(150)}for(let i=0;i<40&&!PT.v;i++)await sleep(100);const t=PT.tok;PT.done={w:0,d:[4,-2,-1,-1],t:'測試',sub:'',xs:null};PT.hold=0;PT.draw();await sleep(700);const b=document.querySelector('[data-x=again]'),c=b&&b.querySelector('.nxC');const n=c?c.textContent:'';return [CH.on(k),!!b,n]}""",k); R[k]=r
print('倒數',R); bad=[k for k,(on,b,n) in R.items() if bool(n)!=on]; print('不符',bad)
a.ev("PT.close()"); a.ev("(()=>{setGame('ot');showTab('Play');const q=PL.fresh('ot',{init:{},me:0});PL.start(q);PL.endAsk(q,{w:0,r:'測試'})})()"); a.wait(6500); print('棋類結束面板還在',a.ev("[!!document.querySelector('.sheet [data-e=again]'),document.querySelector('.sheet .btnCol').innerText]"))
a.ev("sheets.slice().forEach(x=>x.close())")
a.ev(MK,['af',.2,'']); a.wait(4500); a.ev("(()=>{const g=MO.g,W={'納米比沙漠':5,'維多利亞瀑布':4,'卡薩布蘭加':1,'馬拉喀什':1,'克魯格公園':1,'尚吉巴':0,'馬達加斯加':0,'塞倫蓋蒂':0};g.T.forEach(x=>{if(x.t!=='prop')return;x.own=x.n in W?0:x.own===0?1:x.own;if(x.n in W)x.lv=W[x.n]});g.P[0].cash=23100;g.P[0].loan=10800;MO.draw();MO.owners()})()"); a.wait(1200); a.shot('own')
print('地產一覽',a.ev("[document.querySelector('.moOw strong').textContent,document.querySelector('[data-pc=\"0\"] .moN>small').textContent]"))
a.ev("sheets.slice(-1)[0].close();MO.camSet()"); a.wait(700); a.shot('cam'); print('清晰度',a.ev("(async()=>{const o=[MO.Z.r.getPixelRatio()];for(const v of ['h','s','']){document.querySelector('[data-hd] [data-v=\"'+v+'\"]').click();await sleep(60);o.push([v,MO.Z.r.getPixelRatio()])}return JSON.stringify(o)})()"))
print('降畫質（模擬 120Hz）',a.ev("""()=>{const mk=()=>{let pr=2.6;return {r:{getPixelRatio:()=>pr,setPixelRatio:v=>pr=v,shadowMap:{}}}},run=(Z,n,iv,busy)=>{let t=Z.T||1000;for(let i=0;i<n;i++){t+=iv;T3.gate(Z,t,busy)}Z.T=t;return +Z.r.getPixelRatio().toFixed(2)};const A=mk(),B=mk(),C=mk(),D=mk();run(A,200,8.33,true);const idle=run(A,3000,8.33,false),b=run(B,2000,16.7,true),c=run(C,3000,25,true);const d=[run(D,200,8.33,true),run(D,600,30,true),run(D,6000,8.33,true)];return JSON.stringify({靜止很久:idle,穩定60:b,只有40:c,卡一下再恢復:d})}"""))
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
