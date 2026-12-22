"""一打開就是立體頭像：第一次畫出來時就檢查有沒有 2D 的 svg，選角色頁截圖；選座駕、規則頁截圖"""
from h import App
a=App(356,732,scale=2.2,init="window.__svg=0;new MutationObserver(L=>{for(const m of L)for(const n of m.addedNodes)if(n.querySelectorAll)window.__svg+=n.querySelectorAll('svg.chb').length+(n.matches&&n.matches('svg.chb')?1:0)}).observe(document,{childList:true,subtree:true});")
a.ev("S.voice=false;S.cast=['wu','ala','man','gin'];0"); a.ev("Cast.pick?Cast.pick():0"); a.wait(400)
print('選角色頁：立體',a.ev("[document.querySelectorAll('img.chb').length,document.querySelectorAll('svg.chb').length,window.__svg,T3.snQ||0]")); a.shot('f1'); a.ev("(()=>{const b=document.querySelector('.sheet .shB,.sheet .body')||sheets.slice(-1)[0].body;b.scrollTop=9e9})()"); a.wait(500); a.shot('f2')
a.ev("sheets.slice().forEach(x=>x.close());0"); a.wait(400); a.ev("MO.setup();0"); a.wait(700); a.ev("document.querySelector('.moVeh').scrollIntoView({block:'center'})"); a.wait(400); a.shot('f3'); a.tap('.moVeh [data-v=cloud]'); a.wait(300); print('選了',a.ev("document.querySelector('.moVeh .on b').textContent"))
a.ev("sheets.slice().forEach(x=>x.close());0"); a.wait(300); a.ev("MO.rules();0"); a.wait(500); a.ev("[...document.querySelectorAll('.ptR li')].find(x=>x.textContent.includes('天罰')).scrollIntoView({block:'start'})"); a.wait(400); a.shot('f4')
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
