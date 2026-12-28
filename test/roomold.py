"""朋友的 App 版本比較舊時：兩邊都要看到真正的原因；同規則版本（v3.32）照樣能一起玩。roomold.py"""
from net import *
from h import serve
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x if not v or x else '',flush=True)
def w(x,j,t=15000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
O="{map:'tw',bz:28,lap:10,dice:2,veh:'car',np:4}"
T="()=>{window.__t=[];const t0=toast;window.toast=(m,...r)=>{__t.push(String(m));return t0(m,...r)}}"
a=mk(); a.ev("()=>{S.nick='因因';S.voice=false;S.sound=false;saveS()}"); a.ev(T)
a.ev("()=>{MN.lobby(%s);0}"%O); a.wait(300); a.pg.click('.shWrap.on [data-mk]'); w(a,"MN.on&&MN.up",25000); code=a.ev("MN.code")
for v in ('322','324','332'):
    p=serve('/tmp/v33/old'+v); c=mk(a.p,url=f'http://127.0.0.1:{p}/index.html'); c.ev("()=>{S.nick='舊版%s';S.lbOk=3;S.voice=false;S.sound=false;saveS()}"%v); c.ev(T); print('---',v,'規則版本',c.ev("MOD.RV"))
    c.ev("code=>{MN.joinCode(code);0}",code)
    if v=='332':
        ok('v3.32 的朋友進得來',w(a,"MN.S.filter(Boolean).length===2"),[a.ev("MN.S.map(s=>s&&s.n)"),c.ev("__t")]); c.wait(500); c.pg.screenshot(path='/tmp/v33/old332.png'); a.ev("()=>{MN.start();0}"); ok('一起開局',w(c,"MO.g&&MO.el&&MO.g.net",40000))
        d=mk(a.p); d.ev(T); d.ev("()=>{S.nick='阿財';saveS()}"); d.ev("code=>{MN.joinCode(code);0}",code); d.wait(3500); print('  房間裡有舊版時，後到的人看到',d.ev("__t"),'房主',a.ev("__t.slice(-2)")); ok('舊版在場不換人（避免不同步）',a.ev("MN.jq.length")==0 and any('已經開始' in x for x in d.ev("__t")))
    else:
        w(c,"__t.some(x=>/滿了/.test(x))",9000); print('  朋友看到',c.ev("__t")); c.pg.screenshot(path=f'/tmp/v33/old{v}.png'); ok('朋友看得到真正原因',any('更新' in x for x in c.ev("__t"))); ok('房主也知道',any('版本比較舊' in x for x in a.ev("__t")),a.ev("__t")); a.pg.screenshot(path=f'/tmp/v33/oldh{v}.png')
    c.b.close()
print('問題',bad)
