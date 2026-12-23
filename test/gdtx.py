"""天神、惡魔、天罰的每一句台詞：直式橫式都不能擋到按鈕、玩家卡片、公告和下方列。gdtx.py [pic]"""
import sys; from vt import VA; from hud import MK
JS="""(ban)=>{const out=[],E=MO.el,vis=e=>{const b=e.getBoundingClientRect(),s=getComputedStyle(e);return b.width>2&&b.height>2&&s.visibility!=='hidden'&&s.display!=='none'&&+s.opacity>.05?b:null};
E.querySelectorAll('.mtG').forEach(x=>x.remove());if(ban){MO.banner(ban,99999);MO.bubble(0,'齁，你家怎麼這麼貴啦！')}
const obs=[...E.querySelectorAll('button,[data-pc],.moSay,.moB,.moBar,.moTop,.moMs,.moPz,.moBn,.moS')].map(e=>[e.className||e.dataset.m||e.tagName,vis(e)]).filter(x=>x[1]);
const all=[];for(const [id,L] of Object.entries(MT.D.god))for(const t of L){const ev=MO.DEVS.some(x=>x[0]===id),e=document.createElement('div');e.className='mtG on '+(ev?'ev':'');e.style.transition='none';e.innerHTML='<span></span>';e.firstChild.textContent=t;E.append(e);MT.gfit&&MT.gfit(e);const r=document.createRange();r.selectNodeContents(e.firstChild);const R=[...r.getClientRects()],lh=new Set(R.map(q=>Math.round(q.top))).size,x0=Math.min(...R.map(q=>q.left)),x1=Math.max(...R.map(q=>q.right)),y0=Math.min(...R.map(q=>q.top)),y1=Math.max(...R.map(q=>q.bottom));
 const hit=obs.filter(([n,b])=>x0<b.right-1&&x1>b.left+1&&y0<b.bottom-1&&y1>b.top+1).map(o=>o[0]);if(x0<4||x1>innerWidth-4)hit.push('超出');all.push([id,t.length,lh,[x0,y0,x1,y1].map(Math.round)]);if(hit.length)out.push([id,t,lh,hit]);e.remove()}
return {n:all.length,mx:Math.max(...all.map(a=>a[1])),ln:Math.max(...all.map(a=>a[2])),bad:out,box:[Math.min(...all.map(a=>a[3][0])),Math.min(...all.map(a=>a[3][1])),Math.max(...all.map(a=>a[3][2])),Math.max(...all.map(a=>a[3][3]))]}}"""
if __name__=='__main__':
    tot=0
    for W,H,fs in ((356,732,''),(356,772,''),(412,915,''),(356,732,'19px'),(320,640,''),(732,356,''),(890,400,''),(640,320,'')):
        a=VA(W,H,scale=1); a.ev("S.voice=false;S.sound=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if W>H else "")); a.ev(MK,['kr',.8,fs]); a.wait(2200); a.ev("()=>{MO.Z.r.render=()=>{};0}")
        for ban in ('','🚦 特色活動時間：木頭人！4 個人同場比賽，都完成就比誰快'):
            r=a.ev(JS,ban); tot+=len(r['bad']); print(W,H,fs,'有公告' if ban else '沒公告','有泡泡' if ban else '',f"{r['n']} 句 最長 {r['mx']} 字 最多 {r['ln']} 行 範圍 {r['box']} 擋到 {len(r['bad'])}",[(b[1][:14],b[2],b[3]) for b in r['bad'][:4]],flush=True)
        a.close()
    print('合計擋到',tot)
