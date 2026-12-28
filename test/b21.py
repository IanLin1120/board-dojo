"""v1.9.0：報牌優先、繼續對局可結束、每版裝 APK、立體／平面。python3 test/b21.py [voice|ui]"""
import sys,os; sys.path.insert(0,os.path.dirname(__file__)); from h import App
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✓' if v else '✗',n,'' if v else x,flush=True)
SY="""Object.assign(NB,{sayV(){},synth(id,t,v,p,r){const n=24000*(.12+t.length*.19/r)|0,b=new Uint8Array(44+n*2),d=new DataView(b.buffer),w=(o,s)=>[...s].forEach((c,i)=>b[o+i]=c.charCodeAt(0));w(0,'RIFF');d.setUint32(4,36+n*2,true);w(8,'WAVEfmt ');d.setUint32(16,16,true);d.setUint16(20,1,true);d.setUint16(22,1,true);d.setUint32(24,24000,true);d.setUint32(28,48000,true);d.setUint16(32,2,true);d.setUint16(34,16,true);w(36,'data');d.setUint32(40,n*2,true);let s='';b.forEach(x=>s+=String.fromCharCode(x));(window.__z=(window.__z||Promise.resolve()).then(()=>new Promise(r=>setTimeout(()=>{window.Vo&&Vo.wav(id,btoa(s));r()},90))))},ttsVoices(){return JSON.stringify(['cmn-tw-x-ctc-local','cmn-tw-x-ctd-local','cmn-tw-x-cte-local'])},orient(){}});"""
HOOK="""()=>{window.VL=[];window.VE=[];let last=null;const P=Vo.push;Vo.push=(i,k,t,pr)=>{if(pr===2){last={i,k,t:performance.now(),s:0};VL.push(last)}return P(i,k,t,pr)};const S0=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(...a){const o=Vo.now;if(this.buffer&&o&&Vo.cur&&!o._s){o._s=1;const n=performance.now();if(o.pr===2){if(!last||last.k!==o.key||last.i!==o.id){const j=VL.findIndex(x=>x.k===o.key&&!x.s);VE.push('晚了 '+o.key+' 現在是 '+(last&&last.k)+' 同人 '+(j>=0&&last&&VL[j].i===last.i))}else{last.s=n;last.d=n-last.t}}}return S0.apply(this,a)};window.BZ=setInterval(()=>{if(PT.el&&!PT.done){const f=PT.foes();Cast.line(f[Math.random()*f.length|0],['laugh','taunt','mad','cry'][Math.random()*4|0])}},450)}"""
def voice():
    for k in (VG or ('ht','om','lb','n9','dk','b2','mj','xm','bj')):
        a=App(892,412,init=SY,scale=1); a.ev("()=>{for(const k in PGS)(S.ptSeen=S.ptSeen||{})[k]=1;S.sound=true;S.voice=true;S.t3d=false}"); a.ev(HOOK)
        a.ev("k=>{S.ptO={ht:{sp:2}};PT.open(k,{lv:2})}",k); a.wait(700); a.ev("()=>{const b=$('[data-go]');if(b)b.click()}"); a.wait(1200); a.ev("()=>{try{CLK.afk(true)}catch(e){PT.afk=true}}"); a.wait(24000 if k=='ht' else 16000)
        r=a.ev("()=>{clearInterval(BZ);const L=VL.filter(x=>x.s),d=L.map(x=>x.d).sort((a,b)=>a-b);return {n:VL.length,s:L.length,med:d[d.length>>1]|0,p90:d[d.length*.9|0]|0,e:VE}}")
        late=[x for x in r['e'] if '同人 true' not in x]
        ok(f"{k} 報牌 {r['n']} 次、播出 {r['s']}，出牌到出聲 中位 {r['med']}ms、九成內 {r['p90']}ms",r['n']>=3 and not late and r['s']>=r['n']*.85 and r['med']<400,r); ok(k+' 沒有錯誤',not a.err,a.err[:2]); a.close()
