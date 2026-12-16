"""每種遊戲用自己的素材：開局動畫、台詞。python3 test/b20.py"""
import sys,os; sys.path.insert(0,os.path.dirname(__file__)); from h import App
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✓' if v else '✗',n,'' if v else x)
W=dict(gm='go',dk='dk',xm='xm',mj='mj',b2='pk',s7='pk',bj='pk',n9='pk',ht='pk',om='pk',lb='pk',te='pk',cc='')
a=App(412,892,scale=1.5); a.ev("()=>{S.voice=false;S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));window.__sh=[];const f=FX.shuf;FX.shuf=k=>{__sh.push(k);f(k)}}")
for k,w in W.items():
    a.ev("k=>{window.__sh=[];PT.open(k);PT.tok&&!PT.H&&PT.start({o:TB[k].opts?PT.optDef(k):{}});sheets.filter(x=>x!==PT.me).slice().forEach(x=>x.close())}",k); a.wait(620)
    s=a.ev("__sh"); ok(f'{k} 開局動畫是 {w or "無"}',s==([w] if w else []),s)
    t=a.ev("T3.R&&T3.R.items?[...new Set(T3.R.items.map(i=>i.t))]:[]"); G={'mj':'mj','xm':'xq','dk':'xq','gm':'','cc':''}.get(k,'pk'); ok(f'{k} 桌上沒有別種牌',k=='gm' or all(x==G for x in t),t)
    if k in('gm','dk','xm','mj','b2'): a.shot('f'+k)
    r=a.ev("()=>{const o=[];for(const c of CAST)for(const e of ['start','hu','lose','think','idle','eat','laugh','regret','taunt','mad','cry','rob','nice','jump'])for(const q of Vo.pool(c.id,e))o.push(q[2]);return o}"); B=[x for x in r if k not in('mj','xm') and ('胡' in x or '自摸' in x) or k in('gm','dk','cc') and ('牌' in x or '這張' in x or '那張' in x)]; ok(f'{k} 台詞合適',not B,B[:3]); ok(f'{k} 每個人贏和開局都有話說',a.ev("CAST.every(c=>Vo.pool(c.id,'hu').length&&Vo.pool(c.id,'start').length)")); a.ev("PT.close()"); a.wait(300)
ok('沒有錯誤',not [x for x in a.err if 'GL' not in x],a.err[:3]); a.close(); print('失敗',bad)
