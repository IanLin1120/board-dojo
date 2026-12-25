"""後台「原創證明」：簽章、聲明、隱形浮水印（這一包、舊 APK、單張圖）、當場簽名和公開核對頁。own26.py <金鑰檔> <可疑檔...>"""
import sys,subprocess,re; from h import App
R=[]
def ok(n,v,x=''): R.append(bool(v)); print('✅' if v else '❌',n,x,flush=True)
a=App(356,732,scale=2); K=open(sys.argv[1],encoding='utf8').read()
ok('沒有金鑰打不開',a.ev("(async()=>{await GUARD.admin();const t=sheets[sheets.length-1].el.textContent;sheets.slice().forEach(s=>s.close());return /管理者登入/.test(t)&&!/原創證明/.test(t)})()"))
a.ev("async t=>{await GUARD.key(t);await GUARD.admin();0}",K); a.wait(600); ok('有原創證明分頁',a.ev("!!document.querySelector('[data-own]')")); a.shot('own0')
a.ev("document.querySelector('[data-own]').click()"); a.wait(900); a.shot('own1'); ok('聲明簽名正確',a.ev("document.querySelector('[data-ow=sg]').className==='ok'"))
def run(js,files=None,t=120):
    if files:
        with a.pg.expect_file_chooser() as fc: a.ev(js)
        fc.value.set_files(files)
    else: a.ev(js)
    for _ in range(t*2):
        a.wait(500)
        if not a.ev("OWN.bz||0") and a.ev("!document.querySelector('.owR').hidden"): break
    return a.ev("document.querySelector('.owR').innerText.replace(/\\n+/g,' ')")
t=run("document.querySelector('[data-ow=me]').click()"); ok('這一包有記號',t.startswith('找到你的記號'),t); a.shot('own2')
for f in sys.argv[2:]: print('  ',f.split('/')[-1],'→',run("document.querySelector('[data-ow=f]').click()",f))
a.ev("(()=>{const q=document.querySelector('[data-ow=q]');q.value='2026/12/25 王先生要求證明';document.querySelector('[data-ow=go]').click()})()"); a.wait(600); c=a.ev("document.querySelector('.owP textarea').value"); ok('簽出一段文字',c.startswith('BDPROOF1.')); a.shot('own3')
ok('舊分頁還能用',a.ev("(()=>{document.querySelector('[data-t=ban]').click();return !!document.querySelector('.lbI')&&!document.querySelector('.owB')})()"))
S=subprocess.Popen([sys.executable,'-m','http.server','8799','-d','/home/claude/bd18'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    a.wait(900); p=a.c.new_page(); p.goto('http://127.0.0.1:8799/proof.html'); p.wait_for_timeout(1200); ok('公開頁聲明正確','✓' in p.inner_text('#r0')); p.fill('#t',c); p.click('#b'); p.wait_for_timeout(400); ok('公開頁核對簽名','✓' in p.inner_text('#r1'),p.inner_text('#r1')); p.screenshot(path='/tmp/s_own4.png',full_page=True)
    m=c.split('.'); p.fill('#t',m[0]+'.'+m[1][:-6]+('AAAAAA' if m[1][-6:]!='AAAAAA' else 'BBBBBB')+'.'+m[2]); p.click('#b'); p.wait_for_timeout(400); ok('改過的會被抓到','✗' in p.inner_text('#r1') or '不完整' in p.inner_text('#r1'))
finally: S.terminate()
print([e for e in a.err if 'GL Driver' not in e][:3]); print('通過',sum(R),'/',len(R)); a.close()
