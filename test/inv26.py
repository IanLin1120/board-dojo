from h import App
a=App(356,732,scale=2); a.ev("S.voice=false;S.cast=['wu','ala','man','gin'];INV.room('1ABCDE','mj');0"); a.wait(6500); a.shot('t2')
print(a.ev("""()=>{/* 白字配淺底的按鈕 */const o=[];document.querySelectorAll('button').forEach(b=>{const c=getComputedStyle(b);if(!b.getBoundingClientRect().width)return;const m=c.color.match(/[\\d.]+/g).map(Number),g=c.backgroundColor.match(/[\\d.]+/g).map(Number);if(m[0]>220&&m[1]>220&&m[2]>200&&(g[3]===0||g[0]>200&&g[1]>200))o.push(b.textContent.trim()+c.backgroundColor)});return o}""")); a.close()
