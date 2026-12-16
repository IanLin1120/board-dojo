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
def elder(src,dst):
    """外省老伯伯：保留捲舌與兒化，聲調改成中原官話（河南一帶）的調型：一聲→揚、二聲→降、三聲→平、四聲→曲"""
    M={'1':'2','2':'4','3':'1','4':'3','5':'5'}; keep=set('的了嗎呢吧啊啦喔囉')
    with open(dst,'w',encoding='utf-8') as f:
        for l in open(src,encoding='utf-8'):
            if ' ' in l: w,p=l.rstrip('\n').split(' ',1); f.write(w+' '+re.sub(r'(?<= )[1-5](?= |$)',lambda m:M[m[0]],' '+p).strip()+'\n')
if __name__=='__main__': make(*sys.argv[1:3])
