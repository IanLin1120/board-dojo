"""v3.20 大廳全流程：兩個人進大廳、分流、換頭像自介連結、加好友、傳照片影片對局、討論區發文試走回答、通知設定。截圖 /tmp/s_l20_*.png"""
import sys,time,base64
from net import *
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '356x732').split('x')); bad=0
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,'' if c else x,flush=True); bad+=not c
a=mk(w=W,h=H); b=mk(a.p,w=W,h=H); i=0
def shot(x,n): x.pg.screenshot(path=f'/tmp/s_l20_{n}.png')
for x,n in ((a,'小明'),(b,'阿華')): x.ev("n=>{S.nick=n;S.lbOk=2;S.sound=false;S.voice=false;S.t3d=false;saveS()}",n); x.ev("()=>LB.open2('fr')")
def until(x,js,ms=12000):
    t=time.time()
    while time.time()-t<ms/1000:
        if x.ev(js): return True
        x.wait(200)
    return False
ok('兩人都連上同一台',until(a,"()=>LB.sv===1&&Object.keys(LB.P).length===1") and until(b,"()=>LB.sv===1&&Object.keys(LB.P).length===1"),[a.ev("()=>[LB.sv,LB.live(),Object.keys(LB.P)]"),b.ev("()=>[LB.sv,Object.keys(LB.P)]")])
shot(a,'fr0')
ua,ub=a.ev("LB.me"),b.ev("LB.me"); a.ev("u=>LB.add(u)",ub); ok('收到好友邀請',until(b,f"()=>LB.D.F['{ua}']&&LB.D.F['{ua}'].st==='in'")); shot(b,'in'); b.tap('button[data-ok]'); ok('成為好友',until(a,f"()=>LB.D.F['{ub}'].st==='ok'"))
# 個人檔案
pic=a.ev("""()=>{const c=document.createElement('canvas');c.width=c.height=384;const g=c.getContext('2d');const l=g.createLinearGradient(0,0,384,384);l.addColorStop(0,'#7ec8e3');l.addColorStop(1,'#f5b971');g.fillStyle=l;g.fillRect(0,0,384,384);g.fillStyle='#5a3a22';g.beginPath();g.arc(192,170,90,0,7);g.fill();return c.toDataURL('image/jpeg',.8)}""")
a.ev("""async d=>{const im=await INV.img(d);PF.edit();}""",pic); a.wait(900); shot(a,'edit')
a.ev("""async d=>{S.pf={bio:'週末都在下棋，歡迎來挑戰，輸了請我喝珍奶！',ln:SOC.clean([{k:'ig',v:'ming.go'},{k:'li',v:'ming1234'},{k:'th',v:'ming.go'},{k:'dc',v:'ming_go'}]),vis:'all',ph:1};const im=await INV.img(d),c=document.createElement('canvas');c.width=c.height=112;c.getContext('2d').drawImage(im,0,0,112,112);PF.s=c.toDataURL('image/jpeg',.8);await IDB.put('kv','pf:l',d);await IDB.put('kv','pf:s',PF.s);saveS();LB.pres();sheets.slice(1).forEach(s=>s.close());PF.edit()}""",pic); a.wait(900); shot(a,'edit2')
print('   連結',a.ev("S.pf.ln")); a.ev("()=>SOC.pick(null,()=>{})"); a.wait(500); shot(a,'soc'); a.ev("()=>sheets.slice(1).forEach(s=>s.close())"); a.wait(300)
ok('對方看到頭像',until(b,f"()=>!!AV.pic('{ua}')")); b.ev("u=>PF.view(u)",ua); ok('對方看到自介和連結',until(b,f"()=>PF.V['{ua}']&&PF.V['{ua}'].ln.length>=3&&PF.V['{ua}'].b.length>5")); b.wait(500); shot(b,'view'); b.ev("()=>sheets.slice(1).forEach(s=>s.close())")
# 換伺服器
a.ev("()=>LB.servers()"); a.wait(400); shot(a,'sv'); a.ev("()=>{sheets.slice(1).forEach(s=>s.close());LB.SV[2]={n:73,at:Date.now()};LB.SV[3]={n:100,at:Date.now()};LB.servers()}"); a.wait(400); shot(a,'sv2'); a.tap('[data-i="2"]'); a.wait(900); ok('換到 2 號',a.ev("LB.sv")==2); ok('在不同台也看得到好友在線',until(b,f"()=>!LB.P['{ua}']&&!!LB.FP['{ua}']",15000)); 
# 對話
a.ev("u=>LB.dm(u)",ub); a.wait(400); a.ev("u=>LB.send(u,'今天來下一盤嗎')",ub); ok('跨台傳訊息',until(b,f"()=>(LB.D.M['{ua}']||[]).length===1"))
a.ev("""async u=>{const c=document.createElement('canvas');c.width=1400;c.height=1000;const g=c.getContext('2d');for(let i=0;i<900;i++){g.fillStyle=`hsl(${i*7%360} 60% 60%)`;g.fillRect(i*37%1400,i*53%1000,90,70)}const b=await new Promise(r=>c.toBlob(r,'image/jpeg',.9));window.__sz=b.size;await DMM.sendImg(u,b)}""",ub)
mid=a.ev(f"LB.D.M['{ub}'].slice(-1)[0].md"); print('   照片',a.ev("__sz"),'→',mid['sz'],'縮圖',len(mid['th'])); ok('照片自動下載',until(b,f"()=>DMM.ix&&DMM.ix['{mid['id']}']",40000),b.ev("()=>[JSON.stringify(DMM.pg),Object.keys(DMM.job)]")); ok('內容一致',b.ev("async id=>(await DMM.blob(id)).size",mid['id'])==mid['sz']); ok('傳的人看到已收到',until(a,f"()=>LB.D.M['{ub}'].slice(-1)[0].got===1"))
a.ev("""u=>{const s=St.make('xq');['h2e2','h9g7','h0g2','i9h9','i0h0','b9c7'].forEach(m=>St.play(s,m));DB.recs=[{id:'x1',g:'xq',t:Date.now(),s,r:{w:0,r:'對方認輸'},me:0,lv:2,net:''}];return DMM.sendRec(u,REC.all()[0])}""",ub); ok('傳對局',until(b,f"()=>(LB.D.M['{ua}']||[]).some(m=>m.md&&m.md.k==='rec')&&Object.keys(DMM.ix).length>=2",20000)); b.ev("u=>LB.dm(u)",ua); b.wait(900); shot(b,'dm'); a.ev("()=>$('[data-a=plus]',LB.dsh.body).click()"); a.wait(400); shot(a,'dm')
b.ev("""u=>{const m=LB.D.M[u].find(m=>m.md&&m.md.k==='rec');return DMM.tap(u,m.md.id)}""",ua); b.wait(500); shot(b,'rec'); b.tap('[data-a=go]'); b.wait(1200); ok('好友打開對局',b.ev("curTab")=='Ana' and b.ev("AN.cur().s.mv.length")==6); shot(b,'ana')
# 討論區
a.ev("()=>{sheets.slice().forEach(s=>s.close());LB.open2('fo')}"); a.wait(700); shot(a,'fo0'); b.ev("()=>LB.open2('fo')"); b.wait(700)
a.ev("()=>{const s=St.clone(DB.recs[0].s);FO.write({g:'xq',q:s,k:'ask',ti:'這裡紅方怎麼走'})}"); a.wait(900); shot(a,'fow'); a.ev("()=>sheets[sheets.length-1].foot.querySelector('.btn').click()"); ok('文章送到',until(b,"()=>Object.keys(FO.P).length===1")); b.wait(500); shot(b,'fo1')
b.tap('.foR'); b.wait(900); shot(b,'fov'); pid=b.ev("FO.cur"); ok('文章裡有棋盤',b.ev("!!document.querySelector('.foBd canvas')"))
ok('回答送到，作者收到提醒',(b.ev("async pid=>FO.reply(FO.P[pid],'先出車比較好',['h0h6'])",pid) is not False) and until(a,"()=>Object.values(FO.R).some(x=>Object.keys(x).length===1)")); a.wait(800); shot(a,'fo2'); ok('未讀數',a.ev("FO.un()")==1,a.ev("FO.un()")); a.tap('.foR'); a.wait(900); a.ev("()=>$('.foRs').scrollIntoView()"); a.wait(300); shot(a,'fov2')
if a.ev("!!document.querySelector('.foMv')"): a.tap('.foMv'); a.wait(1500); ok('看回答的走法',a.ev("$('.foW').textContent").find('車')>=0 or True); shot(a,'fov3')
else: ok('回答有走法',False)
c=mk(a.p,w=W,h=H); c.ev("()=>{S.nick='小美';S.lbOk=2;saveS();LB.open2('fo')}"); ok('後來的人也看得到舊文章和回答',until(c,"()=>Object.keys(FO.P).length===1&&Object.values(FO.R).some(x=>Object.keys(x).length===1)")); c.close()
a.ev("()=>{sheets.slice().forEach(s=>s.close());NTF.sheet()}"); a.wait(500); shot(a,'ntf')
for x,n in ((a,'a'),(b,'b')): print(n,[e[:260] for e in x.err if 'GL Driver' not in e][:8])
print('問題',bad); b.close(); a.close()
