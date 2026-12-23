"""把每一頁、每個面板拍下來，排成總表檢查風格是否一致。audit.py [名稱,…] → /tmp/au_*.png、/tmp/s_au1.jpg…"""
import sys; from h import App; from PIL import Image,ImageDraw
X="sheets.slice().forEach(x=>x===MO.me||x.close());"
REC="""DB.recs=['go','xq','wz','chess','go'].map((g,i)=>{const s=St.make(g);return {id:'r'+i,g,t:Date.now()-i*9e6,s:{...s,mv:Array(30+i*7).fill('x')},r:{w:i%2},me:0,lv:2+i%3,net:i==2}});DB.ptr=[['te',600],['te',-1050],['te',-250],['b2',120],['dk',0],['s7',30],['om',0]].map(([k,d],i)=>({id:'p'+i,k,t:Date.now()-i*47e5,n:21+i*3,net:i==4?1:0,lv:2,w:d>0?0:1,d,fav:i==1,sc:i==0?86:null,nm:['小宇','金爺','月牙','椒椒']}));await IDB.put('kv','mo:recs',[{id:'1',at:Date.now()-3e6,map:'tw',t:'🇹🇼 台灣・小滿、金爺、月牙、椒椒',w:'20 圈跑完',pl:0,as:512300,lap:20,g0:'{}',dec:Array(88).fill(1)},{id:'2',at:Date.now()-9e7,map:'jp',t:'🇯🇵 日本・小滿、金爺、月牙、椒椒',w:'只剩一人',pl:2,as:188400,lap:15,g0:'{}',dec:Array(51).fill(1)}]);"""
LB="window.P0=(n,c,k,nn,m,st)=>({n,c,at:1,seen:Date.now()+1e7,iv:3e5,rm:k&&{c:'1K7QMX',k,n:nn,m,s:1,st}});S.lbOk=1;S.nick='小宇';LB.live=()=>true;LB.up=async()=>{};await LB.load();LB.P={A:P0('阿明','man','b2',2,4,0),B:P0('小美','pri','mj',3,4,0)};const t=Date.now();LB.H=[['A','阿明','man','大家好，有人要玩嗎？'],['B','小美','pri','等我一下']].map((x,i)=>({id:i,u:x[0],n:x[1],c:x[2],x:x[3],at:t-6e4*(9-i)}));LB.me='72BUTDLNYYSH';LB.D.F={A:{n:'阿明',c:'man',st:'ok'},E:{n:'小明',c:'jun',st:'in'}};LB.D.un={A:2};"
L=[('home',"showTab('Home')",900,1),('menu',"menu('go')",600),('switch',"document.querySelector('[data-sw-game]').click()",600),('look',"lookSheet()",600),('wel',"typeof welcome==='function'&&welcome()",600),
('rec',"REC.sheet()",700),('rec1',"document.querySelector('.sheet [data-k=te],.sheet [data-f=te]').click()",500,2),('rp',"REC.load=async()=>({k:'te',r:{w:0},F:[]});RP.menu('p0')",600),('morec',"MO.recs()",600),('recg',"setGame('go');recSheet()",600),
('rv',"RV.open({k:'te',rv:{sc:85,L:[{f:3,g:0,me:'跟注 200',best:'棄牌',why:'勝率只有 12%，跟注要 30% 才划算',w:[12,30]},{f:9,g:1,me:'過牌',best:'下注 400',why:'有大牌要讓對手付錢',w:[60,72]},{f:12,g:2,me:'棄牌',best:'跟注',why:'',w:[40,44]}]},F:[],r:{w:0}})",800),('learn',"setGame('go');showTab('Learn')",900,1),('lesson',"LN.open(LES.go[0].id)",800),('les2',"document.querySelector('.sheet .shBody').scrollTop=1400",500,2),('jo',"[...document.querySelectorAll('#lnTools button')].find(x=>/定石/.test(x.textContent)).click()",900),('quiz',"[...document.querySelectorAll('#lnTools button')][1]?.click()",900),
('play',"showTab('Play')",900),('setup',"PL.setup()",600),('mjplay',"setGame('mj');showTab('Play')",900),('mjset',"MjUI.setup()",700),('drop',"setGame('go');dropSheet()",600),
('ana',"setGame('go');showTab('Ana')",900),('paste',"AN.paste()",600),('edit',"Edit.open('go',null,{title:'確認盤面',ok:'開始分析',note:'有錯可以點棋盤修改',onOk(){}})",900),('mjana',"setGame('mj');AN.mjLoad({hand:MJ.parse('1123萬456筒789條東東中中白北9筒'),melds:[]})",1500),('mjed',"mjEdit({hand:[1,2,3],melds:[]},{onOk(){}})",700),('tai',"taiSheet()",600),
('pz',"setGame('go');PZ.cur=null;showTab('Pz')",900),('pzed',"[...document.querySelectorAll('#pgPz button')].find(x=>/自製|自己|新增/.test(x.textContent))?.click()",900),('daily',"DLY.open('go')",1500),
('set',"showTab('Set')",900,1),('eng',"engSheet()",900),('ori',"ORI.sheet()",600),('cast',"Cast.pick()",1200),('gd',"GDR.st={acct:'a@b.c',nm:'小宇',last:Date.now(),sz:2e5,dev:'d'};GDR.me()",600),('guideG',"GDR.guide({code:'REG',message:'UNREGISTERED'})",600),('share',"Upd.share()",700),('pwa',"PWA.ua='iPhone';PWA.ios=true;PWA.inapp=false;PWA.go()",700),
('ask',"ask('要結束這一局嗎？\\n不會算輸贏，也不能再接著下。','結束這一局',true)",500),
('lb',LB+"LB.open2('room')",1000),('lbc',"LB.open2('chat')",800),('lbf',"LB.open2('fr')",800),('net',"NET.lobby('b2')",800),('mnet',"MN.lobby({map:'eu',lap:18,bz:38,sh:'star',veh:'car',dice:2,catch:1,lv:2})",900),
('moset',"MO.setup()",1200,1),('morule',"MO.rules()",600),
('ptb',"PT.open('b2',{lv:2})",5000),('ptm',"document.querySelector('.pty [data-x=menu],.pty [data-x=more]').click()",700),('ptrule',"PT.rule('b2')",600),('ptend',"PT.over&&0;0",300),('ptx',"PT.close()",600),
('mob',"MO.start({map:'tw',lap:20,dice:2,np:4,lv:2,catch:1})",7000),('moshop',"MN.quiet=1;MO.g.P[0].cash=60000;MO.shop(MO.g.P[0])",1200),('moinfo',"MO.info(MO.g.P[1])",900),('mocam',"MO.camSet()",700),('moown',"MO.owners()",700),('motile',"MO.tileInfo(MO.g.T.findIndex(x=>x.t==='prop'))",900),('moms',"MO.g.ms=null;MO.msNew();MO.msSheet()",800),('morul',"MO.rules()",700),('moask',"MO.leave()",600),('mox',"MO.close()",500)]
only=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1] else None; SFX=sys.argv[2] if len(sys.argv)>2 else ''
a=App(356,732,scale=1.6); a.ev("S.sound=false;S.voice=false;S.lbOk=1;0"); 
if SFX=='d': a.ev("S.theme='dark';applyTheme();0")
a.ev("async()=>{"+REC+"}"); F=[]
for t in L:
    n,j,w=t[:3]; m=t[3] if len(t)>3 else 0
    if only and n not in only and not (n=='rec' and 'rec1' in only): continue
    try: a.ev("async()=>{"+("" if m==2 else X)+j+"}")
    except Exception as e: print('✗',n,str(e)[:160])
    a.wait(w); a.shot('au_'+n); F.append(('au_'+n,n))
    if m==1:
        for k in range(1,12):
            r=a.ev("k=>{const s=sheets.length?sheets[sheets.length-1].body:document.querySelector('.page.on .pgBody');s.scrollTop=k*560;return s.scrollTop+s.clientHeight>=s.scrollHeight-2}",k); a.wait(350); a.shot(f'au_{n}{k}'); F.append((f'au_{n}{k}',f'{n}{k}'))
            if r: break
print([e[:200] for e in a.err if 'GL Driver' not in e][:6]); a.close()
W=300; H=round(W*732/356); C=6; R=2
for p in range(0,len(F),C*R):
    G=F[p:p+C*R]; c=Image.new('RGB',(C*(W+6),((len(G)+C-1)//C)*(H+6)),'#333')
    for i,(f,n) in enumerate(G):
        im=Image.open(f'/tmp/s_{f}.png').convert('RGB').resize((W,H),Image.LANCZOS); d=ImageDraw.Draw(im); d.rectangle([0,0,60,12],fill=(0,0,0)); d.text((2,0),n,fill=(255,255,0)); c.paste(im,(i%C*(W+6),i//C*(H+6)))
    c.save(f'/tmp/s_au{p//(C*R)+1}{SFX}.jpg',quality=86)
print(len(F),'張')
