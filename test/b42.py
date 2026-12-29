"""所有畫面的按鈕：文字不能超出按鈕"""
from h import App
CK=r"""(()=>{const out=[];document.querySelectorAll('button,.btn,[role=button]').forEach(b=>{const r=b.getBoundingClientRect();if(!r.width||!r.height||r.bottom<0||r.top>innerHeight)return;const cs=getComputedStyle(b);if(cs.visibility==='hidden'||cs.display==='none')return;let over=b.scrollWidth>b.clientWidth+2;const rg=document.createRange();rg.selectNodeContents(b);const tr=rg.getBoundingClientRect();if(tr.width&&(tr.left<r.left-2||tr.right>r.right+2))over=true;if(over)out.push((b.textContent||'').trim().slice(0,30)+' ['+Math.round(r.width)+'/'+b.scrollWidth+']')});return out})()"""
a=App(340,760,scale=1); a.ev("S.voice=false;document.documentElement.style.fontSize=\"18px\"")
def ck(n):
    r=a.ev(CK); print(n, '✓' if not r else '✗', r[:12])
ck('首頁')
for k in ['go','xq','ch','mj']:
    try: a.ev(f"menu('{k}')"); a.wait(700); ck('選單 '+k); a.ev("sheets.slice().forEach(x=>x.close())"); a.wait(300)
    except Exception as e: print('menu',k,str(e)[:80])
a.ev("Settings&&Settings.open&&Settings.open()") if a.ev("typeof Settings!=='undefined'") else None; a.wait(600); ck('設定'); a.ev("sheets.slice().forEach(x=>x.close())")
a.ev("MO.setup()"); a.wait(800); ck('環遊地王開局'); a.ev("$('.sheet [data-net]').click()"); a.wait(600); ck('線上大廳')
a.ev("window.Room=(c,h)=>{setTimeout(()=>h.up(true),30);return {code:c,send(){return Promise.resolve(1)},close(){}}};MN.link('2ABCDE',true);MN.S=[{u:myUid(),n:'很長的名字因因因',c:'man',v:'pumpkin'},{u:'x',n:'小明',c:'gin',v:'rick'}];MN.sz=5;MN.lob();1"); a.wait(500); ck('房間')
a.ev("MN.chatOpen()"); a.wait(400); ck('聊天'); a.ev("sheets.slice().forEach(x=>x.close());MN.leave()")
a.ev("IDB.del('kv','mo:save');MO.mount((()=>{const g=MOD.make({map:'tw',lap:20,np:5,veh:'car'},MO.ids(),Math.random);g.turn=0;g.started=1;g.first=0;return g})())"); a.wait(5000); ck('環遊地王遊戲'); a.ev("MO.owners()"); a.wait(400); ck('地產一覽'); a.ev("sheets.slice().forEach(x=>x!==MO.me&&x.close())"); a.ev("MO.logOpen()"); a.wait(300); ck('紀錄'); a.shot('lg')
print('錯誤',[e for e in a.err if 'GL Driver' not in e][:3]); a.close()
