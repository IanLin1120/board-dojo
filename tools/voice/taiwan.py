"""把華語發音表改成台灣習慣：輕聲唸回本調、ㄅㄆㄇㄈ＋ㄥ 唸成 ㄨㄥ（碰、風、朋）、常用字捲舌放輕、台灣特有讀音"""
import re, sys
def make(src, dst):
    R=[l.rstrip('\n').split(' ',1) for l in open(src,encoding='utf-8') if ' ' in l]; one={w:p for w,p in R if len(w)==1}
    syl=lambda p: re.findall(r'[^1-5]+[1-5]',p+' ')
    soft={'是','這','知','只','吃','時','什','上','說','真','手','識','事','實','輸','誰','出'}; keep5=set('的了嗎呢吧啊啦喔囉耶欸嘛呀哇個們著得地子')
    fix={'和':'ㄏ ㄢ 4','垃圾':'ㄌ ㄜ 4 ㄙ ㄜ 4','星期':'ㄒ 应 1 ㄑ ㄧ 2','企業':None}
    out=[]
    for w,p in R:
        if w in fix and fix[w]: out.append((w,fix[w])); continue
        S=[x.strip() for x in syl(p)]
        if len(S)==len(w):
            T=[]
            for c,x in zip(w,S):
                if x.endswith('5') and len(w)>1 and c not in keep5 and c in one and not one[c].strip().endswith('5'): x=one[c].strip()
                x=re.sub(r'^([ㄅㄆㄇㄈ]) ㄥ',r'\1 中',x)
                if c in soft: x=x.replace('ㄓ 十','ㄗ ㄭ').replace('ㄔ 十','ㄘ ㄭ').replace('ㄕ 十','ㄙ ㄭ').replace('ㄓ','ㄗ').replace('ㄔ','ㄘ').replace('ㄕ','ㄙ')
                T.append(x)
            p=' '.join(T)
        out.append((w,p))
    open(dst,'w',encoding='utf-8').write('\n'.join(f'{w} {p}' for w,p in out)+'\n')
if __name__=='__main__': make(*sys.argv[1:3])

"""ZipVoice 的發音表（聲母 x0、韻母＋聲調）改成台灣讀音。重點是句尾：台灣的「啦、喔、耶、囉」會唸滿、拉平，不是輕輕帶過"""
TAIL={c:t for c,t in zip('啦喔耶囉嘛呀捏吼齁啊呢吧嗎欸咧哇',['l0 a1','o1','y0 e1','l0 o1','m0 a1','y0 a1','n0 ie1','h0 ou4','h0 ou1','a1','n0 e1','b0 a1','m0 a1','ê4','l0 ie1','w0 a1'])}
ONE={'期':'q0 i2','擊':'j0 i2','攜':'x0 i1','暫':'zh0 an4','微':'w0 ei2','危':'w0 ei2','質':'zh0 i2','液':'y0 i4','血':'x0 ie3','檔':'d0 ang3','髮':'f0 a3','法':'f0 a3','亞':'y0 a3','俄':'e4','企':'q0 i4','跡':'j0 i1','績':'j0 i1','惜':'x0 i2','息':'x0 i2','識':'sh0 i4','突':'t0 u2','帆':'f0 an2','波':'b0 o1','播':'b0 o4','坡':'p0 o1','菌':'j0 vn4','築':'zh0 u2','叔':'sh0 u2','綜':'z0 ong4','殼':'k0 e2','熟':'sh0 ou2','蝸':'g0 ua1','氛':'f0 en1','誼':'y0 i2','酵':'x0 iao4'}
PHR={'和':'h0 an4','垃圾':'l0 e4 s0 e4','星期':'x0 ing1 q0 i2','研究':'y0 an2 j0 iu4','包括':'b0 ao1 g0 ua1','企業':'q0 i4 y0 e4','質量':'zh0 i2 l0 iang4','主角':'zh0 u3 j0 iao3','角色':'j0 iao3 s0 e4','星座':'x0 ing1 z0 uo4','看見':'k0 an4 j0 ian4','意思':'y0 i4 s0 i1','故事':'g0 u4 s0 i4','朋友':'p0 ong2 y0 ou3','東西':'d0 ong1 x0 i1','喜歡':'x0 i3 h0 uan1','先生':'x0 ian1 sh0 eng1','舒服':'sh0 u1 f0 u2','漂亮':'p0 iao4 l0 iang4','聰明':'c0 ong1 m0 ing2','知道':'zh0 i1 d0 ao4','時候':'sh0 i2 h0 ou4','衣服':'y0 i1 f0 u2','眼睛':'y0 an3 j0 ing1','消息':'x0 iao1 x0 i2','休息':'x0 iu1 x0 i2','厲害':'l0 i4 h0 ai4','運氣':'y0 vn4 q0 i4','客氣':'k0 e4 q0 i4','告訴':'g0 ao4 s0 u4','頭髮':'t0 ou2 f0 a3','便宜':'p0 ian2 y0 i2'}
SOFT=set('是這知只吃時什說真手識事實輸誰出站著')
def zip_make(src, dst, tokens):
    T={l.rsplit(None,1)[0] for l in open(tokens,encoding='utf-8') if l.strip()}; ok=lambda p: all(x in T for x in p.split()); R=[l.rstrip('\n').split(' ',1) for l in open(src,encoding='utf-8') if ' ' in l]
    syl=lambda p: [x.strip() for x in re.findall(r'(?:\S+0 )?\S+[1-5](?= |$)',p)]; base={w:p for w,p in R if len(w)==1}; out={}; bad=0
    for w,p in R:
        S=syl(p)
        if w in PHR and ok(PHR[w]): out[w]=PHR[w]; continue
        if len(S)!=len(w): out[w]=p; continue
        Y=[]
        for i,(c,x) in enumerate(zip(w,S)):
            n=x
            if c in TAIL and (len(w)==1 or i==len(w)-1): n=TAIL[c]
            elif c in ONE and len(w)<5: n=ONE[c]
            elif x.endswith('5') and c in base and not base[c].endswith('5'): n=base[c]
            n=re.sub(r'^([bpmf]0) eng',r'\1 ong',n)
            if c in SOFT: n=re.sub(r'^(z|c|s)h0 ',r'\g<1>0 ',n)
            if not ok(n): bad+=1; n=x
            Y.append(n)
        out[w]=' '.join(Y)
    for w,p in {**PHR,**TAIL}.items():
        if ok(p): out[w]=p
    open(dst,'w',encoding='utf-8').write('\n'.join(f'{w} {p}' for w,p in out.items())+'\n'); return bad
