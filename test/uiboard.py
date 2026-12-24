"""棋類介面整局測試：雙人模式從介面下到結束（隨機走法），確認輪次、終局、下一局、悔棋都正常；再和電腦下 24 手。uiboard.py [遊戲,…] [局數]"""
import sys,json; from h import App
ks=(sys.argv[1] if len(sys.argv)>1 and sys.argv[1]!='all' else 'xq,chess,sg,ot,ck,wz,dk,go').split(','); N=int(sys.argv[2]) if len(sys.argv)>2 else 3
JS=r"""async([g,N])=>{const out=[];S.live=false;S.goN=9;S.voice=false;const zz=()=>new Promise(r=>setTimeout(r,0));
const legal=s=>{if(g==='go'){const n=s.init.n,c='ABCDEFGHJKLMNOPQRST',A=[];for(let k=0;k<60;k++){const m=c[Math.random()*n|0]+(1+(Math.random()*n|0));if(St.legal(s,m)){A.push(m);break}}return A.length&&s.i<120?A:['虛手']}const G=St.pos(s);return G.legal().map(G.uci)};
for(let t=0;t<N;t++){setGame(g);PL.start(PL.fresh(g,{lv:1,me:2,init:g==='go'?{n:9}:{}}));await zz();const q=PL.cur();q.noEnd=1;let k=0,bad='';while(!q.done&&k++<900){const ov=St.over(q.s);if(ov&&g!=='go'){bad='已經結束卻還能下 '+JSON.stringify(ov);break}const L=legal(q.s);if(!L.length){bad='沒有步可走卻沒結束';break}const R=REP.set(q.s),K=L.filter(m=>!R.includes(m));if(!K.length){bad='全部的走法都被「不能重複走」擋住 '+L.join();break}const i=q.s.i,tn=St.turn(q.s),m=K[Math.random()*K.length|0];await PL.user(m);if(q.s.i<=i){bad='走不了 '+m;break}if(!q.done&&g!=='dk'&&g!=='ck'&&g!=='ot'&&g!=='go'&&St.turn(q.s)===tn){bad='沒有換手 '+m;break}if(k%23===0&&!q.done){const a=q.s.i;PL.undo&&PL.undo();if(q.s.i>=a&&!q.done)bad='悔棋沒有退回';if(bad)break}if(g==='go'&&sheets.length>0&&St.over(q.s))break;if(k%12===0)await zz()}
const ov=St.over(q.s);if(!bad&&g!=='go'&&(!q.done||!ov||q.done.w!==ov.w))bad='終局不一致 '+JSON.stringify([q.done,ov]);out.push([bad||'ok',q.s.i,q.done?q.done.r:'']);sheets.slice().forEach(x=>x.close())}return out}"""
bad=0
for g in ks:
    a=App(356,732,scale=1); r=a.ev(JS,[g,N]); f=[x for x in r if x[0]!='ok']
    # 和電腦下
    a.ev("([g])=>{S.live=true;setGame(g);PL.start(PL.fresh(g,{lv:1,me:0,init:g==='go'?{n:9}:{}}));0}",[g]); mv=0
    for _ in range(260):
        a.wait(120); st=a.ev("""g=>{const q=PL.cur();if(q.done)return 'done';if(q.busy||St.turn(q.s)!==0)return 'wait';if(q.s.i>=48)return 'enough';const s=q.s;let L;if(g==='go'){const c='ABCDEFGHJ';L=[];for(let k=0;k<80&&!L.length;k++){const m=c[Math.random()*9|0]+(1+(Math.random()*9|0));if(St.legal(s,m))L.push(m)}if(!L.length)L=['虛手']}else{const G=St.pos(s),R=REP.set(s);L=G.legal().map(G.uci).filter(m=>!R.includes(m))}PL.user(L[Math.random()*L.length|0]);return 'mv'}""",g)
        if st=='mv': mv+=1
        if st in ('done','enough'): break
    n=a.ev("[PL.cur().s.i,!!PL.cur().done,PL.cur().busy]"); E=[e[:240] for e in a.err if 'GL Driver' not in e and 'KHR_' not in e]; stuck=n[0]<(20 if g!='go' else 16) and not n[1]
    bad+=bool(f or E or stuck); print('✗' if f or E or stuck else '✓',g,'整局',[(x[1],x[2][:22]) for x in r][:4],f[:2] or '','對電腦走了',n,E[:3] or '',flush=True); a.close()
print('有問題',bad)
