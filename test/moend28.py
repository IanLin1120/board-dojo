"""環遊地王的結算、各種選擇視窗：直式橫式量按鈕。moend28.py [寬x高,…]"""
import sys; A=sys.argv[1:]; from h import App; from hud import MK; from eq28 import EQ; from end28 import POS; from vt import sheet
SZ=[tuple(map(int,x.split('x'))) for x in (A[0] if A else '356x732,844x390,732x356').split(',')]; tot=0
IT=[('加蓋',"MO.choose('🏗️ 回到起點，要加蓋嗎？','可以選自己的地加蓋，最多 2 次，照現在的行情付錢。<br><small>你的現金 $229,990，有 4 塊地可以加蓋。</small>',[['go','選地加蓋','pri'],['no','先不要']])"),
('錢不夠',"MO.choose('💸 錢不夠，還差 $12,340','現金 $1,200。可以向銀行貸款 $50,000',[['loan','向銀行貸款 $50,000','pri'],['sell','賣地'],['no','宣告破產']])"),
('買地',"MO.choose('🏠 要買這塊地嗎？',`${MO.thead(MO.g.T.find(x=>x.t==='prop'))}${MO.tinfo(MO.g.T.find(x=>x.t==='prop'))}`,[['0','只買地（$5,500）','pri'],['1','買地＋一棟（$9,000）'],['2','買地＋兩棟（$12,000）'],['no','先不買']])"),
('防護罩',"MO.choose('🛡️ 要用防護罩嗎？','這次台中的過路費 <b>$12,000</b>。防護罩一局只有一次',[['use','用防護罩（免付 $12,000）','pri'],['take','用了並收購（$22,000）'],['no','不用，照付']])"),
('用道具',"MO.choose('🎲 加倍骰','下次擲骰加倍<br><small>成功率 85%</small>',[['use','使用','pri'],['no','先不要']])"),
('閒錢稅',"MO.choose('💤 閒錢稅','你的現金 <b>$229,990</b>，超過安全額度',[['up','🏗️ 拿去升級我的地','pri'],['tax','直接繳 $12,345']])"),
('接濟',"MO.choose('💝 小滿快破產了','小滿還差 $12,340 付不出來。你可以無償送他',[['give','送他 $27,340','pri'],['turn','幫他多爭取一回合'],['no','不幫忙']])"),
('保險',"MO.choose('☂️ 房屋保險','保費 <b>$12,000</b>，保障 6 圈。',[['buy','投保（$12,000）','pri'],['no','不用']])"),
('離開',"MO.leave()"),('道具屋',"MO.shop(MO.g.P[0])"),('地產',"MO.owners()"),('更多',"document.querySelector('[data-m=more]').click()"),('視角',"MO.camSet()"),('規則',"MO.rules()"),('紀錄',"MO.logOpen()"),('任務',"document.querySelector('.moMs').click()"),('暫停',"MPZ.ask?MPZ.ask():document.querySelector('.moPa').click()")]
for W,H in SZ:
    a=App(W,H,scale=1.5); a.ev("S.voice=false;S.sound=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if W>H else "")); a.ev(MK,['vc',.18,'']); a.wait(3500); F=[]
    a.ev("()=>{MN.quiet=1;const g=MO.g;g.P[0].cash=500000;g.T.filter(x=>x.t==='prop').forEach((x,i)=>{x.own=i%5===4?-1:(i*7)%4;x.lv=x.own<0?0:i%5})}")
    def go(n,js):
        global tot
        a.ev("()=>{const D=[...document.querySelectorAll('button')].find(b=>b.offsetWidth&&/^(取消|繼續玩)$/.test(b.textContent.trim())&&!b.closest('.sheet'));D&&D.click();sheets.slice().forEach(s=>s!==MO.me&&s.close());const m=document.querySelector('.moMenu:not([hidden])');m&&document.querySelector('[data-m=more]').click()}"); a.wait(450)
        try: a.ev("()=>{"+js+";0}")
        except Exception as e: print('✗',n,str(e)[:120]); return
        a.wait(750); r=a.ev(EQ); f=f'/tmp/v28/me_{W}_{len(F)}.png'; a.pg.screenshot(path=f); F.append(f); tot+=len(r); print('BAD' if r else 'OK ',f'{W}x{H}',n,r,flush=True)
    for n,js in IT: go(n,js)
    go('結算',"MO.g.over={why:'跑完圈數'};MO.end()"); a.wait(1200); r=a.ev(POS); print(f'{W}x{H} 結算位置',r); tot+=len(r[0]) if isinstance(r[0],list) else 1; a.pg.screenshot(path=F[-1])
    sheet(F,f'/tmp/v28/me_{W}.jpg',9 if H>W else 4,220 if H>W else 480); print([x[:200] for x in a.err if 'GL Driver' not in x and 'proxy' not in x and 'willRead' not in x][:4]); a.close()
print('問題',tot)
