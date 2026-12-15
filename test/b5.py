"""歡樂牌桌：機器人透過真正的按鈕把每種遊戲玩到結束。時間加速，先用平面版跑多局，再用 3D 版各跑一局"""
import sys; sys.path.insert(0,'/home/claude/board-dojo/test')
from h import *
FAST="{const st=window.setTimeout;window.setTimeout=(f,t,...a)=>st(f,t>60?t/14:t,...a)}"
BOT='''async([k,n])=>{const q=s=>document.querySelector(s),log=[];if(!PT.el)PT.open(k);for(let r=0;r<n;r++){if(PT.done){q('.pty [data-x=again]').click();}let t=0;while(!PT.done&&t++<6000){await new Promise(z=>setTimeout(z,4));const g=PT.g,E=s=>{const b=q('.ptM '+s)||q('.ptB '+s);if(b&&!b.disabled){b.click();return true}return false};
if(k==='bj'&&!g){E('[data-x=bet]');continue}if(!g)continue;
if(k==='b2'&&g.turn===0&&g.win<0){E('[data-x=hint]');if(PT.sel.length)E('[data-x=play]');else if(g.last)E('[data-x=pass]');else return log.concat('領牌沒有提示')}
else if(k==='s7'&&g.turn===0&&!g.over){E('[data-x=hint]');E('[data-x=play]')}
else if(k==='bj'&&g.phase==='play'&&g.turn===0){const b=BJ.best(g.hands[0],g.deal[0],g.hands[0].length===2);E(b==='H'?'[data-x=hit]':b==='S'?'[data-x=stay]':'[data-x=dbl]')}
else if(k==='om'&&g.turn===0&&g.lose<0){const f=OM.from(g),i=Math.random()*g.hands[f].length|0;if(T3.on()){T3.onPick&&T3.onPick(i);T3.onPick&&T3.onPick(i)}else{const B=()=>document.querySelectorAll('.ptB [data-x=take]')[i];B()&&B().click();B()&&B().click()}}
else if(k==='lb'){if(PT.ask)E(Math.random()<.3?'[data-x=call]':'[data-x=nocall]');else if(g.turn===0&&!g.last&&g.rk<0&&g.win<0){E('[data-c]');E('[data-x=play]')}else if(g.turn===0&&g.win<0&&!PT.show){const m=LB.ai(g,0,2,Math.random);if(m){for(const c of m.S)E('[data-c="'+c+'"]');E('[data-x=play]')}else E('[data-x=pass]')}}
else if(k==='xm'){if(PT.ask)E(PT.askC.some(c=>c.a==='hu')?'[data-x=cl]':Math.random()<.5?'[data-x=cl]':'[data-x=cpass]');else if(g.turn===0&&g.phase==='act'){if(E('[data-x=zimo]'))continue;const d=XM.rate(g,0)[0].k;if(E('[data-c="'+d+'"]'))E('[data-x=play]')}}}
if(!PT.done)return log.concat('第'+(r+1)+'局卡住 '+JSON.stringify(g0(PT)).slice(0,300));const d=PT.done.d;if(d&&k!=='bj'&&d.reduce((a,b)=>a+b,0)!==0)log.push('分數不平 '+d);log.push(PT.done.t.slice(0,12))}return log;function g0(p){const g=p.g||{};return {turn:g.turn,phase:g.phase,ask:!!p.ask,h:(g.hands||[]).map(x=>x.length),last:g.last}}}'''
R=[]
G=sys.argv[3].split(',') if len(sys.argv)>3 else ['b2','s7','bj','om','lb','xm']
for d3,n in ((sys.argv[2]=='3d',int(sys.argv[1])),):
    a=App(360,780,scale=1,init=FAST); a.ev(f"()=>{{for(const k in PGS)(S.ptSeen=S.ptSeen||{{}})[k]=1;S.t3d={'true' if d3 else 'false'};S.sound=false}}")
    if d3: a.ev('async()=>{const Z=await T3.init();Z.r.render=()=>{}}')   # 軟體模擬的 GPU 很慢，只驗流程與物件，不真的畫
    for k in G:
        L=a.ev(BOT,[k,n]); ok=len(L)==n and not any('卡住' in x or '不平' in x or '沒有' in x for x in L); R.append(ok); print('✓' if ok else '✗','3D' if d3 else '平面',k,L[:8]); a.ev("()=>PT.close()"); a.wait(200)
    # 麻將：自動打 n 局，遇到能叫就隨機叫
    L=a.ev('''async n=>{setGame('mj');showTab('Play');MjUI.lv=2;MjUI.hist=[];MjUI.g=MjGame({base:3,per:1});MjUI.g.deal();MjUI.render();MjUI.run();const o=[];for(let r=0;r<n;r++){let t=0;while(MjUI.g.phase!=='end'&&t++<9000){await new Promise(z=>setTimeout(z,4));const g=MjUI.g;if(MjUI.ask){const b=document.querySelector('#playBody [data-j='+(Math.random()<.6?'cl':'pass')+']');b&&b.click()}else if(g.turn===0&&g.phase==='act'){const h=document.querySelector('#playBody [data-j=self]');if(h){h.click();continue}const k=mjDiscards(g.view(0))[0].k;const b=document.querySelector('.mjH [data-k="'+k+'"]');if(b){b.click();const c=document.querySelector('.mjH .sel');c&&c.click()}}}if(MjUI.g.phase!=='end'){o.push('卡住');break}o.push(MjUI.g.res.w);await sleep(300);const x=document.querySelector('#playBody [data-j=next]');if(!x){o.push('沒有下一局');break}if(r<n-1)x.click()}return o}''',n); ok=len(L)==n; R.append(ok); print('✓' if ok else '✗','3D' if d3 else '平面','麻將',L); E=[x for x in a.err if 'GL Driver' not in x]; print(E[:5]); R.append(not E); a.close()
print(sum(R),'/',len(R))
