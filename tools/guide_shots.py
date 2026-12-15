"""從 App 實際畫面擷取說明書圖片，並記下重點位置 → web/guide.json。需要先 python3 web/build.py"""
import sys, os, json, base64, io; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'test'))
from h import *; from PIL import Image
a = App(412, 800, eng=True, scale=1.5); X = "sheets.slice().forEach(x=>x.close());"; out = {}
def go(j, t=700): a.ev('async()=>{' + X + j + '}'); a.wait(t)
def cap(n, sel, pad=4):
    r = a.ev('''([q,p])=>{const r0=sheets.length?sheets[sheets.length-1].el:document;let e=null;for(const s of q){const m=s.match(/^(.*)::(.*)$/);const L=m?[...r0.querySelectorAll(m[1])].filter(x=>x.textContent.includes(m[2])):[...r0.querySelectorAll(s)];e=L.find(x=>x.getBoundingClientRect().width);if(e)break}if(!e)return null;e.scrollIntoView({block:'center'});const b=e.getBoundingClientRect(),W=innerWidth,H=innerHeight;const x=Math.max(2,b.left-p),y=Math.max(2,b.top-p),r=Math.min(W-2,b.right+p),t=Math.min(H-2,b.bottom+p);return [x/W*100,y/H*100,(r-x)/W*100,(t-y)/H*100].map(v=>+v.toFixed(2))}''', [sel if isinstance(sel, list) else [sel], pad]); a.wait(250)
    if not r: print('找不到', n, sel); return
    im = Image.open(io.BytesIO(a.pg.screenshot())).convert('RGB').resize((412, 800), Image.LANCZOS); f = io.BytesIO(); im.save(f, 'WEBP', quality=62, method=6); out[n] = {'s': 'data:image/webp;base64,' + base64.b64encode(f.getvalue()).decode(), 'b': r}
go("showTab('Set')"); cap('set_drop', '[data-seg=drop]'); cap('set_upd', '#updCard'); cap('set_bak', '[data-a=exp]')
go("setGame('go');showTab('Play');PL.setup()"); cap('play_new', '.seg')
go("const q=PL.fresh('go',{init:{n:19},me:0,lv:4});for(const m of 'Q16 D4 Q3 D17 F17 C14'.split(' '))St.play(q.s,m);PL.start(q);", 5200); cap('play', '#plB canvas')
go("PL.cur().rec=true;PL.render()", 4200); cap('play_rec', '[data-p=rec]'); cap('play_why', '.rec.on'); go("$('#pgPlay .pgBody').scrollTop=0"); cap('play_tenuki', '.tk')
go("AN.st.go=null;showTab('Ana')"); cap('ana_home', '.optCard'); go("AN.demo()", 4500); cap('ana_eng', '.egB')
go("showTab('Ana');AN.load(Rec.parse('go','(;SZ[19]KM[7.5];B[pd];W[dp];B[pq];W[dc];B[qk];W[nc];B[pf];W[pb];B[qc];W[kc];B[fq];W[cn];B[jp];W[qn];B[qo];W[pn])'),'示範棋譜');AN.go(9)", 4500); cap('ana', '.navR'); cap('ana_rev', '[data-g=rev]'); go("engSheet('go')", 500); cap('eng', '.egC:nth-of-type(2)' if False else '.egA')
go("setGame('go');PZ.cur=null;showTab('Pz')", 1200); cap('pz_list', '.lvSeg')
go("PZ.open(PZ.all('go').find(p=>p.type==='life'&&p.reg.length>5&&p.first==='kill'&&p.lv===1))", 600); a.ev("(async()=>{const c=PZ.cur;const s=c.s,m=c.p.reg.find(x=>x!==c.p.sol[0]&&St.legal(s,x));await PZ.play(m)})()"); a.wait(2500); cap('pz_bad', '[data-z=cont]')
go("PZ.open(PZ.cur.p);PZ.ai()", 3000); cap('pz_ai', '.varL')
a.wait(9000); go("showTab('Home')"); cap('home_day', '.dyG'); go("DLY.open('go')", 1500); cap('daily', '.pl')
go("NET.lobby('xq')"); cap('net', '[data-a=host]'); go("setGame('xq');const q=PL.fresh('xq',{me:0});for(const m of ['h2e2','h9g7','h0g2'])St.play(q.s,m);q.net={code:'1K7QMX',host:true,peer:'小明'};PL.start(q);NET.q=q;NET.R={code:'1K7QMX',send(){},close(){}};NET.up=true;NET.seen=Date.now()+1e6;NET.peer='小明';PL.render()"); cap('net_play', '.ntR'); a.ev('clearInterval(NET.tm);NET.R=null;NET.q=null')
go("setGame('go');showTab('Learn')"); cap('learn', '#lnBody .nxt'); go("[...document.querySelectorAll('#lnTools button')].find(x=>/定石/.test(x.textContent)).click()"); a.ev("document.querySelectorAll('#lnBody .pl')[1].click()"); a.wait(1500); cap('joseki', '#lnBody canvas')
go("setGame('mj');showTab('Play');MjUI.lv=2;const g=MjGame({base:3,per:1,seed:5});g.dealer=0;g.deal();MjUI.g=g;MjUI.rec=true;MjUI.open=0;MjUI.hist=[];MjUI.run()", 1500); cap('mj', '.rec'); go("AN.mjLoad({hand:MJ.parse('1123萬456筒789條東東中中白北9筒'),melds:[]})"); cap('mj_ana', ['.rec', '.mjH'])
go("lookSheet()"); cap('look', '.lkG')
json.dump(out, open(os.path.join(H, '..', 'web', 'guide.json'), 'w')); print(len(out), sum(len(x['s']) for x in out.values()) // 1024, 'KB', a.err); a.close()
