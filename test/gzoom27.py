"""說明書：真的用手指點圖片，放大後要留著；再點一下才關。設定：備份在說明書上面。gzoom27.py"""
import sys; from h import App
bad=0
def ok(n,c,x=''):
    global bad; bad+=not c; print('✅' if c else '❌',n,'' if c else x,flush=True)
a=App(412,892,scale=1); a.ev("S.voice=false;S.sound=false;S.onboard=true;0"); c=a.pg.context.new_cdp_session(a.pg); c.send('Emulation.setTouchEmulationEnabled',{'enabled':True})
def tap(x,y):
    c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]}); a.wait(70); c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
n=a.ev("(()=>{sheets.slice().forEach(s=>s.close());BK.build();return BK.P.length})()"); a.wait(400)
pg=a.ev("(()=>{const r=[];guide();return BK.P.length})()"); a.wait(900); done=0
for i in range(0,n):
    if done>=6: break
    a.ev("i=>{BK.quiet();BK.i=i;BK.rest();BK.live()}",i); a.wait(120)
    q=a.ev("(()=>{const e=[...document.querySelectorAll('.bkm')].filter(x=>x.querySelector('img')&&!x.closest('.bkTry')&&!x.querySelector('.bkTry,button')).map(x=>x.getBoundingClientRect()).find(r=>r.width>40&&r.left>=0&&r.right<=innerWidth&&r.top>0&&r.bottom<innerHeight);return e?[e.left+e.width/2,e.top+e.height/2]:null})()")
    if not q or i%3 or not a.ev("([x,y])=>{const e=document.elementFromPoint(x,y);return !!(e&&e.tagName==='IMG'&&e.closest('.bkm'))}",q): continue
    done+=1; tap(*q); a.wait(900); o=a.ev("document.querySelectorAll('.bkV.on').length"); ok(f'第 {i+1} 頁點圖片：放大後留著',o==1,o)
    if done==1: a.pg.screenshot(path='/tmp/v27/zoom.png')
    if o: tap(206,446); a.wait(500); ok('再點一下關閉，書還開著',a.ev("[document.querySelectorAll('.bkV').length,!!BK.el]")==[0,True],a.ev("[document.querySelectorAll('.bkV').length,!!BK.el]"))
ok('有測到圖片',done>=4,done); a.ev("sheets.slice().forEach(s=>s.close());showTab('Set')"); a.wait(900); H=a.ev("[...document.querySelectorAll('#setBody h3')].map(e=>e.textContent)"); ok('備份在最上面、說明書在它下面',H[:2]==['備份與換手機','使用說明'],H); a.pg.screenshot(path='/tmp/v27/set.png'); print([e for e in a.err if 'WebSocket' not in e and 'ERR_' not in e][:3]); a.close(); print('問題',bad)
