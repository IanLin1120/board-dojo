"""找出還是黑底或舊按鈕樣式的畫面：每個牌桌、每種視窗都打開，列出「深色底又有字」的面板和樣式不同的按鈕，並拍照。
dark36.py pt [遊戲,…] [寬x高]   牌桌和回放；dark36.py app [名稱,…] 其他頁面 → /tmp/v36/*.jpg"""
import sys,json; from h import App; from PIL import Image; import io
MODE=sys.argv[1]; ONLY=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='all' else None; W,H=map(int,(sys.argv[3] if len(sys.argv)>3 else '412x892').split('x')); SFX=sys.argv[4] if len(sys.argv)>4 else ''
CHK=r"""()=>{const out={},pc=s=>{const m=s.match(/rgba?\(([^)]+)\)/g);if(!m)return[];return m.map(x=>{const p=x.replace(/rgba?\(|\)/g,'').split(/[ ,/]+/).map(Number);return [.3*p[0]+.59*p[1]+.11*p[2],p[3]==null?1:p[3]]})};
const vis=e=>{const r=e.getBoundingClientRect();if(r.width<24||r.height<16||r.bottom<4||r.top>innerHeight-4||r.right<4||r.left>innerWidth-4)return 0;const c=document.elementFromPoint(Math.min(innerWidth-2,Math.max(1,r.left+r.width/2)),Math.min(innerHeight-2,Math.max(1,r.top+r.height/2)));return c&&(e.contains(c)||c.contains(e)||getComputedStyle(e).pointerEvents==='none')};
for(const e of document.querySelectorAll('body *')){if(e.closest('svg,canvas,.pc,.mt,.pcs,.moSay'))continue;const c=getComputedStyle(e);if(c.visibility==='hidden'||+c.opacity<.1||c.display==='none')continue;const L=[...pc(c.backgroundColor).filter(x=>x[1]>.4),...(c.backgroundImage.includes('url(')?[]:pc(c.backgroundImage).filter(x=>x[1]>.4))];if(!L.length||!L.every(x=>x[0]<80))continue;if(!(e.innerText||'').trim()&&!e.querySelector('button'))continue;if(!vis(e))continue;const k=(typeof e.className==='string'&&e.className.trim()?'.'+e.className.trim().split(/\s+/).slice(0,3).join('.'):e.tagName),r=e.getBoundingClientRect();if(!out[k])out[k]=[Math.round(r.width)+'x'+Math.round(r.height),(e.innerText||'').trim().replace(/\s+/g,' ').slice(0,26)]}return out}"""
seen={}
def rec(a,name):
    a.ev('()=>{window.__dr=1;0}'); a.wait(900)
    a.pg.screenshot(path='/tmp/v36/_.png'); Image.open('/tmp/v36/_.png').convert('RGB').save(f'/tmp/v36/{name}{SFX}.jpg',quality=82); a.ev('()=>{window.__dr=0;0}')
    for k,v in a.ev(CHK).items():
        if k not in seen: seen[k]=(name,v); print(f'  [{name}] {k} {v}',flush=True)
a=App(W,H,scale=1,init="(()=>{window.__dr=0;const P=WebGL2RenderingContext.prototype;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced']){const f=P[k];P[k]=function(...x){if(__dr)return f.apply(this,x)}}})()")
if MODE=='pt':
    a.ev("()=>{S.voice=false;S.sound=false;S.nxSec='0';S.nx=0;S.ptSp='fast';S.cast=['man','wu','ala','gin'];S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));saveS();0}")
    for k in ONLY or a.ev("Object.keys(PGS)"):
        try:
            a.ev("k=>{sheets.slice().forEach(x=>x.close());PT.el&&PT.close();PT.open(k,{lv:2});0}",k); a.wait(2500)
            a.ev("()=>{for(let i=0;i<3;i++){const b=[...document.querySelectorAll('.sheet button,.shWrap button')].find(x=>/^(開始|知道了|開始玩)/.test(x.textContent.trim()));b&&b.click()}0}"); a.wait(5000); rec(a,k+'_1play')
            a.ev("document.querySelector('.pty [data-x=more]').click();0"); a.wait(500); rec(a,k+'_2more'); a.ev("document.querySelector('.pty [data-x=more]').click();0"); a.wait(200)
            a.ev("()=>{const b=document.querySelector('.pty [data-x=emo]');b&&b.click();0}"); a.wait(500); rec(a,k+'_3emo'); a.ev("()=>{try{PT.emoTray(false)}catch(e){}0}")
            # 讓電腦代打到結束
            a.ev("()=>{const b=document.querySelector('.pty [data-x=afk]');PT.sp=()=>.03;window.__sl=window.sleep;if(!PT.afk){PT.afk=1;PT.draw&&PT.draw()}0}")
            ok=False
            for i in range(110):
                a.wait(1000)
                if a.ev("!!(PT.done||REC.list().some(x=>x.k===PT.k&&x.t>=PT.t0))"): ok=True; break
            a.ev('()=>{PT.sp=()=>1;0}'); a.wait(2500); rec(a,k+'_4end'); print(' ',k,'打完' if ok else '沒打完')
            a.ev("()=>{HLOG.el||HLOG.open();0}"); a.wait(500); rec(a,k+'_5log')
            a.ev("()=>{const b=document.querySelector('.hlP .hlR');b&&b.click();0}"); a.wait(1200); rec(a,k+'_6log1'); a.ev("()=>{HLOG.close();0}")
            if ok:
                a.ev("()=>{REC.last&&RP.menu(REC.last.id);0}"); a.wait(900); rec(a,k+'_7rpm')
                a.ev("()=>{const b=[...document.querySelectorAll('.shWrap.on button')].find(x=>/回放|從頭/.test(x.textContent));b&&b.click();0}"); a.wait(5000); rec(a,k+'_8rp')
        except Exception as e: print('  ⚠️',k,str(e)[:160])
else:
    src=open('audit.py',encoding='utf-8').read(); g={}; exec(src[src.index('X="sheets'):src.index('only=sys.argv')],g); L=g['L']; X=g['X']; a.ev("()=>{S.voice=false;S.sound=false;0}")
    if g.get('REC'): a.ev("async()=>{"+g['REC']+";0}")
    keep=('rec1','les2','ptm','moshop','moinfo','mocam','moown','motile','moms','morul','moask')
    for it in L:
        n,js,ms=it[:3]
        if ONLY and n not in ONLY: continue
        try:
            if n not in keep: a.ev("async()=>{"+X+";0}")
            a.ev("async()=>{"+js+";0}" if 'await' in js else "()=>{"+js+";0}"); a.wait(ms); rec(a,'z_'+n)
        except Exception as e: print('  ⚠️',n,str(e)[:140])
print('總共',len(seen)); print([e[:160] for e in a.err if 'GL' not in e and 'willRead' not in e][:6]); a.close()
