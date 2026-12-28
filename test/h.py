"""測試用外殼：用 Chrome 開網頁版，並模擬手機端的 NB 介面；eng=True 時把引擎指令接到電腦上真正的引擎"""
import functools, threading, http.server, json, os, subprocess, time
from playwright.sync_api import sync_playwright
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); ENG = os.environ.get('ENG', '/home/claude/eng')
BIN = {'libstockfish_armv8.so': ENG + '/sf/src/stockfish', 'libpikafish_armv8.so': ENG + '/pf/src/pikafish', 'libfairy.so': ENG + '/fs/src/stockfish', 'libkatago.so': ENG + '/kgb/katago'}
M = ENG + '/kg/cpp/tests/models/'; NET = {'kata-b10.bin.gz': M + 'g170e-b10c128-s1141046784-d204142634.bin.gz', 'kata-b6.bin.gz': M + 'g170-b6c96-s175395328-d26788732.bin.gz', 'pikafish.nnue': ENG + '/nets/pikafish.nnue', 'nn-1c0000000000.nnue': ENG + '/nets/nn-1c0000000000.nnue', 'nn-37f18f62d772.nnue': ENG + '/nets/nn-37f18f62d772.nnue'}
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
def serve(d=None, port=0):
    s = http.server.ThreadingHTTPServer(('127.0.0.1', port), functools.partial(Q, directory=d or os.environ.get('DIST') or ROOT + '/web/dist')); threading.Thread(target=s.serve_forever, daemon=True).start(); return s.server_address[1]
NB = '''window.__vib=0;window.NB={vibrate2(){window.__vib++},vibrate(){},version(){return "1.1.0"},setBars(){},copy(t){window.__cp=t},paste(){return ""},openUrl(u){window.__url=u},share(t){window.__sh=t},shareFiles(){return "app"},canInstall(){return true},installApk(u){window.__apk=u},saveBegin(){return false},say(t){(window.__say=window.__say||[]).push(t)},setLook(a,b){window.__look=[a,b];return true}};'''
EB = '''Object.assign(NB,{engInfo(){return JSON.stringify(__EI)},engStart(i,l,a){__ES(i,l,a);return ""},engSend(i,s){__EW(i,s);return true},engStop(i){__EK(i)},engPath(n){return __NET[n]||n},engWrite(){return true},engGet(n,s,z){let d=0;const t=setInterval(()=>{d+=z/6;if(d>=z){clearInterval(t);__EI.files[n]=z;window.NE&&NE.prog(n,z,z,"")}else window.NE&&NE.prog(n,d,z,null)},120);return true},engCancel(n){window.NE&&NE.prog(n,0,1,"已取消")},engDel(n){delete __EI.files[n]}});'''
class App:
    def __init__(s, w=412, h=892, nb=True, eng=False, files=True, init='', p=None, url=None, scale=2, args=()):
        s.own = p is None; s.p = p or sync_playwright().start(); s.b = s.p.chromium.launch(executable_path='/usr/bin/google-chrome', args=list(args)+['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        s.c = s.b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=scale, has_touch=True, locale='zh-TW', timezone_id='Asia/Taipei'); s.err = []; s.pr = {}; js = NB if nb else ''
        if eng:
            for n, f in (('__ES', s.es), ('__EW', s.ew), ('__EK', s.ek), ('__EP', s.ep)): s.c.expose_function(n, f)
            js += f'window.__NET={json.dumps(NET)};window.__EI={json.dumps({"libs": {k: 1 for k in BIN}, "files": {k: os.path.getsize(v) for k, v in NET.items()} if files else {}, "dp": False, "cores": 4})};' + EB
        s.c.add_init_script(js + init + ('' if not os.environ.get('NODRAW') else ''';setInterval(()=>{const r=window.MO&&MO.Z&&(MO.Z.r||MO.Z.R);if(r&&r.render&&!r.__off){r.__off=1;r.render=()=>{}}},200);''')); s.pg = s.c.new_page(); s.pg.on('pageerror', lambda e: s.err.append('PE ' + str(e)[:200] + ' @ ' + (e.stack or '')[:260])); s.pg.on('console', lambda m: s.err.append('C ' + m.text[:300]) if m.type in ('error', 'warning') and 'ERR_' not in m.text and 'Failed to load' not in m.text else None)
        s.c.route('https://ianlin1120.github.io/**', lambda r: r.abort()); s.port = serve(); s.pg.goto(url or f'http://127.0.0.1:{s.port}/index.html'); s.pg.wait_for_function('window.__ready===true')
        if eng: s.pg.evaluate('''setInterval(async()=>{const L=await __EP();for(const [i,l,x] of L){if(l.length)window.NE&&NE.on(i,l);if(x)window.NE&&NE.exit(i,0)}},40)''')
        if not url: s.pg.evaluate("S.onboard=true;if(typeof TUT!=='undefined'&&!window.__tut)S.tb7=Object.fromEntries(Object.keys(TUT.D).map(k=>[k,1]));sheets.slice().forEach(x=>x.close())"); s.wait(350)
    def es(s, i, l, a):
        s.ek(i); A = json.loads(a); A = [(ENG + '/k2.cfg' if x == '@kata.cfg' else NET[x[1:]] if x.startswith('@') else x) for x in A]; open(ENG + '/k2.cfg', 'w').write(open(ENG + '/k.cfg').read()); p = subprocess.Popen([BIN[l]] + A, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, bufsize=1); q = []; s.pr[i] = (p, q); threading.Thread(target=lambda: [q.append(x.rstrip('\n')) for x in p.stdout], daemon=True).start()
    def ew(s, i, l):
        if i in s.pr:
            try: s.pr[i][0].stdin.write(l + '\n'); s.pr[i][0].stdin.flush()
            except Exception: pass
    def ek(s, i):
        if i in s.pr: s.pr.pop(i)[0].kill()
    def ep(s):
        o = []
        for i, (p, q) in list(s.pr.items()):
            n = len(q); L = q[:n]; del q[:n]
            if L: o.append([i, L, False])
        return o
    def ev(s, j, *a): return s.pg.evaluate(j, *a)
    def wait(s, ms): s.pg.wait_for_timeout(ms)
    def tap(s, q): s.pg.locator(q).first.click()
    def shot(s, n): s.pg.screenshot(path=f'/tmp/s_{n}.png')
    def close(s):
        for i in list(s.pr): s.ek(i)
        s.b.close()
        if s.own: s.p.stop()
