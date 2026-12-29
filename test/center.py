"""圖示按鈕有沒有置中：打開各個畫面，量圖示中心和按鈕中心的距離。center.py [寬x高]"""
import sys,json; from h import App
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '356x732').split('x'))
J="""()=>{const R=[],seen=new Set();for(const b of document.querySelectorAll('button,.btn,.ic')){const r=b.getBoundingClientRect(),c=getComputedStyle(b);if(r.width<14||r.height<14||c.visibility==='hidden'||+c.opacity<.1||r.right<0||r.left>innerWidth||r.bottom<0||r.top>innerHeight)continue;const txt=[...b.childNodes].filter(n=>n.nodeType===3&&n.textContent.trim()).length,ks=[...b.querySelectorAll('svg,img')].filter(x=>{const q=x.getBoundingClientRect();return q.width>4&&q.height>4&&!x.closest('svg svg')});let box=null;const g=document.createRange();if(b.textContent.trim()===''||ks.length&&!b.textContent.trim()){if(!ks.length)continue;const q=ks.map(x=>x.getBoundingClientRect());box=[Math.min(...q.map(x=>x.left)),Math.min(...q.map(x=>x.top)),Math.max(...q.map(x=>x.right)),Math.max(...q.map(x=>x.bottom))]}else if(b.textContent.trim().length<=3){g.selectNodeContents(b);const q=[...g.getClientRects()].filter(x=>x.width>1);if(!q.length)continue;box=[Math.min(...q.map(x=>x.left)),Math.min(...q.map(x=>x.top)),Math.max(...q.map(x=>x.right)),Math.max(...q.map(x=>x.bottom))]}else continue;const dx=(box[0]+box[2])/2-(r.left+r.right)/2,dy=(box[1]+box[3])/2-(r.top+r.bottom)/2;const k=(b.className||b.tagName)+'|'+(b.getAttribute('aria-label')||b.dataset.m||b.dataset.x||b.textContent.trim().slice(0,4));if(seen.has(k))continue;seen.add(k);if(Math.abs(dx)>1.2||Math.abs(dy)>2.2)R.push([k,+dx.toFixed(1),+dy.toFixed(1),Math.round(r.width)+'x'+Math.round(r.height)].join(' '))}return R}"""
a=App(W,H,scale=2); a.ev("S.voice=false;S.sound=false;IDB.del('kv','mo:save');0")
def t(n,js,ms=900):
    try: a.ev(js)
    except Exception as e: print(n,'開不了',str(e)[:120]); return
    a.wait(ms); L=a.ev(J); print(n,len(L) or 'OK'); [print('    ',x) for x in L]; a.pg.screenshot(path=f'/tmp/s_ct_{n}.png'); a.ev("()=>{while(sheets.length){const n=sheets.length;sheets[sheets.length-1].close();if(sheets.length>=n)sheets.pop()}document.querySelectorAll('.shWrap').forEach(x=>x.remove())}"); a.wait(400)
t('首頁',"()=>{}"); t('開新局',"()=>{MO.setup()}"); t('設定',"()=>{const f=window.openSet||window.SetUI;document.querySelector('[data-set],[aria-label=設定]')?.click()}"); t('紀錄',"()=>{REC.sheet()}"); t('說明書',"()=>{BK.open()}"); t('大廳',"()=>{window.LB&&LB.open&&LB.open()}")
for tab in ('Home','Learn','Play','Ana','Pz'): t('分頁'+tab,"t=>{try{go(t)}catch(e){}}".replace('t=>','()=>').replace('go(t)',f"goTab?goTab('{tab}'):0"))
for k in ('te','mj','b2','dk','cc','gm'): t('牌桌'+k,"()=>{S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));PT.open('%s',{o:TB['%s'].opts?PT.optDef('%s'):undefined})}"%(k,k,k),3500)
from hud import MK
a.ev(MK,['tw',.18,'']); a.wait(5000); L=a.ev(J); print('環遊地王',len(L) or 'OK'); [print('    ',x) for x in L]
for n,js in (('玩家卡',"MO.info(MO.g.P[3])"),('地產',"MO.owners()"),('一塊地',"MO.tileInfo(MO.g.T.findIndex(x=>x.t==='prop'))"),('對話',"MO.chatOpen?MO.chatOpen():MT.open()"),('紀錄2',"MO.logOpen()"),('任務',"MO.msOpen&&MO.msOpen()")):
    try: a.ev("()=>{"+js+"}")
    except Exception as e: print(n,'開不了',str(e)[:90]); continue
    a.wait(800); L=a.ev(J); print(n,len(L) or 'OK'); [print('    ',x) for x in L]; a.pg.screenshot(path=f'/tmp/s_ct_{n}.png'); a.ev("()=>{while(sheets.length&&sheets[sheets.length-1]!==MO.me)sheets[sheets.length-1].close();if(MO.lp)MO.logOpen()}"); a.wait(350)
print([e[:200] for e in a.err if 'GL Driver' not in e][:5]); a.close()
