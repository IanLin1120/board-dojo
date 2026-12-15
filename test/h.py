import functools,threading,http.server,sys,json
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
def serve(d='/home/claude/bd/web/dist',port=0):
    s=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(Q,directory=d)); threading.Thread(target=s.serve_forever,daemon=True).start(); return s.server_address[1]
NB='''window.__vib=0;window.NB={vibrate2(){window.__vib++},vibrate(){},version(){return "1.0.0"},setBars(){},copy(t){window.__cp=t},paste(){return ""},openUrl(u){window.__url=u},share(){},shareFiles(){return "app"},canInstall(){return true},installApk(u){window.__apk=u},saveBegin(){return false}};'''
class App:
    def __init__(s,w=412,h=892,nb=True,seed=None):
        s.p=sync_playwright().start(); s.b=s.p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        s.c=s.b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,locale='zh-TW',timezone_id='Asia/Taipei'); s.err=[]
        s.c.add_init_script((NB if nb else '')+"try{if(!localStorage.x){localStorage.x=1}}catch(e){}")
        s.pg=s.c.new_page(); s.pg.on('pageerror',lambda e:s.err.append('PE '+str(e)[:300])); s.pg.on('console',lambda m:s.err.append('CE '+m.text[:300]) if m.type=='error' and 'ERR_' not in m.text and 'Failed to load' not in m.text else None)
        s.c.route('https://ianlin1120.github.io/**',lambda r:r.abort())
        s.port=serve(); s.pg.goto(f'http://127.0.0.1:{s.port}/index.html'); s.pg.wait_for_function('window.__ready')
    def ev(s,x): return s.pg.evaluate(x)
    def w(s,ms): s.pg.wait_for_timeout(ms)
    def shot(s,n): s.pg.screenshot(path=f'/tmp/{n}.png')
    def click(s,q,**k): s.pg.locator(q).first.click(timeout=5000,**k)
    def until(s,x,t=30000): s.pg.wait_for_function(x,timeout=t)
def sheet(names,out,w=360):
    from PIL import Image
    I=[Image.open(f'/tmp/{n}.png').convert('RGB') for n in names]; I=[i.resize((w,int(i.height*w/i.width))) for i in I]; o=Image.new('RGB',((w+8)*len(I),max(i.height for i in I)),'#888')
    for k,i in enumerate(I): o.paste(i,(k*(w+8),0))
    o.save(out)
