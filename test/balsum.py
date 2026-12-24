"""把 bal25 的結果加起來看。balsum.py 檔1 檔2 …"""
import sys,json,collections,math
R=[x for f in sys.argv[1:] for x in json.load(open(f'/tmp/bal_{f}.json'))]
def tab(ix,ti):
    D=collections.defaultdict(list); [D[x[ix]].append((x[2],x[3])) for x in R]; L=sorted(D.items(),key=lambda kv:-sum(v[0] for v in kv[1])/len(kv[1]))
    print(ti,len(R)//4,'局'); print('  '.join(f"{k}:{sum(v[0] for v in q)/len(q):.3f}±{(sum((v[0]-sum(w[0] for w in q)/len(q))**2 for v in q)/len(q))**.5/len(q)**.5:.3f} 勝{sum(v[1] for v in q)/len(q):.2f}({len(q)})" for k,q in L))
tab(0,'角色'); tab(1,'座駕')
