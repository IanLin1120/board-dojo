"""找出台詞裡的破音字：用和合成時一樣的「最長詞優先」查發音表，再和 pypinyin 的詞語讀音比對"""
import sys, re, glob, collections; sys.path.insert(0,'.'); import taiwan
from lines import *; from pypinyin import lazy_pinyin, Style, pinyin
W='/home/claude/tts/'; Z=glob.glob(W+'sherpa-onnx-zipvoice-distill-fp32*/')[0]; taiwan.zip_make(Z+'lexicon.txt','/tmp/lx.txt',Z+'tokens.txt')
LX={}
for l in open('/tmp/lx.txt',encoding='utf-8'):
    w,p=l.rstrip('\n').split(' ',1); LX[w]=p
mx=max(map(len,LX)); syl=lambda p:[x.strip().replace('0 ','').replace(' ','') for x in re.findall(r'(?:\S+0 )?\S+[1-5](?= |$)',p)]
def seg(t):
    o=[];i=0
    while i<len(t):
        if not re.match(r'[一-鿿]',t[i]): i+=1; continue
        for n in range(min(mx,len(t)-i),0,-1):
            w=t[i:i+n]
            if w in LX and (n==1 or len(syl(LX[w]))==n): o.append((w,syl(LX[w]) if len(syl(LX[w]))==n else ['?'],i)); i+=n; break
        else: o.append((t[i],['?'],i)); i+=1
    return o
def run(show=True):
    D=collections.defaultdict(list)
    for c in L:
        if V[c].get('nan'): continue
        for e,A in L[c].items():
            for j,t in enumerate(A):
                t=t[0] if isinstance(t,tuple) else t; hz=[(i,ch) for i,ch in enumerate(t) if re.match(r'[一-鿿]',ch)]; clean=''.join(ch for _,ch in hz); pp=[]
                # 依標點切開讓 pypinyin 斷詞
                for part in re.findall(r'[一-鿿]+',t): pp+=lazy_pinyin(part,style=Style.TONE3,neutral_tone_with_five=True)
                m={}
                for w,s,i in seg(t):
                    for k,ch in enumerate(w): m[i+k]=(s[k] if k<len(s) else '?',w)
                for (i,ch),q in zip(hz,pp):
                    a,w=m.get(i,('?','')); D[(ch,a,q)].append((c,f'{e}{j}',t,w))
    return D
if __name__=='__main__':
    D=run(); H=lambda ch:len(set(x[:-1]+x[-1] for x in pinyin(ch,style=Style.TONE3,heteronym=True,neutral_tone_with_five=True)[0]))
    for (ch,a,q),v in sorted(D.items(),key=lambda x:(x[0][0],-len(x[1]))):
        n=lambda s:s.replace('v','u').replace('ê','e')
        if n(a)!=n(q): print(ch,a,q,len(v),'|',' / '.join(sorted({x[2][:26]+'〔'+x[3]+'〕' for x in v})[:3]))