def ui():
    a=App(412,892); a.ev("()=>{['go','xq','chess'].forEach(g=>{S.game=g;const q=PL.st[g]=PL.fresh(g,{lv:2});q.s.i=12;q.s.mv=[]});S.game='go';showTab('Home')}"); a.wait(300)
    ok('三局都有結束',a.ev("$$('[data-endg]').length")==3); a.tap('[data-endg=xq]'); a.wait(350); a.ev("$$('.dlg .btn').find(b=>/結束/.test(b.textContent)).click()"); a.wait(400); ok('結束象棋',a.ev("!PL.st.xq&&$$('[data-cont]').length===2"))
    a.tap('[data-endg=go]'); a.wait(350); a.ev("$$('.dlg .btn').find(b=>/取消/.test(b.textContent)).click()"); a.wait(300); ok('取消不會結束',a.ev("!!PL.st.go"))
    a.ev("()=>{MjUI.sv={o:{res:null,hands:[],wall:[]},lv:2};Home.render()}"); a.wait(200); a.tap('[data-endall]'); a.wait(350); a.ev("$$('.dlg .btn').find(b=>/結束/.test(b.textContent)).click()"); a.wait(700); ok('全部結束',a.ev("!$('[data-cont]')&&!$('.cnH')&&!MjUI.sv"),a.ev("$('#homeBody').innerText.slice(0,200)")); a.wait(400)
    a.pg.reload(); a.pg.wait_for_function('window.__ready===true'); ok('重開後不會回來',a.ev("!$('[data-cont]')")); a.ev("()=>{S.game='xq';showTab('Play')}"); a.wait(500); ok('結束後到實戰會開新局畫面',a.ev("sheets.length>0||!!$('#playBody').children.length"))
    # 更新
    V="v=>{sheets.slice().forEach(s=>s.close());localStorage.removeItem('bd.updZ');NB.version=()=>'1.9.0';Upd.getJson=async n=>n==='version.json'?{app:v,apkName:v,minApk:v,notes:'棋樂無窮；・測試'}:[{v,file:'x_v'+v+'.apk'}];window.__apk='';return Upd.check(false)}"
    a.ev(V,'1.9.1'); a.wait(400); ok('自動檢查就提醒裝 APK',a.ev("$('.dlgT').textContent.includes('1.9.1')&&/下載並安裝/.test($('.dlgBtns').textContent)")); a.shot('upd'); a.ev("$('.dlgBtns .btn').click()"); a.wait(500); ok('真的下載 APK',a.ev("/x_v1.9.1.apk$/.test(decodeURIComponent(__apk))"),a.ev("__apk")); ok('沒有存線上介面',a.ev("!localStorage.getItem('bd.ota')"))
    a.ev(V,'1.9.1'); a.wait(400); a.ev("$$('.dlgBtns .btn')[1].click()"); a.wait(400); a.ev("Upd.check(false)"); a.wait(300); ok('按稍後，自動檢查先不吵',a.ev("!Upd.isOpen()")); a.ev("Upd.check(true)"); a.wait(300); ok('手動檢查還是會問',a.ev("Upd.isOpen()")); a.ev(V,'1.9.0'); a.wait(300); ok('同版本不提醒',a.ev("!Upd.isOpen()"))
    # 風格
    a.ev("()=>{showTab('Set')}"); a.wait(200); a.tap('[data-look-v=flat]'); a.wait(400); f=a.ev("getComputedStyle($('.btn:not(.ghost)')).boxShadow"); ok('平面：按鈕沒有陰影',f=='none' and a.ev("getComputedStyle($('.setC')).backgroundImage")=='none',f); a.wait(300); a.pg.reload(); a.pg.wait_for_function('window.__ready===true'); ok('重開還是平面',a.ev("document.documentElement.dataset.face")=='flat'); a.ev("showTab('Set')"); a.tap('[data-look-v=d3]'); a.wait(300); ok('切回立體',a.ev("getComputedStyle($('.setC')).backgroundImage.includes('gradient')")); ok('沒有錯誤',not a.err,a.err[:3]); a.close()
VG=[x for x in sys.argv[2:]]; W=sys.argv[1:] or ['ui','voice']
if 'ui' in W: ui()
if 'voice' in W: voice()
print('失敗',bad)
