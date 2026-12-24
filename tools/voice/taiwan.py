"""把華語發音表改成台灣習慣：輕聲唸回本調、ㄅㄆㄇㄈ＋ㄥ 唸成 ㄨㄥ（碰、風、朋）、常用字捲舌放輕、台灣特有讀音"""
import re, sys
def make(src, dst):
    R=[l.rstrip('\n').split(' ',1) for l in open(src,encoding='utf-8') if ' ' in l]; one={w:p for w,p in R if len(w)==1}
    syl=lambda p: re.findall(r'[^1-5]+[1-5]',p+' ')
    soft=set(); keep5=set('的了嗎呢吧啊啦喔囉耶欸嘛呀哇個們著得地子')
    fix={'和':'ㄏ ㄢ 4','垃圾':'ㄌ ㄜ 4 ㄙ ㄜ 4','星期':'ㄒ 应 1 ㄑ ㄧ 2','企業':None}
    out=[]
    for w,p in R:
        if w in fix and fix[w]: out.append((w,fix[w])); continue
        S=[x.strip() for x in syl(p)]
        if len(S)==len(w):
            T=[]
            for c,x in zip(w,S):
                if x.endswith('5') and len(w)>1 and c not in keep5 and c in one and not one[c].strip().endswith('5'): x=one[c].strip()
                if c in soft: x=x.replace('ㄓ 十','ㄗ ㄭ').replace('ㄔ 十','ㄘ ㄭ').replace('ㄕ 十','ㄙ ㄭ').replace('ㄓ','ㄗ').replace('ㄔ','ㄘ').replace('ㄕ','ㄙ')
                T.append(x)
            p=' '.join(T)
        out.append((w,p))
    F=fixes(one); out=[(w,p) for w,p in out if w not in F]+list(F.items())
    open(dst,'w',encoding='utf-8').write('\n'.join(f'{w} {p}' for w,p in out)+'\n')


