"""八位角色的台詞。華語角色直接寫字；台語角色每句是 (漢字字幕, 白話字讀音)"""
V = {  # 說話者編號（女聲 3~57、男聲 58~102，選之前用音高確認過）、音高、語速
 'man': dict(sid=43, g='女', pitch=1.02, speed=1.1), 'jiao': dict(sid=45, g='女', pitch=1.03, speed=1.2), 'yue': dict(sid=8, g='女', pitch=1.0, speed=.97), 'mi': dict(sid=41, g='女', pitch=1.08, speed=1.1),
 'jun': dict(sid=58, g='男', pitch=1.0, speed=1.06), 'yo': dict(sid=91, g='男', pitch=1.02, speed=.88), 'gin': dict(nan=1, g='男', pitch=.84, speed=.98), 'niu': dict(nan=1, g='男', pitch=.96, speed=1.1)}
L = {
'man': dict(start=['大家好，我是小滿，一起玩吧！','開始囉，我今天手氣超好的！'], chi=['吃！好好吃喔！','我要吃這張！'], pon=['碰碰！','碰！嘿嘿，謝謝！'], kong=['槓！嚇到了吧！','槓！再摸一張！'], hu=['胡啦，胡啦！小滿最棒！','哇，我胡了耶！'], zimo=['自摸！耶，我自己摸到的！','哈哈，自摸啦！'], gun=['哎呀，怎麼會是這張啦！','啊，慘了慘了！'], lose=['嗚嗚，再來一次嘛！','不算不算，再一局！'], **{'pass':['我先不要！','過！']}, nice=['好厲害喔！','哇，漂亮！'], think=['嗯，讓我想一下下。','等等喔，快好了。'], last=['我只剩一手了喔！','小心，我快贏囉！'], ting=['聽牌！準備好了沒？','我聽牌囉！'], lie=['嘿嘿，被你發現了！'], call=['抓到你了，你騙人！','我不信，抓！'], bust=['啊，爆掉了！'], safe=['耶，我安全了！'], cover=['嗚，只好蓋牌了。']),
'jun': dict(start=['請多指教，我已經算好了。','開始吧，機率會說話。'], chi=['吃，進度提升。','這張，吃。'], pon=['碰，計算之內。','碰。謝謝。'], kong=['槓，期望值最高。','槓。'], hu=['胡牌。跟我算的一樣。','不好意思，我胡了。'], zimo=['自摸，機率站在我這邊。','自摸。完美。'], gun=['這不在我的計算裡……','糟糕，算錯了。'], lose=['我需要重新建立模型。','下一局會不一樣。'], **{'pass':['過，不划算。','過。']}, nice=['漂亮的一手。','值得學習。'], think=['計算中……','還有一種可能。'], last=['再一手就結束了。','只剩最後一手。'], ting=['聽牌。請小心出牌。','我聽牌了。'], lie=['被你看穿了。'], call=['機率太低，抓。','不可能有這麼多張，抓！'], bust=['爆掉了，運氣問題。'], safe=['我安全了，各位加油。'], cover=['只能蓋牌了。']),
'jiao': dict(start=['快點快點，誰怕誰！','今天我要贏光你們！'], chi=['吃！閃開！','這張我吃了！'], pon=['碰！給我拿來！','碰！別想跑！'], kong=['槓！怕了吧！','槓給你看！'], hu=['胡！通通給我付錢！','哈，胡啦！服不服？'], zimo=['自摸！看到沒有！','自摸啦，全部都要付！'], gun=['可惡！你給我記住！','什麼？居然放槍！'], lose=['氣死我了，再來！','剛剛那局不算啦！'], **{'pass':['哼，不要！','過啦！']}, nice=['還不錯嘛！','喔，有兩下子！'], think=['吵死了，我在想啦！','別催我！'], last=['準備投降吧，剩最後一手！','我要贏啦！'], ting=['聽牌！看誰敢亂打！','聽牌啦，都給我小心！'], lie=['怎樣，不行喔！'], call=['騙誰啊，抓！','少來，給我掀開！'], bust=['吼，又爆掉！'], safe=['哈，我先走一步！'], cover=['可惡，蓋牌！']),
'yo': dict(start=['啊，要開始了嗎？','好睏喔，打一局再睡。'], chi=['吃，當宵夜。','那我吃囉。'], pon=['碰，好累。','碰一下好了。'], kong=['槓，吵醒我了。','喔，是槓耶。'], hu=['咦，我胡了耶。','胡了，可以睡了嗎？'], zimo=['自摸，睡一覺就有了。','欸，自己摸到了。'], gun=['啊，手滑了。','哎，打錯張了。'], lose=['沒關係，我先睡一下。','輸了，晚安。'], **{'pass':['過，晚安。','不要好了。']}, nice=['好強喔。','哇，醒了。'], think=['呼，啊，換我了？','嗯，好難喔。'], last=['好像快贏了？','剩最後一手耶。'], ting=['那個，我聽牌了。','聽牌，好像是。'], lie=['欸，這樣也被抓到。'], call=['怪怪的，抓。','我覺得是假的。'], bust=['啊，爆掉了。'], safe=['安全了，我去睡囉。'], cover=['蓋牌好了。']),
'yue': dict(start=['各位好，今晚請手下留情。','泡壺茶，慢慢打。'], chi=['吃，謝謝款待。','這張，我就收下了。'], pon=['碰，這張我要了。','碰。承讓。'], kong=['槓，獻醜了。','開槓，借過一下。'], hu=['胡了，真是不好意思呢。','胡牌，多謝各位。'], zimo=['自摸，月亮都在幫我。','自摸。呵呵，好兆頭。'], gun=['哎呀，是我大意了。','這張，打錯了呢。'], lose=['願賭服輸，下一局再請教。','今晚月色不太好。'], **{'pass':['先讓你們。','過。']}, nice=['真是好牌。','佩服，佩服。'], think=['容我想想。','這一步，要緊呢。'], last=['就差最後一手囉。','各位，要小心喔。'], ting=['我聽牌了，各位小心。','聽牌。請多擔待。'], lie=['呵呵，開個玩笑而已。'], call=['這位客官，掀開看看吧。','我不相信，抓。'], bust=['可惜，爆掉了。'], safe=['我先告退，各位慢慢玩。'], cover=['只好先蓋一張。']),
'mi': dict(start=['喵！糯米來打牌了！','喵嗚，今天要贏小魚乾！'], chi=['吃，喵！','喵，這張好香！'], pon=['碰碰，喵！','碰！喵嗚！'], kong=['槓！喵嗚！','喵，開槓！'], hu=['胡了喵！小魚乾拿來！','喵哈哈，胡牌了！'], zimo=['自摸喵！我的肉球最厲害！','自摸！喵喵喵！'], gun=['喵？打錯了喵！','喵嗚，完蛋了！'], lose=['哼，糯米要去曬太陽了。','喵嗚，不玩了啦！'], **{'pass':['不要喵。','過，喵。']}, nice=['厲害喵！','喵，好牌！'], think=['喵，在想了在想了。','喵嗚，等一下。'], last=['喵，只剩一手了！','快贏了喵！'], ting=['聽牌喵！','喵，糯米聽牌了！'], lie=['喵喵喵，聽不懂喵！'], call=['騙貓喔，抓！','喵，抓到你了！'], bust=['喵，爆掉了！'], safe=['喵，糯米安全了！'], cover=['喵嗚，蓋牌。']),
'gin': dict(start=[('來來來，坐坐坐，開桌囉！','lâi lâi lâi chē chē chē khui toh lo'),('少年的，今仔日來輸贏！','siàu liân ê kin á ji̍t lâi su iân')], chi=[('食！我無客氣囉！','chia̍h góa bô kheh khì lo'),('這張，食落去！','chit tiun chia̍h lo̍h khì')], pon=[('碰！','phòng'),('碰！多謝多謝！','phòng to siā to siā')], kong=[('槓！薑是老的較薟！','kǹg kiun sī lāu ê khah hiam'),('槓落去！','kǹg lo̍h khì')], hu=[('胡啦！承讓承讓！','ô͘ lah sêng niū sêng niū'),('哈，胡牌囉！','ha ô͘ pâi lo')], zimo=[('自摸！老骨頭猶真勇！','chū bong lāu kut thâu iáu chin ióng'),('自摸啦！攏總提來！','chū bong lah lóng chóng the̍h lâi')], gun=[('哎唷，目睭花去！','ai ioh ba̍k chiu hoe khì'),('害啊，拍毋著去！','hāi ah phah m̄ tio̍h khì')], lose=[('今仔日手氣無好，啉茶閣來！','kin á ji̍t chhiú khì bô hó lim tê koh lâi')], **{'pass':[('免緊，免緊。','bián kín bián kín'),('過。','kòe')]}, nice=[('少年的，有夠𠢕！','siàu liân ê ū kàu gâu')], think=[('予我看一下。','hō͘ góa khòan chi̍t ē'),('莫催，莫催。','mài chhui mài chhui')], last=[('賰一手爾爾囉！','chhun chi̍t chhiú niā niā lo')], ting=[('聽牌囉！','thian pâi lo'),('我聽牌啊，恁細膩！','góa thian pâi ah lín sè jī')], lie=[('哎，騙恁袂過。','ai phiàn lín bē kòe')], call=[('掠！你騙人！','lia̍h lí phiàn lâng')], bust=[('害啊，爆去！','hāi ah pia̍k khì')], safe=[('我安全啊！','góa an choân ah')], cover=[('無法度，崁牌。','bô hoat tō͘ khàm pâi')]),
'niu': dict(start=[('我是鐵牛，逐家好！','góa sī thih gû ta̍k ke hó'),('來喔，開始喔！','lâi oh khai sí oh')], chi=[('食！腹肚當枵！','chia̍h pak tó͘ tng iau'),('食啦！','chia̍h lah')], pon=[('碰！','phòng'),('碰！有夠大聲！','phòng ū kàu tōa sian')], kong=[('槓！我力頭飽！','kǹg góa la̍t thâu pá'),('槓啦！','kǹg lah')], hu=[('哈哈！我胡啊！','ha ha góa ô͘ ah'),('胡啦！有夠爽快！','ô͘ lah ū kàu sóng khoài')], zimo=[('自摸！我家己來！','chū bong góa ka kī lâi'),('自摸啦！','chū bong lah')], gun=[('害啊，我闖禍啊！','hāi ah góa chhòng hō ah'),('哎唷喂啊！','ai ioh ôe ah')], lose=[('無要緊，我請逐家啉茶！','bô iàu kín góa chhián ta̍k ke lim tê')], **{'pass':[('我無愛！','góa bô ài'),('過啦！','kòe lah')]}, nice=[('你真𠢕！','lí chin gâu')], think=[('我頭殼拍結啊。','góa thâu khak phah kat ah'),('等一下，等一下。','tán chi̍t ē tán chi̍t ē')], last=[('我欲贏啊！賰一手！','góa beh iân ah chhun chi̍t chhiú')], ting=[('聽牌啊！','thian pâi ah'),('我聽牌囉，細膩喔！','góa thian pâi lo sè jī oh')], lie=[('我毋捌講白賊啦。','góa m̄ bat kóng pe̍h chha̍t lah')], call=[('騙痟的，掠！','phiàn siáu ê lia̍h')], bust=[('爆去啊！','pia̍k khì ah')], safe=[('我先來去囉！','góa seng lâi khì lo')], cover=[('崁一張。','khàm chi̍t tiun')]),
}
# ---------- 情緒：開心大笑、嘲諷、大哭、生氣、翻桌、懊悔；暗棋：吃子、連吃、翻到寶 ----------
E={
'man':dict(laugh=['哈哈哈，笑死我了啦！','耶，太爽了啦！'],taunt=['欸，你是不是在放水啊？','就這樣喔？再練練啦！'],cry=['嗚嗚嗚，你們都欺負我啦！'],mad=['齁，真的很煩欸！'],flip=['不玩了啦！翻桌！'],regret=['啊，我剛剛幹嘛這樣打啦！'],eat=['吃掉你！','嘿嘿，好吃！'],combo=['再吃，再吃！','停不下來啦！'],flop=['翻翻看喔！'],oops=['哎唷，翻到不該翻的啦！']),
'jun':dict(laugh=['呵呵，完全在我的預料之中。','哈哈，漂亮。'],taunt=['這種打法，勝率大概只有兩成。','你確定有在算牌嗎？'],cry=['我的模型，全部歸零了。'],mad=['請不要干擾我的計算，謝謝。'],flip=['這個結果不合理！我不接受！'],regret=['早知道，剛剛就該選另外一張。'],eat=['這顆，我收下了。','交換划算，吃。'],combo=['連續最佳解。','還沒結束喔。'],flop=['翻這顆，機率最高。'],oops=['嗯，這是小機率事件。']),
'jiao':dict(laugh=['哈哈哈哈！爽啦！','笑死，這樣也行喔！'],taunt=['會不會打啊你？回家練啦！','怎樣，怕了喔？'],cry=['氣到我都要哭了啦！'],mad=['你再講一次試試看！','吼，氣死我了！'],flip=['老娘不玩了！給我翻桌！'],regret=['可惡，我手怎麼這麼賤啦！'],eat=['給我吃掉！','滾啦！'],combo=['全部都給我吃光光！','還有誰！'],flop=['開啦，怕什麼！'],oops=['靠，什麼爛棋啦！']),
'yo':dict(laugh=['哈，哈，好好笑喔。'],taunt=['欸，我閉著眼睛都會贏耶。','你要不要先去睡一下？'],cry=['嗚，我想回家睡覺。'],mad=['很吵欸，讓我睡啦。'],flip=['啊，好煩喔，翻桌好了。'],regret=['唉，剛剛應該不要打瞌睡的。'],eat=['那就吃囉。','嗯，好吃。'],combo=['欸，還可以再吃耶。','吃到飽。'],flop=['隨便翻一顆好了。'],oops=['啊，好像翻錯了。']),
'yue':dict(laugh=['呵呵呵，今晚手氣真好。','哎呀，真是太有趣了。'],taunt=['這位客官，您是來送錢的嗎？','需要我讓您幾手嗎？'],cry=['人家，真的好傷心喔。'],mad=['我可是會生氣的喔。'],flip=['夠了！這桌，不要也罷！'],regret=['唉，一步錯，步步錯。'],eat=['這顆棋，我就收下了。','失禮了。'],combo=['一口氣，全部帶走。','還沒完喔。'],flop=['讓我看看，是什麼好東西。'],oops=['哎呀，運氣差了一點。']),
'mi':dict(laugh=['喵哈哈哈！太好笑了喵！'],taunt=['你打得比貓還爛喵！','略略略，抓不到我喵！'],cry=['喵嗚嗚嗚，小魚乾沒有了啦！'],mad=['喵！不要摸我尾巴！'],flip=['喵啊！糯米要把桌子掀掉！'],regret=['喵嗚，爪子滑掉了啦。'],eat=['啊姆！吃掉喵！','好吃喵！'],combo=['再一口，再一口喵！','吃到飽喵！'],flop=['這是什麼，翻開來喵！'],oops=['喵？好像怪怪的。']),
'gin':dict(laugh=[('哈哈哈，有夠歡喜！','ha ha ha ū kàu hoan hí')],taunt=[('少年的，你猶太幼齒啦！','siàu liân ê lí iáu thài iù khí lah'),('閣轉去練十年啦！','koh tńg khì liān cha̍p nî lah')],cry=[('哎唷，我的心肝足疼的！','ai ioh góa ê sim koann chiok thiànn ê')],mad=[('你莫惹我受氣喔！','lí mài jiá góa siū khì oh')],flip=[('毋耍啊啦！掀桌啦！','m̄ sńg ah lah hian toh lah')],regret=[('早知影就莫拍彼張！','chá chai iánn tō mài phah hit tiun')],eat=[('食落去！','chia̍h lo̍h khì')],combo=[('閣食！閣食！','koh chia̍h koh chia̍h')],flop=[('掀開看覓！','hian khui khoànn māi')],oops=[('害啊，掀毋著去！','hāi ah hian m̄ tio̍h khì')]),
'niu':dict(laugh=[('哈哈哈，爽啦！','ha ha ha sóng lah')],taunt=[('你是咧拍啥物啦！','lí sī leh phah siánn mih lah')],cry=[('嗚，我好傷心喔！','u góa chin siong sim oh')],mad=[('我起火囉！','góa khí hóe lo')],flip=[('翻桌啦！無欲耍啊！','péng toh lah bô beh sńg ah')],regret=[('哎唷，我哪會遮爾戇啦！','ai ioh góa ná ē chiah nī gōng lah')],eat=[('食！','chia̍h'),('好食！','hó chia̍h')],combo=[('攏總食了了！','lóng chóng chia̍h liáu liáu')],flop=[('掀！','hian')],oops=[('啊，歹勢啦！','ah pháinn sè lah')])}
for c in E: L[c].update(E[c])
# ---------- 報牌 ----------
ZN='一二三四五六七八九'; MJT=[n+'萬' for n in ZN]+[n+'筒' for n in ZN]+[n+'條' for n in ZN]+['東風','南風','西風','北風','紅中','發財','白板','補花']
MJT[10]='二筒'; R=['A','二','三','四','五','六','七','八','九','十','J','Q','K']; RS=['欸斯','二','三','四','五','六','七','八','九','十','勾','皮蛋','老K']; SU=['梅花','方塊','紅心','黑桃']
XQ='帥仕相俥傌炮兵將士象車馬包卒'; XS=['紅'+x for x in '帥仕相車馬炮兵']+['黑'+x for x in '將士象車馬包卒']
B5=['順子','葫蘆','鐵支','同花順']
cards={}
for i,t in enumerate(MJT): cards[f'm{i}']=t
for c in range(52): cards[f'c{c}']=SU[c&3]+RS[c>>2]
for r in range(13): cards[f'p{r}']='一對'+RS[r]
for n in range(1,8):
    for r in range(13): cards[f'n{n}_{r}']='一兩三四五六七'[n-1]+'張'+RS[r]
