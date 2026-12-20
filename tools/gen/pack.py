import json,glob,re,sys
out=["/* 題庫：日本將棋、黑白棋、西洋跳棋、五子棋、暗棋、跳棋。由 tools/gen/nb.js 自動產生並用引擎驗證 */"]
mx={'sg':{1:210,2:210,3:210,4:210},'ot':{1:210,2:210,3:210,4:210},'ck':{1:210,2:210,3:210,4:210},'wz':{1:210,2:210,3:210,4:210},'dk':{1:210,2:210,3:210,4:210},'cc':{1:210,2:210,3:210,4:210}}
for g in ['sg','ot','ck','wz','dk','cc']:
    L=[];seen=set();n={}
    for f in sorted(glob.glob(f'/tmp/nb/{g}*.json'))+[x for x in [f'/tmp/nb/t_{g}.json',f'/tmp/nb/q_{g}.json'] if __import__("os").path.exists(x)]:
        for q in json.load(open(f)):
            k=q['init']['fen'].split(' ')[0]
            if k in seen or n.get(q['lv'],0)>=mx[g][q['lv']]: continue
            seen.add(k);n[q['lv']]=n.get(q['lv'],0)+1;L.append(q)
    L.sort(key=lambda q:q['lv']);print(g,n,len(L),file=sys.stderr)
    for i,q in enumerate(L):
        q={'id':f'{g}{q["lv"]}{i}','g':g,**q}; L[i]=q
    for i,q in enumerate(L):
        import hashlib; q['id']=g+hashlib.md5(q['init']['fen'].encode()).hexdigest()[:7]; q['sol']=' '.join(q['sol'])
    out.append(f'PZD.{g} = '+json.dumps(L,ensure_ascii=False,separators=(',',':')).replace('{"id"','\n{"id"')+".map(p => ({name: '', ...p, sol: p.sol.split(' ')}));")
open('/home/claude/bd18/web/parts/m_pz_nb.js','w').write('\n'.join(out)+'\n')
