"""語音包 x1：天神惡魔重錄（每句兩種語氣，隨機播）＋ 12 句預設訊息（每位角色都會唸）"""
# 每位神靈：說話者、音高、語速、特效；台詞照平常說話的斷句寫，一句最多一個逗號。後面兩個字母是兩次錄音用的情緒
E = {'j': 'joy', 'm': 'mad', 's': 'sad', 'y': 'sly', 'w': 'wow', 'n': 'n'}
GOD = {
'buddha': dict(sid=68, pitch=.96, speed=.97, fx='holy', L='放下煩惱就會自在。#nj|善有善報，福氣來囉！#jw|施主別擔心，我來幫你。#nj|心存善念自然有好運。#ny|多做好事，福報就會來。#jn|笑口常開，好運常來！#jw'),
'jesus': dict(sid=58, pitch=.99, speed=1.0, fx='holy', L='不要害怕，我與你同在。#ns|跌倒了沒關係，我扶你起來。#nj|願平安降臨在你家。#nj|凡事都有希望，別放棄！#jn|把重擔交給我吧。#ns|放心往前走，路會越來越寬。#jn'),
'angel': dict(sid=43, pitch=1.12, speed=1.02, fx='holy', L='我聽見你的祈禱了！#jw|別怕，我會守護你。#ns|願星光照亮你的路。#nj|好運送給你，收好喔！#jw|笑一個嘛，好事來了！#jw|跟著光走就對了！#jn'),
'fallen': dict(sid=25, pitch=.96, speed=.98, fx='evil', L='你的好運到此為止了。#ys|這份榮耀歸我了！#my|跟我一起墜落吧。#ys|曾經的光芒都熄滅了。#sy|求我也沒有用喔。#ym|真可惜，差一點點呢。#ys'),
'reaper': dict(sid=74, pitch=.97, speed=.98, fx='evil', L='時候到了，跟我走吧。#yn|你的名字就在我的名單上。#ys|逃到哪裡都沒有用！#my|別緊張，一下子就過去了。#yn|嘿嘿，終於找到你了。#yj|這次輪到你了！#mw'),
'beel': dict(sid=102, pitch=1.0, speed=1.02, fx='evil', L='好香喔，全部給我吃掉！#jm|你的錢聞起來真好吃！#yj|聽見我的蒼蠅大軍了嗎？#yw|還不夠，再多來一點！#mj|我的肚子又餓了啦！#sm|一口就把你吞下去！#my'),
'yama': dict(sid=94, pitch=.97, speed=1.0, fx='evil', L='堂下何人，報上名來！#mw|生死簿上寫得清清楚楚！#mn|做錯事就要受罰！#my|善惡到頭終須有報。#nm|來人啊，把他拿下！#wm|還敢狡辯，罪加一等！#mw'),
}
QC = ['大家好！', '快一點啦', '不要踩我家', '付錢付錢！', '手下留情啊', '運氣也太好', '好險好險', '等我一下', '要不要合作', '我要逆轉了', '太厲害了吧', '再來一局！']
QE = 'j m m y s w w n n j w j'.split()
QT = ['大家好！', '快一點啦！', '不要踩我家！', '付錢付錢！', '手下留情啊！', '運氣也太好了吧！', '好險好險！', '等我一下！', '要不要合作？', '我要逆轉了！', '太厲害了吧！', '再來一局！']   # 唸的時候補上語尾
NAN = ['ta̍k ke hó', 'khah kín leh lah', 'mài ta̍h góan tau', 'hù chînn hù chînn', 'chhiú hā liû chêng ah', 'ūn khì mā siunn hó', 'hó ka chài hó ka chài', 'tán góa chi̍t ē', 'beh ha̍p chok bô', 'góa beh péng chōan ah', 'siunn lī hāi ah lah', 'koh lâi chi̍t kio̍k']
# 車禍的司機「飆哥」：混混大哥，吊兒郎當、愛嗆人。d 是撞到之前喊的，h 是撞到之後探頭講的
DRV = dict(sid=61, pitch=.97, speed=1.06, L='d0|喂，前面的閃邊啦！|my\nd1|別擋路，大哥要過！|mw\nd2|這條路是你開的喔？|ym\nh0|走路不看路，看我喔？|ym\nh1|嘖，我的車漆很貴耶。|sy\nh2|怎樣，不服氣喔？|ym\nh3|哎唷，你自己靠過來的喔。|yj\nh4|看什麼看，沒看過帥哥開車喔！|my\nh5|小擦撞而已啦，別裝了。|yn\nh6|先走啦，我趕著去喝茶。|jy\nh7|下次走路記得帶眼睛喔！|yj')
def drv(): return [(k, t, [E[c] for c in e]) for k, t, e in (x.split('|') for x in DRV['L'].split('\n'))]
ZH = 'man jun jiao yo yue mi gin bao pri jie stu dj cai wang lulu bo shi gu wu ala mer qian fu hong bi fei hai tang'.split(); NN = ['niu', 'ma']
def god(g): return [(x.split('#')[0], [E[k] for k in x.split('#')[1]]) for x in GOD[g]['L'].split('|')]
def web(): return {g: [t for t, _ in god(g)] for g in GOD}
if __name__ == '__main__':
    import json, os; f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'web', 'talk.json'); d = json.load(open(f)); d['god'] = web(); d['drv'] = {k: t for k, t, _ in drv()}; json.dump(d, open(f, 'w'), ensure_ascii=False, separators=(',', ':')); print({g: len(v) for g, v in d['god'].items()})
