"""排版檢查：每個畫面找出 文字超出按鈕、按鈕重疊、按鈕太近、超出畫面、同一列高度不一致"""
import sys; sys.path.insert(0,'/home/claude/board-dojo/test')
from h import *
JS='''()=>{const out=[],vw=innerWidth,vis=e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);if(r.width<2||r.height<2||c.visibility==='hidden'||c.display==='none')return null;for(let p=e.parentElement;p;p=p.parentElement){const o=getComputedStyle(p);if(o.overflowY==='auto'||o.overflowY==='scroll'||p.classList.contains('shBody')||p.classList.contains('pgBody')){const q=p.getBoundingClientRect();if(r.bottom>q.bottom+1||r.top<q.top-1)return null}}return r};const root=sheets.length?sheets[sheets.length-1].el:document.querySelector('#app');const nm=e=>(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\\s+/).join('.'):e.tagName)+' "'+(e.textContent||'').trim().slice(0,22)+'"';
const inScroll=e=>{for(let p=e.parentElement;p;p=p.parentElement){const o=getComputedStyle(p).overflowX;if((o==='auto'||o==='scroll')&&p.scrollWidth>p.clientWidth+2&&!p.classList.contains('pgBody')&&!p.classList.contains('shBody'))return true}return false};
const B=[...root.querySelectorAll('button,.btn,.chip,.tag,input:not([type=range]),select')].map(e=>[e,vis(e)]).filter(x=>x[1]&&!x[0].closest('#tabbar')&&!x[0].matches('.pc,.xc'));
for(const [e,r] of B){const sc=inScroll(e);if(e.tagName!=='INPUT'&&e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).overflow!=='visible')out.push('文字裁切 '+nm(e));
 if(!sc&&(r.right>vw+1||r.left<-1))out.push('超出畫面 '+nm(e)+' '+Math.round(r.left)+'~'+Math.round(r.right));
 /* 內文範圍超出按鈕 */const rg=document.createRange();rg.selectNodeContents(e);const q=rg.getBoundingClientRect();if(e.tagName!=='INPUT'&&q.width&&(q.left<r.left-1.5||q.right>r.right+1.5||q.top<r.top-2||q.bottom>r.bottom+2)&&!e.querySelector('canvas')&&!e.closest('.pgD'))out.push('內容超出按鈕 '+nm(e)+` ${Math.round(q.left-r.left)},${Math.round(r.right-q.right)},${Math.round(q.top-r.top)},${Math.round(r.bottom-q.bottom)}`);
 if(e.tagName==='BUTTON'&&Math.min(r.width,r.height)<26&&!e.matches('.lk,.mvs button,.pvS,.mt'))out.push('太小不好按 '+nm(e)+` ${Math.round(r.width)}x${Math.round(r.height)}`);}
for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++){const [a,x]=B[i],[b,y]=B[j];if(a.contains(b)||b.contains(a))continue;const ox=Math.min(x.right,y.right)-Math.max(x.left,y.left),oy=Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top);if(a.closest('.seg')&&a.parentNode===b.parentNode||a.closest('.mjH,.pkR'))continue;if(ox>1.5&&oy>1.5){const fx=e=>{for(let p=e;p;p=p.parentElement)if(getComputedStyle(p).position==='fixed')return true;return false};if(!fx(a)&&!fx(b)||sheets.length)out.push('重疊 '+nm(a)+' × '+nm(b));}else if(oy>6&&ox<0&&ox>-3.5||ox>6&&oy<0&&oy>-3.5)out.push('太近 '+nm(a)+' ↔ '+nm(b)+' '+(-Math.max(ox,oy)).toFixed(1)+'px');
 else if(a.parentNode===b.parentNode&&Math.abs(x.top-y.top)<3&&ox<0&&ox>-30&&Math.abs(x.height-y.height)>3&&a.matches('button')&&b.matches('button'))out.push('同列高度不同 '+nm(a)+' '+Math.round(x.height)+' / '+nm(b)+' '+Math.round(y.height));}
/* 文字被省略 */root.querySelectorAll('b,small,span,h1,.sub,.h3,td').forEach(e=>{const r=vis(e);if(!r||inScroll(e))return;if(e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).overflow==='hidden'&&!e.querySelector('canvas,svg,i'))out.push('文字被切 '+nm(e));if(e.children.length===0&&(r.right>vw+1))out.push('文字超出畫面 '+nm(e));});
if(document.documentElement.scrollWidth>vw+1)out.push('整頁可左右捲動 '+document.documentElement.scrollWidth);return [...new Set(out)]}'''
X="sheets.slice().forEach(x=>x.close());"
async_=lambda b:'async()=>{'+X+b+'}'
PZOPEN="const p=PZ.all(S.game).find(x=>%s);PZ.open(p);"
ST=[('首頁',"showTab('Home')",200),('設定',"showTab('Set')",200),('歡迎',"showTab('Home');welcome()",400),('換棋',"setGame('go');showTab('Ana');$('#pgAna [data-sw-game]').click()",400),('引擎',"engSheet('go')",300),('引擎象',"engSheet('xq')",300),('引擎西',"engSheet('chess')",300),('名稱圖示',"lookSheet()",300),('大廳',"NET.lobby('go')",300),('每日',"DLY.open('go')",600),('落子方式',"dropSheet()",300)]
for g in ('go','xq','chess','mj'):
    ST+=[(g+'選單',f"setGame('{g}');menu('{g}')",300),(g+'教學',f"setGame('{g}');showTab('Learn')",250),(g+'課程',f"setGame('{g}');showTab('Learn');const b=$('#lnBody [data-l],#lnBody .pl,#lnBody .nxt');b&&b.click()",500),(g+'實戰空',f"setGame('{g}');showTab('Play')",250),(g+'新局',f"setGame('{g}');showTab('Play');{'MjUI' if g=='mj' else 'PL'}.setup()",350),(g+'分析空',f"setGame('{g}');AN.st['{g}']=null;showTab('Ana')",250),(g+'殘局',f"setGame('{g}');PZ.cur=null;showTab('Pz')",400),(g+'解題',f"setGame('{g}');PZ.cur=null;showTab('Pz');PZ.open(PZ.all('{g}')[0])",400),(g+'解題解說',f"PZ.ai()",2600)]
    if g!='mj': ST+=[(g+'實戰',f"setGame('{g}');const s=St.make('{g}',{{n:19}});PL.start(Object.assign(PL.fresh('{g}',{{init:{{n:19}},me:2}}),{{rec:true}}));PL.user('{dict(go='Q16',xq='h2e2',chess='e2e4')[g]}')",3800),(g+'實戰更多',"PL.more()",350),(g+'分析',f"AN.demo();AN.go(6)",3800),(g+'變化圖',"const q=AN.cur();varSheet(St.clone(q.s),q.an[q.s.i].list[0].pv,'變化圖')",500),(g+'自製',f"PZ.edit({{g:'{g}'}})",400)]
    else: ST+=[('mj牌局',"setGame('mj');showTab('Play');MjUI.lv=2;const g=MjGame({base:3,per:1,seed:5});g.dealer=0;g.deal();MjUI.g=g;MjUI.rec=true;MjUI.hist=[];MjUI.run();",1500),('mj台數',"taiSheet()",350),('mj分析',"AN.mjLoad({hand:MJ.parse('1123萬456筒789條東東中中白北9筒'),melds:[]})",500)]