"""ZipVoice 的發音表（聲母 x0、韻母＋聲調）改成台灣讀音。重點是句尾：台灣的「啦、喔、耶、囉」會唸滿、拉平，不是輕輕帶過"""
TAIL={c:t for c,t in zip('啦喔耶囉嘛呀捏吼齁啊呢吧嗎欸咧哇',['l0 a1','o1','y0 e1','l0 o1','m0 a1','y0 a1','n0 ie1','h0 ou4','h0 ou1','a1','n0 e1','b0 a1','m0 a1','ê4','l0 ie1','w0 a1'])}
ONE={'期':'q0 i2','擊':'j0 i2','攜':'x0 i1','暫':'zh0 an4','微':'w0 ei2','危':'w0 ei2','質':'zh0 i2','液':'y0 i4','血':'x0 ie3','檔':'d0 ang3','髮':'f0 a3','法':'f0 a3','亞':'y0 a3','俄':'e4','企':'q0 i4','跡':'j0 i1','績':'j0 i1','惜':'x0 i2','息':'x0 i2','識':'sh0 i4','突':'t0 u2','帆':'f0 an2','波':'b0 o1','播':'b0 o1','坡':'p0 o1','菌':'j0 un4','築':'zh0 u2','叔':'sh0 u2','綜':'z0 ong4','殼':'k0 e2','熟':'sh0 ou2','蝸':'g0 ua1','氛':'f0 en1','誼':'y0 i2','酵':'x0 iao4'}
PHR={'和':'h0 an4','垃圾':'l0 e4 s0 e4','星期':'x0 ing1 q0 i2','研究':'y0 an2 j0 iu4','包括':'b0 ao1 g0 ua1','企業':'q0 i4 y0 e4','質量':'zh0 i2 l0 iang4','主角':'zh0 u3 j0 iao3','角色':'j0 iao3 s0 e4','星座':'x0 ing1 z0 uo4','看見':'k0 an4 j0 ian4','意思':'y0 i4 s0 i5','故事':'g0 u4 s0 i4','朋友':'p0 eng2 y0 ou3','東西':'d0 ong1 x0 i1','喜歡':'x0 i3 h0 uan1','先生':'x0 ian1 sh0 eng1','舒服':'sh0 u1 f0 u2','漂亮':'p0 iao4 l0 iang4','聰明':'c0 ong1 m0 ing2','知道':'zh0 i1 d0 ao4','時候':'sh0 i2 h0 ou4','衣服':'y0 i1 f0 u2','眼睛':'y0 an3 j0 ing1','消息':'x0 iao1 x0 i2','休息':'x0 iu1 x0 i2','厲害':'l0 i4 h0 ai4','運氣':'y0 un4 q0 i4','客氣':'k0 e4 q0 i4','告訴':'g0 ao4 s0 u4','頭髮':'t0 ou2 f0 a3','便宜':'p0 ian2 y0 i2'}
# 教育部的標準讀音：捲舌音照唸（吃、是、手、輸…不唸成ㄘ、ㄙ），碰、風、朋唸ㄥ
SOFT=set()
# 破音字：照台詞的上下文指定（發音表原本會唸成「睡住了」「小魚錢」「反英」這一類）
ONE.update({'乾':'g0 an1','著':'zh0 e5'})
PHR.update({'睡著':'sh0 ui4 zh0 ao2','睡著了':'sh0 ui4 zh0 ao2 l0 e5','蓋著':'g0 ai4 zh0 e5','戴著':'d0 ai4 zh0 e5','閉著':'b0 i4 zh0 e5','乾淨':'g0 an1 j0 ing4','擦乾':'c0 a1 g0 an1','小魚乾':'x0 iao3 y0 u2 g0 an1','落子':'l0 uo4 z0 i3','落漆':'l0 ao4 q0 i1','倒是':'d0 ao4 sh0 i4','安可曲':'an1 k0 e3 q0 u3','數拍子':'sh0 u3 p0 ai1 z0 i5','數錯':'sh0 u3 c0 uo4','數不完':'sh0 u3 b0 u4 w0 an2','反應':'f0 an3 y0 ing4','感應':'g0 an3 y0 ing4','緣分':'y0 uan2 f0 en4','過分':'g0 uo4 f0 en4','教我':'j0 iao1 w0 o3','教教':'j0 iao1 j0 iao1','接得住':'j0 ie1 d0 e5 zh0 u4','打得':'d0 a3 d0 e5','還來':'h0 uan2 l0 ai2','就中了':'j0 iu4 zh0 ong4 l0 e5','哇賽':'w0 a1 s0 ai1','喂呀':'w0 ei1 y0 a1','什麼':'sh0 en2 m0 e5','主持':'zh0 u3 ch0 i2'})
# 繁體詞補充：發音表的詞幾乎都是簡體，繁體的「睡覺」查不到就會退回單字「覺」唸成ㄐㄩㄝˊ。這裡列出台詞用到、單字讀音不對的詞（拼音＋聲調，台灣讀音）
# 由 twcheck.py 逐句對照新酷音詞庫找出來，新增台詞後要再跑一次
def _w(s): return dict(x.split(':') for x in s.split('|'))
FIX=_w('睡覺:shui4 jiao4|睡覺覺:shui4 jiao4 jiao4|睡一覺:shui4 yi2 jiao4|睡午覺:shui4 wu3 jiao4|擲:zhi2|投擲:tou2 zhi2|擲骰:zhi2 tou2|音樂:yin1 yue4|重來:chong2 lai2|重寫:chong2 xie3|還給:huan2 gei3|不用還:bu2 yong4 huan2|'
 '骰子:shai3 zi5|丟骰子:diu1 shai3 zi5|還我:huan2 wo3|還長:hai2 chang2|熄火:xi2 huo3|老將:lao3 jiang4|黑將:hei1 jiang4|紅相:hong2 xiang4|紅車:hong2 ju1|黑車:hei1 ju1|黑包:hei1 pao4|差點:cha1 dian3|鞋跟差點:xie2 gen1 cha1 dian3|差一點:cha1 yi4 dian3|就差:jiu4 cha1|還差:hai2 cha1|沒差:mei2 cha1|有差:you3 cha1|沒子:mei2 zi3|棄子:qi4 zi3|顆子:ke1 zi3|'
 '夕陽:xi4 yang2|仔細:zi3 xi4|囉嗦:luo1 suo1|幹嘛:gan4 ma2|咕嚕:gu1 lu1|咕嚕咕嚕:gu1 lu1 gu1 lu1|優雅地:you1 ya3 de5|穩穩地:wen2 wen3 de5|干擾:gan1 rao3|到此為止:dao4 ci3 wei2 zhi3|勉為其難:mian3 wei2 qi2 nan2|熄滅:xi2 mie4|盡頭:jin4 tou2|'
 '相機:xiang4 ji1|識相:shi4 xiang4|肚子:du4 zi5|興隆:xing1 long2|寶藏:bao3 zang4|內行:nei4 hang2|調整:tiao2 zheng3|轉圈:zhuan4 quan1|轉圈圈:zhuan4 quan1 quan1|轉過頭:zhuan4 guo4 tou2|鞠躬:ju2 gong1|一鞠躬:yi4 ju2 gong1|變長:bian4 chang2|再長:zai4 chang2|重擔:zhong4 dan4|'
 '應驗:ying4 yan4|掙扎:zheng1 zha2|可惡:ke3 wu4|步斗:bu4 dou3|耳朵:er3 duo1|煞氣:sha4 qi4|擋煞:dang3 sha4|冠軍:guan4 jun1|滑倒:hua2 dao3|跌倒:die2 dao3|倒了:dao3 le5|倒店:dao3 dian4|倒楣:dao3 mei2|不倒:bu4 dao3|種草莓:zhong4 cao3 mei2|'
 '命中有:ming4 zhong1 you3|十一難:shi2 yi1 nan4|教你:jiao1 ni3|有教:you3 jiao1|當我沒:dang4 wo3 mei2|當作:dang4 zuo4|就當本:jiu4 dang4 ben3|當宵夜:dang4 xiao1 ye4|歹勢:pai1 xie4|誰:shei2|跌:die2|嗦:suo1|椰:ye2|'
 +'|'.join(w+'得:'+p+' de5' for w,p in dict(許='xu3',說='shuo1',甩='shuai3',游='you2',曬='shai4',看='kan4',講='jiang3',演='yan3',摔='shuai1',配='pei4',笑='xiao4',跌='die2',收='shou1',下='xia4',算='suan4',追='zhui1',摸='mo1',寫='xie3',出='chu1',幹='gan4').items()))
