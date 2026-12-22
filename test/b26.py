"""禁止重複走（實戰、牌桌）、跳棋回到歡樂牌桌、舊的跳棋紀錄不會出錯、引擎清單"""
import sys; from h import App
F=[]
def ok(n,c,x=''): print(('✓ ' if c else '✗ ')+n,x if not c else ''); c or F.append(n)
a=App(412,892,scale=1); X=lambda: a.ev("sheets.slice().reverse().forEach(x=>x.close())")
ok('跳棋在歡樂牌桌、不在棋類區',a.ev("!GAMES.cc&&!!document.querySelector('[data-pty=cc]')&&!document.querySelector('[data-game=cc]')"))
r=a.ev("[...document.querySelectorAll('#homeBody .gmA')].map(x=>x.offsetHeight)"); ok('圖片區塊一樣高',len(set(r))==1,r)
for g,A in (('xq',['h0g2','h9g7','g2h0','g7h9']),('chess',['g1f3','g8f6','f3g1','f6g8'])):
    a.ev(f"setGame('{g}');showTab('Play')"); X(); a.ev(f"PL.start(PL.fresh('{g}',{{init:{{}},lv:2,me:2}}))"); a.wait(300)
    for m in A: a.ev(f"PL.user('{m}')"); a.wait(120)
    a.ev(f"PL.user('{A[0]}')"); a.wait(200); ok(g+' 重複的一步被擋下來',a.ev("PL.cur().s.i")==4); ok(g+' 有說明',a.ev("document.body.innerText.includes('不能連續兩次')"))
    a.ev("S.noRep=false;PL.user('%s')"%A[0]); a.wait(200); ok(g+' 關掉設定就可以走',a.ev("PL.cur().s.i")==5); a.ev("S.noRep=true")
a.ev("setGame('dk');PL.start(Object.assign(PL.fresh('dk',{init:{fen:'K3/4/4/4/4/4/4/3r w 0 std 0 R - 1'},lv:3,me:3}),{lv2:3,tm:1,rs:0}))"); a.wait(22000); r=a.ev("(()=>{const s=PL.cur().s,C={};let m=0;for(let i=0;i<s.i;i++){const k=REP.key('dk',St.pos(s,i).fen())+s.mv[i];C[k]=(C[k]||0)+1;m=Math.max(m,C[k])}return[s.i,m]})()"); ok('暗棋 AI 對打不會一直重複',r[0]>6 and r[1]<=2,r); a.ev("PL.cur().stop=1;PL.tok++")
a.ev("DB.recs.unshift({id:'old',g:'cc',t:Date.now(),s:{g:'cc',init:{fen:''},mv:[],i:0},lv:1,me:0});REC.sheet()"); a.wait(400); ok('舊的跳棋棋譜不會讓紀錄打不開',a.ev("document.querySelector('.sheet').innerText.includes('對局紀錄')")); X()
a.ev("S.game='cc';showTab('Set')"); a.wait(300); a.ev("setGame('go');engSheet('wz')"); a.wait(400); t=a.ev("document.querySelector('.sheet').innerText"); ok('五子棋可以選 Rapfi','Rapfi' in t); a.shot('eng'); a.ev("document.querySelector('.sheet [data-g=ot]').click()"); a.wait(200); ok('黑白棋可以選 Edax','Edax' in a.ev("document.querySelector('.sheet').innerText")); X()
a.ev("PT.open('cc',{o:PT.optDef('cc')})"); a.wait(1500); ok('跳棋牌桌打得開',a.ev("!!PT.el&&PT.k==='cc'"))
E2=[e for e in a.err if 'GL Driver' not in e]; print('錯誤',E2); print('失敗',F); a.close(); sys.exit(bool(F or E2))