ST+=[('定石',"setGame('go');showTab('Learn');const b=[...document.querySelectorAll('#lnTools button')].find(x=>/定石/.test(x.textContent));b&&b.click()",500)]+[(f'說明書{i}',f"guide({i})",500) for i in range(11)]
ST+=[('選角色','Cast.pick()',300)]
PG={'b2':'PT.g.turn=0;PT.g.first=false;PT.g.last=[16,17];PT.g.by=3;PT.sel=[PT.g.hands[0][0]];PT.said={3:"同花順"};PT.msg="💡 建議先過：出了會拆掉好牌，留著更有用";','s7':'PT.g.turn=0;','bj':'PT.g=BJ.make(Math.random,[200,100,100,100]);PT.g.turn=0;PT.g.st=["","bust","five","bj"];PT.msg="💡 建議<b>要牌</b>。莊家明牌 10 很強，多半會拿到 17 點以上。";','om':'PT.g.turn=0;PT.g.lose=-1;','lb':'PT.g.hands[0]=Array.from({length:29},(_,i)=>i);PT.g.turn=0;PT.rk=3;PT.sel=[0,1,2];','xm':'XM.draw(PT.g);PT.g.turn=0;PT.g.meld=[[0,1,2],[3,4,5],[13,13,13],null];PT.g.hands[0]=[0,7];PT.msg="💡 打「將」就聽牌：聽 帥、將，還剩 2 顆";'}
for k,j in PG.items(): ST+=[('桌 '+k,f"PT.open('{k}');sheets.filter(x=>x!==PT.me).slice().forEach(x=>x.close());PT.tok+=9;{j}PT.draw()",350),('桌結算 '+k,f"PT.open('{k}');sheets.filter(x=>x!==PT.me).slice().forEach(x=>x.close());PT.tok+=9;{j}PT.done={{w:0,t:'🏆 你先出完了！',d:[120,-40,-40,-40],sub:'剩牌：金爺 13 張、月牙 12 張、椒椒 11 張'}};PT.draw()",350),('桌規則 '+k,f"PT.k='{k}';PT.rule()",300)]
if __name__=='__main__':
    tot={}; FLAT='flat' in sys.argv; ONLY=[x[5:] for x in sys.argv if x.startswith('only=')]; sys.argv=[x for x in sys.argv if x!='flat' and not x.startswith('only=')]
    if ONLY: ST=[x for x in ST if any(o in x[0] for o in ONLY[0].split(','))]
    for w,h,sc in (eval(sys.argv[1]) if len(sys.argv)>1 else ((320,640,100),(360,780,100),(412,892,100),(360,780,125))):
        a=App(w,h,eng=True,files=False,scale=1); a.ev(f"S.scale={sc};applyTheme();S.t3d={'false' if FLAT else 'true'}"); (None if FLAT else a.ev('async()=>{const Z=await T3.init();Z.r.render=()=>{}}'))
        for n,j,t in ST:
            try: a.ev(async_(j)); a.wait(t); L=a.ev(JS)
            except Exception as e: L=['!! '+str(e)[:200]]
            for x in L: tot.setdefault(x.split(' "')[0]+'|'+x[:110],[]).append(f'{w}/{sc} {n}')
        print(w,sc,'錯誤',[x for x in a.err if 'GL Driver' not in x][:5]); a.close()
    print(len(tot))
    for k,v in sorted(tot.items(),key=lambda t:-len(t[1])): print(len(v),k.split('|',1)[1],'@',v[0],v[-1] if len(v)>1 else '')
