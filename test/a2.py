import sys; sys.path.insert(0,'/home/claude/bd/test'); from h import *
def tap(a,tb,ix,n=2):
    for _ in range(n):
        p=a.ev(f"(()=>{{const T={tb},r=T.V.cv.getBoundingClientRect(),q=T.V.XY({ix});if(r.top<0||r.bottom>innerHeight)T.V.cv.scrollIntoView({{block:'center'}});const s=T.V.cv.getBoundingClientRect();return [s.left+q[0],s.top+q[1]]}})()")
        a.pg.mouse.click(p[0],p[1]); a.w(60)
if __name__=='__main__':
    a=App(); a.click('[data-a=go]'); a.w(300); names=[]
    for g,moves in [('go',[40,42,30,22,50]),('xq',[None]*4),('chess',[None]*4)]:
        a.ev(f"setGame('{g}');showTab('Play')"); a.w(200); a.ev("sheets.slice().forEach(s=>s.close())"); a.w(300); a.click('#playBody [data-p=new]') if a.ev("!PL.cur()") else a.click('#playTools [data-p=new]'); a.w(400)
        if g=='go': a.shot('n0')
        a.ev("document.querySelector('.shWrap.on [data-k=lv] [data-v=\"3\"]').click()"); a.click('.shFoot [data-a=go]'); a.w(500)
        for m in moves:
            a.until("PL.can()&&PL.cur().an[PL.cur().s.i]",40000)
            if g=='go':
                ix=a.ev(f"(()=>{{const s=PL.cur().s,b=St.draw(s).b;for(let k={m};k<81;k++)if(!b[k]&&St.legal(s,St.nm(s,k)))return k}})()"); tap(a,'PL.tb',ix)
            else:
                k=a.ev("PL.cur().an[PL.cur().s.i].list[1]?PL.cur().an[PL.cur().s.i].list[1].mv:PL.cur().an[PL.cur().s.i].list[0].mv"); f,t=a.ev(f"[St.sqIx('{g}','{k[:2]}'),St.sqIx('{g}','{k[2:4]}')]"); tap(a,'PL.tb',f,1); tap(a,'PL.tb',t,2)
            a.w(100)
        a.until("PL.can()&&PL.cur().an[PL.cur().s.i]",40000); a.w(300); print(g,a.ev("PL.cur().s.mv.join(' ')"),a.ev("PL.cur().J.map(j=>j&&j.n+(j.d*100).toFixed(0)).join()"))
        a.ev("document.querySelector('#pgPlay .pgBody').scrollTop=0"); a.shot('p_'+g); a.click('#playTools [data-p=rec]'); a.w(500); a.shot('r_'+g); a.ev("document.querySelector('#pgPlay .pgBody').scrollTop=520"); a.w(200); a.shot('q_'+g)
        print(a.ev("document.querySelector('#plC').innerText")[:900]); print('----')
        a.click('#playTools [data-p=undo]'); a.w(300); print('undo',a.ev("PL.cur().s.i"),a.err)
    sheet(['n0','p_go','r_go','q_go'],'/tmp/o1.png'); sheet(['r_xq','q_xq','r_chess','q_chess'],'/tmp/o2.png')
