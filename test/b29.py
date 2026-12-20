"""浮在牌桌上的面板不能被手牌或別的東西蓋住：每個遊戲 × 直式、橫式、小螢幕，檢查回放「攤開大家的牌」、貼圖選單、代打提示、結算、收起結算後的按鈕、倒數、提示文字"""
import sys; from h import App
F=[]
SH=len(sys.argv)>2; K=(sys.argv[1].split(',') if len(sys.argv)>1 else ['s7','b2','n9','lb','om','mj','xm','te','dk','cc','bj','ht'])
# 在面板上取很多點，看最上層的東西是不是面板自己（先讓 pointer-events:none 的東西也算）
JS="""()=>{const st=document.createElement('style');st.textContent='.pty,.pty *{pointer-events:auto!important}';document.head.append(st);const out=[];
const L=['.rpH.on','.rpB','.emT','.afB','.ptE','.ptX','.ptCd.on','.ptG','.emB'];
for(const q of L)for(const e of PT.el.querySelectorAll(q)){const r=e.getBoundingClientRect(),cs=getComputedStyle(e);if(r.width<4||cs.visibility==='hidden'||cs.display==='none'||+cs.opacity<.1)continue;
 let bad=0,n=0,who={};const nx=26,ny=12;for(let i=1;i<nx;i++)for(let j=1;j<ny;j++){const x=r.left+r.width*i/nx,y=r.top+r.height*j/ny;if(x<0||y<0||x>=innerWidth||y>=innerHeight)continue;n++;const t=document.elementFromPoint(x,y);if(!t||e.contains(t)||t.closest('#fx')||t.classList.contains('t3c')||t===PT.el||t.matches('.teP,.ptC')||t.closest('.rub'))continue;
  /* 比較大的面板蓋住小東西是正常的 */const i0=L.indexOf(q);if(i0>2&&t.closest(L.slice(0,i0).concat('.ptE','.ptX').join()))continue;bad++;const z=t.closest('.pc,.mt,.xc,.t3L,.ptM,.ptH')||t;const k=(z.className&&z.className.baseVal===undefined?z.className:z.tagName);who[String(k).slice(0,20)]=(who[String(k).slice(0,20)]||0)+1}
 if(bad>n*.02)out.push([q,Math.round(bad/n*100)+'%',who])
 if(q==='.rpH.on'){if(r.top<0||r.bottom>innerHeight||r.left<0||r.right>innerWidth+1)out.push(['面板超出畫面',Math.round(r.top),Math.round(r.bottom)]);for(const c of e.querySelectorAll('.pc,.mt,.xc')){const b=c.getBoundingClientRect();if(b.right>r.right+1||b.left<r.left-1){out.push(['牌超出面板',Math.round(b.right),Math.round(r.right)]);break}}}}
st.remove();return out}"""
for w,h in ((412,892),(892,412),(640,360),(360,640),(1180,820)):
    a=App(w,h,scale=1); a.ev("S.ptSpeed='fast';S.ptLim=30;S.voice=false")
    for k in K:
        def chk(n):
            r=a.ev(JS); 
            if r: F.append((w,h,k,n)); print('✗',f'{w}x{h}',k,n,r)
            if SH: a.shot(f'o_{k}_{w}_{n}')
        a.ev("PT.el&&PT.close()"); a.wait(250); a.ev(f"S.ptSeen={{...(S.ptSeen||{{}}),{k}:1}};PT.open('{k}',{{o:TB['{k}'].opts?PT.optDef('{k}'):{{}}}})"); a.wait(500)
        a.ev("sheets.slice().reverse().forEach(x=>{if(x!==PT.me){const b=x.foot&&x.foot.querySelector('.pri');b?b.click():x.close()}})")
        try: a.pg.wait_for_function("PT.v&&REC.cur",timeout=25000)
        except Exception: F.append((w,h,k,'開不起來')); print('✗',k,'開不起來',a.err[-2:]); continue
        a.wait(900); chk('進行中'); a.ev("PT.emoTray()"); a.wait(250); chk('貼圖選單'); a.ev("PT.emoTray(false)"); a.ev("PT.el.querySelector('.emT')&&PT.el.querySelector('.emT').remove();CLK.afk(1)"); a.wait(2500); chk('代打中')
        c=a.ev("(()=>{window.__c=structuredClone(REC.cur);__c.id='t';__c.nm=__c.nm||['我','鐵牛名字長','薇姐','小滿'];__c.r=__c.r||{w:0,d:[0,0,0,0]};return __c.F.some(x=>x.h)})()")
        a.ev("PT.close()"); a.wait(250); a.ev("RP.open(__c,0)"); a.wait(500)
        if c:
            a.ev("RP.all=true;RP.bar()"); a.wait(200); chk('回放攤牌'); a.ev("RP.seek(RP.n-1)"); a.wait(200); chk('回放攤牌最後')
        a.ev("RP.all=false;RP.bar()"); chk('回放')
    e=[x for x in a.err if 'GL Driver' not in x]
    if e: print('錯誤',w,e[:3]); F.append((w,'錯誤'))
    a.close()
print('失敗',len(F),F[:30]); sys.exit(bool(F))