_SY=None
def sylmap(one):
    """拼音 → 這份發音表的寫法：看每個單字的讀音，用最多人用的那一種"""
    from pypinyin import lazy_pinyin, Style; import collections; M=collections.defaultdict(collections.Counter)
    for w,p in one.items():
        if re.match(r'[一-鿿]$',w): M[lazy_pinyin(w,style=Style.TONE3,neutral_tone_with_five=True)[0].replace('v','u') if lazy_pinyin(w,style=Style.TONE3)[0][:2] in('ju','qu','xu','yu') else lazy_pinyin(w,style=Style.TONE3,neutral_tone_with_five=True)[0]][p.strip()]+=1
    return {k:c.most_common(1)[0][0] for k,c in M.items()}
def fixes(one):
    S=sylmap(one); S.setdefault('shei2','sh0 ei2' if ' ' in one.get('睡','') and 'ui' in one['睡'] else 'ㄕ ㄟ 2'); o={}
    for w,p in FIX.items():
        q=[S.get(x) for x in p.split()]
        if len(q)!=len(w) or None in q: print('補充詞沒有這個音',w,p); continue
        o[w]=' '.join(q)
    return o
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
            if c in SOFT: n=re.sub(r'^(z|c|s)h0 ',r'\g<1>0 ',n)
            if not ok(n): bad+=1; n=x
            Y.append(n)
        out[w]=' '.join(Y)
    for w,p in {**PHR,**TAIL,**fixes(base)}.items():
        if ok(p): out[w]=p
        else: print('發音表沒有這個音',w,p)
    # 「一」的變調：後面是四聲唸 yí，其他唸 yì；第一、數數、句尾的「一」不變
    try:
        from lines import L as LN, cards
        import talk, x1
        tx=[(t[0] if isinstance(t,tuple) else t) for A in LN.values() for B in A.values() for t in B]+[t for k,t in cards.items() if not re.match(r'm\d',k)]+[r[1] for c in talk.T for r in talk.rows(c)]+[t for g in x1.GOD for t,_ in x1.god(g)]+[t for _,t,_ in x1.drv()]; num=set('一二三四五六七八九十百千第零')
        for t in tx:
            for i,c in enumerate(t[:-1]):
                n=t[i+1]
                if c!='一' or n not in base or n in num and n not in '百千' or i and t[i-1] in num|{'唯','買','送'} or n=='分' and i and t[i-1] in num: continue
                b=out.get(n,base[n]); tone=b[-1]; k='一'+n
                if ok(b): out[k]=('y0 i2 ' if tone=='4' or n=='個' else 'y0 i4 ')+b
            for i,c in enumerate(t[:-1]):   # 「不」後面是四聲唸ㄅㄨˊ
                n=t[i+1]; b=out.get(n,base.get(n,''))
                if c=='不' and b.endswith('4') and ok(b): out.setdefault('不'+n,'b0 u2 '+b)
    except ImportError: pass
    open(dst,'w',encoding='utf-8').write('\n'.join(f'{w} {p}' for w,p in out.items())+'\n'); return bad
