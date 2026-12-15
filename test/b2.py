"""線上對戰測試：兩個瀏覽器，中繼站用 Playwright 的 WebSocket 攔截在測試程式內模擬，不連外、不裝套件"""
import sys; sys.path.insert(0,'/home/claude/board-dojo/test')
from h import *
SUB=[]; SEEN=[]
def relay(ws):
    me={'ws':ws,'t':None}; SUB.append(me)
    def on(m):
        d=bytes(m) if not isinstance(m,str) else m.encode(); i=0
        while i<len(d):
            t=d[i]>>4; i+=1; n=s=0
            while True:
                b=d[i]; i+=1; n|=(b&127)<<s; s+=7
                if not b&128: break
            p=d[i:i+n]; i+=n
            if t==1: ws.send(bytes([0x20,2,0,0]))
            elif t==8: me['t']=p[4:4+(p[2]<<8|p[3])]; ws.send(bytes([0x90,3,p[0],p[1],0]))
            elif t==12: ws.send(bytes([0xd0,0]))
            elif t==3:
                l=p[0]<<8|p[1]; SEEN.append(p[2+l:]); L=[]; k=n
                while True:
                    x=k&127; k>>=7; L.append(x|128 if k else x)
                    if not k: break
                for o in list(SUB):
                    if o['t']==p[2:2+l]:
                        try: o['ws'].send(bytes([0x30]+L)+p)
                        except Exception: SUB.remove(o)
    ws.on_message(on); ws.on_close(lambda *a: SUB.remove(me) if me in SUB else None)
I='try{localStorage.setItem("bd.brokers",JSON.stringify(["wss://dead.invalid/mqtt","wss://relay.invalid/mqtt"]))}catch(e){}'
def mk(p=None):
    x=App(init=I,p=p); x.c.route_web_socket('wss://dead.invalid/mqtt',lambda ws: None); x.c.route_web_socket('wss://relay.invalid/mqtt',relay); x.pg.reload(); x.pg.wait_for_function('window.__ready===true'); x.ev("S.onboard=true;sheets.slice().forEach(x=>x.close())"); x.wait(350); return x
a=mk(); b=mk(a.p); R=[]
def ok(n,v): R.append((n,bool(v))); print(('✓ ' if v else '✗ ')+n)
def w(pg,j,t=9000):
    try: pg.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
def host(g,me):
    a.ev(f"NET.lobby('{g}')"); a.wait(350); a.pg.locator(f'.sheet .seg[data-k=me] button[data-v="{me}"]').click(); a.tap('[data-a=host]'); assert w(a,"!!NET.R&&NET.up",20000),(a.ev('[!!NET.R,NET.up,BROKERS.join()]'),a.err,SUB,a.ev("document.querySelector('.sheet').innerText")); a.wait(200); return a.ev('NET.R.code')
