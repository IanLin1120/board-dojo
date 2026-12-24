"""把 check_cl.py 找到的問題修好：殺棋步數改成真正最快的、重算主線；算不出殺的改成「得子戰術」或丟掉。fix_cl.py chess|xq [寫入]"""
import sys,json,re,subprocess
sys.argv=[sys.argv[0]]+sys.argv[1:]; g=sys.argv[1]; WR='寫入' in sys.argv; F='/home/claude/bd18/web/parts/m_pz_data.js'
src=open('/home/claude/bd18/tools/gen/check_cl.py',encoding='utf-8').read(); src=src[:src.index('out={}; t0')]; a0=sys.argv; sys.argv=['x',g,'6000']; exec(src); sys.argv=a0
bad=json.load(open(f'/tmp/chk_{g}.json')); L0=open(F,encoding='utf-8').read().split('\n'); i0=[i for i,l in enumerate(L0) if l.startswith('const PZD = ')][0]; D=json.loads(L0[i0][12:].rstrip().rstrip(';')); drop=[]; chg=0
for p in D[g]:
    y=bad.get(p['id']); 
    if not y or y.startswith('副解') or p['type'] not in('mate',): 
        if y and not y.startswith('副解'): print('其他',p['id'],p['cat'],p['type'],y)
        continue
    R=an(p['init']['fen'],[],7000); b=R[0]; mt=lambda v: 100000-abs(v) if abs(v)>90000 else 0
    if b[0]<=90000: print('沒有殺',p['id'],b[0]); drop.append(p['id']); continue
    m=mt(b[0]); pv=b[1][:m*2-1]; n=[x[1][0] for x in R[1:] if x[0]>90000 and mt(x[0])<=m]; print(p['id'],p['mn'],'→',m,pv[0],'原',p['sol'][0],'副解',n)
    if len(pv)<m*2-1: pv=[pv[0]]
    p['mn']=m; p['sol']=pv; p['s']=30000-m*2+1 if 's' in p else p.get('s'); chg+=1
    if p.get('s') is None: p.pop('s',None)
print('改',chg,'丟',drop)
if WR:
    D[g]=[p for p in D[g] if p['id'] not in drop]; L0[i0]='const PZD = '+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';'; open(F,'w',encoding='utf-8').write('\n'.join(L0)); print('已寫入',len(D[g]))
