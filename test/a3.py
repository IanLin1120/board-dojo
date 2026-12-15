import sys; sys.path.insert(0,'/home/claude/bd/test'); from h import *
from a2 import tap
import glob
a=App(); a.click('[data-a=go]'); a.w(300)
def closeall(): a.ev("sheets.slice().forEach(s=>s.close())"); a.w(320)
def tab(g,t): closeall(); a.ev(f"setGame('{g}');showTab('{t}')"); a.w(300)
img=[f for f in glob.glob('/mnt/user-data/uploads/*.jpg')][0]
def upload(f):
    with a.pg.expect_file_chooser() as fc: a.click('#anaTools [data-n=img]')
    fc.value.set_files(f); a.until("sheets.length&&document.querySelector('.visW canvas')"); a.w(400)
tab('go','Ana'); a.shot('i0')
upload(img); a.shot('i1'); a.click('.shFoot [data-a=ok]'); a.w(700); a.shot('i2'); a.click('.shFoot [data-e=ok]'); a.w(400)
print('題圖', a.ev("JSON.stringify(AN.cur().s.init)")); a.until("AN.cur().an[0]"); a.w(300); a.shot('i3'); print(a.ev("document.querySelector('#anC').innerText")[:700])
want={'b':set('D3 E3 F4 G4 G3 G2 H2 H1'.split()),'w':set('C4 D4 E4 F5 G5 H6 H4 H3 J2 C3 C2 C1'.split())}; got=a.ev("AN.cur().s.init"); print('辨識正確' if set(got['b'])==want['b'] and set(got['w'])==want['w'] else 'X 辨識錯誤')
for f in ('/tmp/b19.png','/tmp/b9w.png'):
    upload(f); print(f, a.ev("document.querySelector('.shBody .callout').innerText")[:20], a.ev("document.querySelector('[data-n] .on').textContent")); a.click('.shFoot [data-a=ok]'); a.w(500); a.click('.shFoot [data-e=ok]'); a.w(300); print(a.ev("JSON.stringify(AN.cur().s.init)"))
# 貼上
T={'go':'(;GM[1]SZ[9]KM[7.5];B[ee];W[ge])'}
for g,t in T.items():
    tab(g,'Ana'); a.click('#anaTools [data-n=paste]'); a.w(400); a.pg.fill('.shBody textarea',t); a.click('.shFoot [data-a=ok]'); a.w(500); print(g,a.ev("AN.cur().s.mv.join(' ')"),a.ev("AN.cur().s.warn||''"))
    a.click('[data-g=rev]'); a.until("AN.cur().rev&&!AN.busy",90000); a.w(700); print('  轉折',a.ev("[...document.querySelectorAll('[data-tp]')].map(e=>e.innerText.replace(/\\n/g,' ')).join(' | ')"))
    a.shot('v_'+g)
    if a.ev("!!document.querySelector('[data-tp]')"):
        a.click('[data-tp]'); a.until("document.querySelector('.shBody .why')",20000); a.w(300); a.shot('w_'+g); print('  ',a.ev("document.querySelector('.shBody').innerText").replace('\n',' ')[:420]); closeall()
    print('  匯出',a.ev("Rec.export(AN.cur().s)")[:160].replace('\n',' '))
print(a.err)
sheet(['i0','i1','i2','i3'],'/tmp/o1.png'); sheet(['v_chess','w_chess','v_xq','v_go'],'/tmp/o2.png')