c=host('go',0); ok('第一個中繼站不通時自動換下一個',c[0]=='2'); a.shot('host')
b.ev("NET.lobby('go')"); b.wait(350); b.pg.locator('#ntI').fill(c.lower()); b.tap('[data-a=join]')
ok('雙方進入對局',w(b,"curTab==='Play'&&PL.cur()&&PL.cur().net") and w(a,"curTab==='Play'&&PL.cur().net")); ok('執子相反',a.ev('PL.cur().me')==0 and b.ev('PL.cur().me')==1)
a.ev("PL.user('E5')"); ok('黑的棋傳到白',w(b,"PL.cur().s.mv.join()==='E5'")); ok('還沒輪到時不能下',not a.ev('PL.can()') and b.ev('PL.can()'))
b.ev("PL.user('C7')"); ok('白的棋傳到黑',w(a,"PL.cur().s.mv.length===2")); a.wait(400); a.shot('netplay'); ok('對局中不開 AI 分析',a.ev("Object.keys(PL.cur().an).length")==0)
b.ev("{const f=NET.R.send;NET.R.send=async o=>{if(o.t==='mv'&&window.__drop){window.__drop=0;return true}return f(o)};0}"); a.ev("PL.user('G3')"); w(b,"PL.cur().s.mv.length===3"); b.ev("window.__drop=1;PL.user('C3')"); ok('漏掉的一手會自動補傳',w(a,"PL.cur().s.mv.length===4",12000))
a.ev("void NET.req('undo')"); ok('悔棋請求出現在對方',w(b,"sheets.length&&/悔棋/.test(sheets[sheets.length-1].el.textContent)")); b.tap('.dlg [data-a="1"]'); ok('同意悔棋後雙方一致',w(a,"PL.cur().s.mv.length===2") and w(b,"PL.cur().s.mv.length===2")); a.ev("PL.user('G7')"); ok('悔棋後可以繼續下',w(b,"PL.cur().s.mv.join()==='E5,C7,G7'"))
a.ev("void NET.send({t:'say',x:'👏 好棋！'})"); ok('快捷訊息',w(b,"document.querySelector('.ntB')"))
b.ev("PL.user('C5')"); w(a,"PL.cur().s.mv.length===4"); b.wait(500); b.pg.reload(); b.pg.wait_for_function('window.__ready===true'); b.ev("S.onboard=true;sheets.slice().forEach(x=>x.close());setGame('go');showTab('Play')"); b.wait(400); ok('重開 App 後棋局還在',b.ev('PL.cur().s.mv.length')==4); a.ev("PL.user('G5')"); b.tap('[data-p=relink]'); ok('重新連線後補上離線期間的棋',w(b,"PL.cur().s.mv.length===5",12000)); b.ev("PL.user('E3')"); ok('重連後繼續下',w(a,"PL.cur().s.mv.length===6"))
a.ev("PL.user('虛手')"); w(b,"PL.cur().s.mv.length===7"); b.ev("PL.user('虛手')"); ok('雙方虛手由房主數子',w(a,"sheets.length&&/數子/.test(sheets[sheets.length-1].el.textContent)",15000)); a.pg.get_by_text('確認結果').click(); ok('結果同步',w(b,"PL.cur().done") and a.ev('PL.cur().done.r')==b.ev('PL.cur().done.r'))
a.ev("void NET.req('again')"); w(b,"sheets.length"); b.tap('.dlg [data-a="1"]'); ok('再來一局交換先後',w(a,"PL.cur().me===1&&!PL.cur().s.mv.length") and w(b,"PL.cur().me===0&&!PL.cur().s.mv.length"))
a.ev("PL.finish({w:1-PL.cur().me,r:'認輸'})"); ok('認輸同步',w(b,"PL.cur().done&&PL.cur().done.w===PL.cur().me"))
for g,m in (('xq',['h2e2','h9g7']),('chess',['f2f3','e7e5','g2g4','d8h4'])):
    a.ev('NET.leave()'); b.ev('NET.leave()'); a.wait(400); c=host(g,0); b.ev("NET.lobby('go')"); b.wait(300); b.pg.locator('#ntI').fill(c); b.tap('[data-a=join]'); w(b,f"S.game==='{g}'&&PL.cur()&&PL.cur().net")
    for i,x in enumerate(m): (a if i%2==0 else b).ev(f"PL.user('{x}')"); w(b if i%2==0 else a,f"PL.cur().s.mv.length==={i+1}")
    ok(g+' 連線對局',a.ev('PL.cur().s.mv.join()')==','.join(m)==b.ev('PL.cur().s.mv.join()'))
ok('將死雙方都結束',w(a,"PL.cur().done") and w(b,"PL.cur().done&&PL.cur().done.w===PL.cur().me"))
ok('中繼站看不到棋步明文',not any(b'"t"' in x or b'h2e2' in x for x in SEEN))
ok('房號錯誤不會誤進',b.ev("(async()=>{NET.leave();NET.link('2ZZZZZ',false);await sleep(2500);return !NET.q})()"))
print(a.err,b.err); print(sum(v for _,v in R),'/',len(R)); b.close(); a.close()