for i,t in enumerate(B5): cards[f'b{i}']=t+'！'
for i,t in enumerate(XS): cards[f'x{i}']=t
for k,t in dict(hit='要牌',stay='停牌',dbl='加倍',draw='抽一張',bj='二十一點！').items(): cards[k]=t
# 台語
NB=['it','jī','sam','sù','ngó͘','lio̍k','chhit','pat','kiú']; NT=['it','nn̄g','san','sì','gō͘','la̍k','chhit','peh','káu']
TR=['ē sù','jī','san','sì','gō͘','la̍k','chhit','peh','káu','cha̍p','kau','khu ín','lāu khe']; TS=['môe hoe','hong tè','âng sim','o͘ thô']; TX=['sòe','sū','siòng','ku','bé','phàu','peng','chiong','sū','chhiūn','ku','bé','phàu','chut']
tw={}
for i in range(9): tw[f'm{i}']=NB[i]+' bān'; tw[f'm{9+i}']=NT[i]+' tông'; tw[f'm{18+i}']=NT[i]+' tiâu'
for i,t in enumerate(['tang hong','lâm hong','sai hong','pak hong','hông tiong','hoat châi','pe̍h pán','pó͘ hoe']): tw[f'm{27+i}']=t
for c in range(52): tw[f'c{c}']=TS[c&3]+' '+TR[c>>2]
for r in range(13): tw[f'p{r}']='chi̍t tùi '+TR[r]
for n in range(1,8):
    for r in range(13): tw[f'n{n}_{r}']=['chi̍t','nn̄g','san','sì','gō͘','la̍k','chhit'][n-1]+' tiun '+TR[r]
for i,t in enumerate(['sūn á','hô͘ lô͘','thih ki','tông hoe sūn']): tw[f'b{i}']=t
for i,t in enumerate(TX): tw[f'x{i}']=('âng ' if i<7 else 'o͘ ')+t
tw.update(hit='koh chi̍t tiun',stay='án ne tō hó',dbl='ka pōe',draw='thiu chi̍t tiun',bj='jī it tiám')
