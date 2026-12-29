/* ============================================================
   翻頁教學（3.37）：每一種遊戲一本小書，重用說明書的翻頁引擎
   ・上半頁是滿版的真實畫面（tools/tut_shots.py 真的開一局拍的），下半頁是一兩句話
   ・圖上的紅圈可以點：點了會換到下一步；不點的話，虛擬手指會自己示範
   ・第一次玩某一種遊戲會自動打開，之後在「⋯ → 遊戲說明」看
   ============================================================ */
const TSH = __TUT__;   /* {名稱: {s: 圖片, b: 重點框（百分比）}}，寬高比都是 412:494 */
const TUT = {
  /* 牌：'s3 h10 dA'；c 梅花 d 方塊 h 紅心 s 黑桃，J1 小王 J2 大王 */
  C: x => x.split(' ').map(q => q === 'J1' ? 53 : q === 'J2' ? 52 : ({A: 1, J: 11, Q: 12, K: 13}[q.slice(1)] || +q.slice(1)) * 4 - 4 + 'cdhs'.indexOf(q[0])),
  pc: x => TUT.C(x).map(c => CARD.html(c === 53 ? 54 : c === 52 ? 53 : c, {c: 'mini'})).join(''),
  mj: x => x.split(' ').map(q => { const n = +q[0] - 1, t = q[1]; return TL.html(t === 'm' ? n : t === 'p' ? 9 + n : t === 's' ? 18 + n : 27 + n, {c: 'xs'}); }).join(''),
  xq: x => [...x].map(q => q === '>' ? '<u>›</u>' : q === '_' ? '<s></s>' : CARD.ches(XM.N.indexOf(q), {c: 'sm'})).join(''),
  go: x => `<span class="tuG">${[...x].map(q => `<i class="${{x: 'k', o: 'w', '*': 'n'}[q] || ''}"></i>`).join('')}</span>`,
  /* 棋子圖：a: 鬥獸棋、b: 陸軍棋（數字是種類，> 是箭頭，藍方加 12／8） */ bp: (k, x) => x.split(' ').map(q => q === '>' ? '<u>›</u>' : `<img class="tuB ${k}" alt="" src="${BD.img(k, +q)}">`).join(''),
  tx: x => `<b class="tuW">${x}</b>`,
  /* 變色牌：顏色 r y g b ＋ 0–9、s 跳過、v 迴轉、t 加二；w 變色、W 變色+4。牌九：骨牌的名字 */ un: x => x.split(' ').map(q => UNA.html(UN.TY.indexOf(q === 'w' ? 52 : q === 'W' ? 53 : 'rygb'.indexOf(q[0]) * 13 + ({s: 10, v: 11, t: 12}[q[1]] ?? +q[1])), {c: 'mini'})).join(''),
  pj: x => { const u = {}; return x.split(' ').map(q => { const L = PJ.TY.map((t, i) => PJ.T[t][2] === q ? i : -1).filter(i => i >= 0), i = u[q] = (u[q] ?? -1) + 1; return PJA.html(L[i]); }).join(''); },
  /* 一格圖案：字首決定種類 */
  g: a => { const [k, x] = [a.slice(0, 2), a.slice(2)]; return {'p:': TUT.pc, 'm:': TUT.mj, 'x:': TUT.xq, 'g:': TUT.go, 't:': TUT.tx, 'a:': x => TUT.bp('jg', x), 'b:': x => TUT.bp('jq', x), 'u:': TUT.un, 'j:': TUT.pj}[k](x); },
  /* s 圖（一張或一串）、t 標題、x 說明（可以每張圖一句）、p 對照表 [名稱, 圖案, 備註]、q 測驗 */
  D: {
    te: {o: ['每翻一次公牌，就再下注一輪', '「提示」會告訴你現在的勝率', '純遊戲籌碼，不能換錢'], P: [
      {s: ['te_0'], t: '湊出最大的五張', x: '每人兩張底牌，桌上最多翻五張公牌，挑最好的五張來比。'},
      {t: '牌型大小', x: '從上到下，越上面越大。', p: [['同花順', 'p:h5 h6 h7 h8 h9'], ['鐵支', 'p:sK hK dK cK d3'], ['葫蘆', 'p:sQ hQ dQ c8 d8'], ['同花', 'p:s2 s6 s9 sJ sA'], ['順子', 'p:d4 s5 h6 c7 s8'], ['三條', 'p:s7 h7 d7 cK d2'], ['兩對', 'p:sJ hJ d5 c5 dA'], ['一對', 'p:sA hA d9 c6 d3']]},
      {s: ['te_1'], t: '過牌、跟注、棄牌', x: '沒人下注可以「過牌」；有人下注就要「跟注」，牌不好就「棄牌」。'},
      {s: ['te_2'], t: '下注', x: '拉桿調金額，再按「下注」。其他人都棄牌，你就直接贏。'},
      {q: '哪一手比較大？', A: ['p:s2 s6 s9 sJ sA', 'p:d4 s5 h6 c7 s8'], ok: 0, y: '同花比順子大。'}]},
    b2: {o: ['三家都過，就由你重新領牌', '壓不過就按「過」', '開局可以選「三條」等特殊規則'], P: [
      {s: ['b2_0'], t: '先出完就贏', x: '四個人各 13 張。拿到梅花 3 的人先出，後面每一手都要更大。'},
      {t: '能出的牌型', x: '要跟著出一樣的牌型。鐵支、同花順什麼都能壓。', p: [['單張', 'p:s8'], ['對子', 'p:h9 s9'], ['順子', 'p:d4 s5 h6 c7 s8'], ['葫蘆', 'p:sQ hQ dQ c8 d8'], ['鐵支', 'p:sK hK dK cK d3'], ['同花順', 'p:h5 h6 h7 h8 h9']]},
      {t: '2 最大，3 最小', x: '越右邊越大。點數一樣，就比花色。', p: [['點數', 'p:s3 s10 sK sA s2'], ['花色', 'p:c7 d7 h7 s7']]},
      {s: ['b2_1', 'b2_2', 'b2_3'], t: '出牌', x: ['點要出的牌，牌會升起來。', '再按「出牌」。', '壓過去了，換下一家。']},
      {q: '桌上是一對 9，哪一組能出？', A: ['p:d8 s8', 'p:cJ hJ', 'p:s2'], ok: 1, y: '張數要一樣，而且要更大。'}]},
    dz: {o: ['王炸最大，炸彈能壓其他牌型', '每出一次炸彈，分數加倍', '農民是同一隊，要互相幫忙'], P: [
      {s: ['dz_0'], t: '一個地主，兩個農民', x: '地主先出完就贏；任何一個農民先出完，兩個農民一起贏。'},
      {s: ['dz_1', 'dz_2'], t: '叫地主', x: ['牌好就叫分，叫最高的人當地主。', '你是地主！多拿三張底牌，而且先出。']},
      {t: '能出的牌型', x: '3 最小，2 比 A 大，再來是小王、大王。', p: [['三帶一', 'p:s7 h7 d7 c4'], ['順子', 'p:s5 h6 d7 c8 s9', '至少五張'], ['連對', 'p:s5 h5 d6 c6 s7 h7', '至少三對'], ['飛機', 'p:s8 h8 d8 s9 h9 d9', '連續三條'], ['炸彈', 'p:sJ hJ dJ cJ'], ['王炸', 'p:J1 J2']]},
      {q: '桌上是一對 K，哪一組能壓？', A: ['p:sQ hQ', 'p:s2', 'p:s4 h4 d4 c4'], ok: 2, y: '炸彈什麼牌型都能壓。'}]},
    ts: {o: ['三墩都贏一個人叫「打槍」，分數加倍', '有特殊牌型可以直接「報到」', '「提示」會幫你排好，再按換另一種'], P: [
      {s: ['ts_0'], t: '分成三墩來比', x: '13 張分成頭墩 3 張、中墩 5 張、尾墩 5 張，一墩一墩比大小。'},
      {s: ['ts_1', 'ts_2', 'ts_3'], t: '排牌', x: ['先點一張牌。', '再點另一張，兩張就交換。', '尾墩最大、頭墩最小，就按「排好了」。']},
      {t: '牌型大小', x: '從上到下，越上面越大。', p: [['同花順', 'p:h5 h6 h7 h8 h9'], ['鐵支', 'p:sK hK dK cK d3'], ['葫蘆', 'p:sQ hQ dQ c8 d8'], ['同花', 'p:s2 s6 s9 sJ sA'], ['順子', 'p:d4 s5 h6 c7 s8'], ['三條', 'p:s7 h7 d7 cK d2'], ['兩對', 'p:sJ hJ d5 c5 dA'], ['一對', 'p:sA hA d9 c6 d3']]},
      {q: '同花應該放在哪一墩？中墩是順子。', A: ['t:頭墩', 't:尾墩'], ok: 1, y: '同花比順子大，要放在最大的尾墩。'}]},
    br: {o: ['每副 13 墩，成約才有分', '同伴是電腦又由他當莊時，換你幫他打', '「提示」會說明叫牌的理由'], P: [
      {s: ['br_0'], t: '和對家同一隊', x: '每人出一張，最大的贏一墩。隊伍要贏到自己喊的墩數。'},
      {s: ['br_1', 'br_2', 'br_3'], t: '叫牌', x: ['先選王牌花色，或選「無王」。', '數字加 6 就是要贏的墩數。', '輪流叫，最高的當王牌。']},
      {s: ['br_4', 'br_5'], t: '出牌', x: ['有同花色就要跟，變暗的不能出。', '沒有同花色時，可以用王牌切。']},
      {t: '算牌力', x: '加起來 12 點以上，就可以開叫。', p: [['4 點', 'p:sA'], ['3 點', 'p:sK'], ['2 點', 'p:sQ'], ['1 點', 'p:sJ']]},
      {q: '王牌是 ♠，先出 ♥。哪張贏？', A: ['p:hA', 'p:s2', 'p:dK'], ok: 1, y: '王牌再小，也比其他花色大。'}]},
    s7: {o: ['蓋牌的點數最少，就是贏家', 'A 算 1 分，K 算 13 分', '握住關鍵牌，可以卡住別人'], P: [
      {s: ['s7_0'], t: '從 7 往兩邊接', x: '拿到黑桃 7 的人先出。每種花色都從 7 開始接。'},
      {s: ['s7_1', 's7_2', 's7_3'], t: '出牌', x: ['發亮的牌可以出，點一下。', '再按「出牌」。', '接上去了，換下一家。']},
      {s: ['s7_4'], t: '接不上就蓋牌', x: '選一張蓋起來。點數越小，損失越少。'},
      {q: '紅心排到 5 到 9，哪張能接？', A: ['p:h4', 'p:hJ', 'p:s10'], ok: 0, y: '同花色，而且要緊接著兩端。'}]},
    bj: {o: ['莊家不到 17 點一定要補牌', '「加倍」後只能再拿一張', '純遊戲籌碼，不能換錢'], P: [
      {s: ['bj_0'], t: '越接近 21 越好', x: '超過 21 就爆掉。J、Q、K 算 10，A 算 1 或 11。'},
      {s: ['bj_1'], t: '先押籌碼', x: '選這一局要押多少，就會開始發牌。'},
      {s: ['bj_2', 'bj_3', 'bj_4'], t: '要牌或停牌', x: ['點數小，按「要牌」。', '夠大了，按「停牌」。', '莊家補完牌，直接比大小。']},
      {t: '贏更多的牌', x: '莊家也是黑傑克就算平手。', p: [['黑傑克', 'p:sA hK', '贏 1.5 倍'], ['過五關', 'p:s2 h3 d4 c5 s6', '贏 2 倍']]},
      {q: 'A 加 6 是幾點？', A: ['t:7', 't:17', 't:7 或 17'], ok: 2, y: 'A 可以當 1，也可以當 11。'}]},
    n9: {o: ['出完會自動補一張', '沒有牌能出就淘汰，留到最後的贏', '大點數早點丟，功能牌留到後面'], P: [
      {s: ['n9_0'], t: '別讓總數超過 99', x: '輪流出一張，把點數加上去。沒牌可出就淘汰。'},
      {t: '功能牌', x: '其他的牌照點數加。', p: [['4', 'p:s4', '迴轉'], ['5', 'p:s5', '指定下一個人'], ['10', 'p:s10', '加或減 10'], ['J', 'p:sJ', '過'], ['Q', 'p:sQ', '加或減 20'], ['K', 'p:sK', '直接變 99'], ['♠A', 'p:sA', '歸零']]},
      {s: ['n9_1', 'n9_2', 'n9_3'], t: '出功能牌', x: ['點一張 10。', '可以選加或減，這次選減。', '總數變小，安全了。']},
      {q: '總數 95，哪張能出？', A: ['p:h7', 'p:dJ', 'p:c9'], ok: 1, y: 'J 是「過」，總數不變。'}]},
    hd: {o: ['紅色牌才有分，A 最多', '超過標準分就贏，不到就輸', '每一局結束會自動算分'], P: [
      {s: ['hd_0'], t: '湊成 10 就收走', x: '用手上一張配桌上一張，兩張都歸你。'},
      {t: '怎麼配', x: '10、J、Q、K 要配一樣的。', p: [['湊 10', 'p:hA s9', 'A＋9'], ['湊 10', 'p:d3 c7', '3＋7'], ['湊 10', 'p:h5 s5', '5＋5'], ['一樣', 'p:dK cK', 'K＋K']]},
      {s: ['hd_1', 'hd_2', 'hd_3', 'hd_4'], t: '收牌', x: ['點一張能配的牌。', '桌上能收的會亮起來。', '再按「收走」。', '接著自動翻一張，能配也會收。']},
      {t: '分數', x: '紅色才算分，只有黑桃 A 例外。', p: [['20 分', 'p:hA dA'], ['10 分', 'p:h9 d10 hJ dQ hK'], ['照點數', 'p:h2 d5 h8'], ['30 分', 'p:sA']]},
      {q: '手上是紅心 3，能收哪張？', A: ['p:s3', 'p:c7', 'p:dK'], ok: 1, y: '3 加 7 剛好是 10。'}]},
    ht: {o: ['J 是 11，Q 是 12，K 是 13', '拍到圓圈外面也算拍錯', '手牌先出完的人贏'], P: [
      {s: ['ht_1'], t: '一樣就拍', x: '翻牌時依序喊 1 到 13。牌和喊的數字一樣，馬上拍圓圈。'},
      {s: ['ht_2'], t: '最慢的收牌', x: '最慢拍的人收走整堆牌。不一樣卻拍了，也要收牌。'},
      {q: '喊「8」的時候，翻出哪張要拍？', A: ['p:h9', 'p:s8', 'p:dQ'], ok: 1, y: '不管花色，只看點數。'}]},
    om: {o: ['手牌先丟完的人就安全', '抽牌前，看看對手的表情', '被抽之前，可以先打亂自己的牌'], P: [
      {s: ['om_0'], t: '別留下鬼牌', x: '輪流抽一張，成對就丟。最後手上有鬼牌的人輸。'},
      {s: ['om_1', 'om_2', 'om_3'], t: '抽一張', x: ['點一張對手的牌。', '再點一次，抽過來。', '成對會自動丟掉。']},
      {q: '手上有紅心 K，抽到哪張能丟？', A: ['p:dK', 'p:hQ', 'p:J2'], ok: 0, y: '點數一樣就是一對。'}]},
    lb: {o: ['後面的人要喊同一個點數', '抓錯了，整堆牌換你收', '最先出完的人贏'], P: [
      {s: ['lb_0'], t: '蓋牌喊點數', x: '牌蓋著出，喊的可以是真的，也可以騙人。'},
      {s: ['lb_1', 'lb_2'], t: '出牌', x: ['先選要出的牌。', '選要喊的點數，再按下去。']},
      {s: ['lb_3', 'lb_4'], t: '抓', x: ['覺得他說謊，就按「抓」。', '抓對了，他收牌，換你領牌。']},
      {q: '他喊「三張 8」，你手上有兩張 8。', A: ['t:一定說謊', 't:可能是真的'], ok: 0, y: '一副牌只有四張 8，加起來超過了。'}]},
    mj: {o: ['只有上家打的牌能「吃」', '花牌會自動補一張', '台數可以在「完整規則」查'], P: [
      {s: ['mj_0'], t: '五組加一對', x: '每人 16 張，輪流摸一張、打一張，先湊好就胡牌。'},
      {t: '什麼是一組', x: '順子要同一種花色，字牌不能排順子。', p: [['順子', 'm:3m 4m 5m'], ['刻子', 'm:7p 7p 7p'], ['槓', 'm:5z 5z 5z 5z'], ['一對', 'm:2s 2s']]},
      {s: ['mj_1', 'mj_2'], t: '打牌', x: ['點一張用不到的牌。', '再按「打出」。']},
      {s: ['mj_3', 'mj_4'], t: '碰', x: ['別人打出你有兩張的牌，可以碰。', '三張擺到旁邊，再打一張出去。']},
      {t: '胡牌長這樣', x: '五組加一對，一共 17 張。', p: [['', 'm:1m 2m 3m'], ['', 'm:4p 5p 6p'], ['', 'm:7s 8s 9s'], ['', 'm:6z 6z 6z'], ['', 'm:5m 5m 5m'], ['', 'm:9p 9p']]},
      {q: '手上有 3、4 條，還缺哪張？', A: ['m:5s', 'm:7s', 'm:5z'], ok: 0, y: '2 條或 5 條都能湊成順子。'}]},
    xm: {o: ['上家打的棋可以吃，兵卒可以碰', '自摸三家付，放槍的人自己付', '32 顆摸完沒人胡就是流局'], P: [
      {s: ['xm_0'], t: '湊滿 5 顆就胡', x: '每人 4 顆，輪流摸一顆、打一顆。'},
      {t: '一組加一對', x: '面子要同顏色。', p: [['面子', 'x:將士象'], ['面子', 'x:俥傌炮'], ['面子', 'x:兵兵兵'], ['一對', 'x:車車'], ['一對', 'x:帥將', '帥配將']]},
      {s: ['xm_1', 'xm_2'], t: '打棋', x: ['點一顆用不到的棋。', '再按「打出」。']},
      {s: ['xm_3'], t: '胡牌', x: '別人打出你缺的那顆，按「胡」就贏了。'},
      {q: '哪一組是面子？', A: ['x:將士車', 'x:車馬包', 'x:俥馬炮'], ok: 1, y: '車馬包同顏色才算。'}]},
    dk: {o: ['吃光對方，或讓對方動不了就贏', '兵卒可以吃將帥，將帥吃不了兵卒', '開局可以選連吃、車直衝'], P: [
      {s: ['dk_0'], t: '翻棋、走棋、吃棋', x: '每次只能做一件事。先翻出的顏色就是你的。'},
      {s: ['dk_1', 'dk_2'], t: '翻一顆', x: ['點一顆蓋著的棋。', '翻開了，換對方。']},
      {s: ['dk_3', 'dk_4', 'dk_5'], t: '吃棋', x: ['點自己的棋。', '再點旁邊能吃的棋。', '吃掉了！']},
      {t: '大小', x: '左邊最大，同級可以互吃。', p: [['', 'x:帥仕相俥傌炮兵'], ['兵', 'x:兵>將', '可以吃將'], ['炮', 'x:炮士>卒', '隔一顆才能吃']]},
      {q: '哪一顆能吃黑將？', A: ['x:兵', 'x:俥', 'x:仕'], ok: 0, y: '兵能吃將，帥也可以。'}]},
    gm: {o: ['先下的人有優勢，可以選禁手規則', '禁手的位置會標紅色 ✕', '「提示」會說明哪裡最好'], P: [
      {s: ['gm_0'], t: '五顆連成一線', x: '黑棋先下，輪流放一顆。直、橫、斜都可以。'},
      {s: ['gm_1', 'gm_2', 'gm_3'], t: '落子', x: ['點想下的位置。', '再按「落子」。', '下好了，換對手。']},
      {t: '看懂棋形', x: '看到活三就要小心。', p: [['活三', 'g:_xxx_', '再一顆變活四'], ['活四', 'g:_xxxx_', '擋不住'], ['衝四', 'g:oxxxx_', '只剩一個洞']]},
      {q: '白棋該下哪裡？', h: 'g:oxxxx*', A: ['t:綠色那一格', 't:別的地方'], ok: 0, y: '不擋的話，黑棋下一手就贏了。'}]},
    cc: {o: ['自己和別人的棋子都能跳過去', '被跳過的棋子不會被吃掉', '最後面的棋子不要落單'], P: [
      {s: ['cc_0'], t: '走到對面', x: '十顆棋子，先全部走進對面的角落就贏。'},
      {s: ['cc_1', 'cc_2', 'cc_3'], t: '連續跳', x: ['點一顆棋子。', '亮點是能去的地方，星星最好。', '一次跳了好幾格！']},
      {t: '走和跳', x: '連跳可以一直跳，也可以隨時停。', p: [['走', 'g:x*', '旁邊的空洞'], ['跳', 'g:xo*', '隔一顆棋子'], ['不能', 'g:xoo_', '隔兩顆不行']]},
      {q: '哪一種可以跳過去？', A: ['g:xo_', 'g:xoo_'], ok: 0, y: '中間剛好一顆，後面要是空的。'}]},
    jg: {o: ['先走進對方獸穴，或吃光對方就贏', '踩進對方陷阱，誰都能吃你', '獅子和老虎可以跳過河'], P: [
      {s: ['jg_0'], t: '闖進對方的獸穴', x: '雙方各八隻動物，一次走一格，不能斜走。'},
      {t: '大小', x: '大的吃小的，一樣大也能吃。只有老鼠能吃大象。', p: [['', 'a:7 6 5 4'], ['', 'a:3 2 1 0'], ['例外', 'a:0 > 15']]},
      {s: ['jg_1', 'jg_2', 'jg_3'], t: '走一步', x: ['點自己的動物。', '綠點是能走的地方。', '走好了，換對方。']},
      {s: ['jg_4', 'jg_5', 'jg_6'], t: '跳過河', x: ['獅子和老虎站在河邊。', '可以直接跳到對岸。', '一下子就到對面了！']},
      {q: '哪一隻可以下水？', A: ['a:1', 'a:0', 'a:6'], ok: 1, y: '只有老鼠會游泳，獅虎是用跳的。'}]},
    jq: {o: ['搶到對方軍旗就贏', '鐵路可以直走很遠，工兵還能轉彎', '躲進行營就不會被攻擊'], P: [
      {s: ['jq_0'], t: '搶下對方軍旗', x: '雙方各 25 顆棋子，邊打邊猜對方是什麼。'},
      {s: ['jq_1', 'jq_2', 'jq_3', 'jq_4'], t: '先佈陣', x: ['點一顆棋子。', '再點另一顆，兩顆交換。', '也可以按「換一組」。', '排好了就開戰。']},
      {t: '大小', x: '越前面越大，一樣大就同歸於盡。', p: [['', 'b:9 8 7'], ['', 'b:6 5 4'], ['', 'b:3 2 1']]},
      {t: '特別的棋子', x: '軍旗和地雷不能移動。', p: [['炸彈', 'b:11', '同歸於盡'], ['地雷', 'b:10', '工兵才能挖'], ['工兵', 'b:1', '鐵路能轉彎']]},
      {s: ['jq_5', 'jq_6', 'jq_7'], t: '沿著鐵路走', x: ['點鐵路上的棋子。', '直線上的點都能去。', '一次就走很遠。']},
      {q: '連長撞上地雷會怎樣？', A: ['t:連長陣亡', 't:地雷被挖掉'], ok: 0, y: '只有工兵能挖地雷，炸彈會同歸於盡。'}]},
    wm: {o: ['連在一起的棋子要整串圍住', '對方剩兩顆以下就贏', '棋子靠在一起比較不會被圍'], P: [
      {s: ['wm_0'], t: '圍住對方就能吃', x: '每人六顆，沿著線走一步。對方沒有路走就被吃掉。'},
      {s: ['wm_1', 'wm_2', 'wm_3'], t: '走一步', x: ['點自己的棋子。', '綠點是能走的地方。', '走好了，換對方。']},
      {s: ['wm_4', 'wm_5', 'wm_6'], t: '吃棋', x: ['對方快沒有路了。', '把最後一條路堵住。', '吃掉了！']},
      {q: '對方兩顆連在一起，怎麼吃？', A: ['t:圍住其中一顆', 't:兩顆的路都堵住'], ok: 1, y: '連在一起的棋子共用出路，要整串圍住。'}]},
    pg: {o: ['一次跳一顆，跳過的拿掉', '別讓棋子孤單留在角落', '先從十字、加號練習'], P: [
      {s: ['pg_0'], t: '剩越少越厲害', x: '隔一顆跳過去，被跳過的那顆就拿掉，直到不能再跳。'},
      {s: ['pg_1', 'pg_2', 'pg_3'], t: '跳一次', x: ['點一顆棋子。', '綠點是能跳到的洞。', '中間那顆被拿掉了。']},
      {t: '怎樣才能跳', x: '只能直跳或橫跳。', p: [['可以', 'g:xx*', '後面是空的'], ['不行', 'g:x_*', '中間沒有棋子'], ['不行', 'g:xxx', '後面有棋子']]},
      {t: '評價', x: '最後一顆停在正中央就是天才。', p: [['1 顆', 't:大師'], ['2 顆', 't:高手'], ['3 顆', 't:聰明'], ['4 顆', 't:不錯']]},
      {q: '哪一個可以跳？', A: ['g:xx_', 'g:x_x'], ok: 0, y: '隔壁要有棋子，再過去是空洞。'}]},
    un: {o: ['接同顏色、同數字或同符號', '剩兩張要出牌時，先按「剩一張」', '變色牌留到卡住的時候再用'], P: [
      {s: ['un_0'], t: '先出完就贏', x: '每人七張，輪流接桌上那張牌。光環的顏色，就是現在要接的顏色。'},
      {s: ['un_1', 'un_2', 'un_3'], t: '出牌', x: ['亮著的牌都能出，點一張。', '再按「出牌」。', '接上去了，換下一家。']},
      {t: '怎樣才能接', x: '三種都可以。都沒有就抽一張。', p: [['同顏色', 'u:r5 r9'], ['同數字', 'u:r5 b5'], ['同符號', 'u:gs ys']]},
      {t: '功能牌', x: '用來擋住快出完的人。', p: [['跳過', 'u:rs', '停一次'], ['迴轉', 'u:yv', '換方向'], ['+2', 'u:gt', '下家抽兩張'], ['變色', 'u:w', '換顏色'], ['變色+4', 'u:W', '下家抽四張']]},
      {s: ['un_4', 'un_5'], t: '變色', x: ['變色牌什麼時候都能出。', '出牌後選一個顏色，選自己最多的。']},
      {s: ['un_6'], t: '喊「剩一張」', x: '剩兩張要出牌時，先按中間的按鈕。忘了喊被抓到，要抽兩張。'},
      {q: '桌上是紅 5，哪張能接？', A: ['u:b5', 'u:g8', 'u:y2'], ok: 0, y: '數字一樣就能接。'}]},
    pj: {o: ['對子最大，再來是王和槓', '其他的只看點數的個位數', '和莊家一樣大，算莊家贏'], P: [
      {s: ['pj_0'], t: '和莊家比大小', x: '四張骨牌分成前道和後道，兩道都贏莊家才算贏。'},
      {s: ['pj_1'], t: '先押注', x: '選要押多少。四個人輪流當莊，輪到你當莊就不用押。'},
      {t: '大小', x: '越上面越大。', p: [['至尊寶', 'j:二四 丁三'], ['對子', 'j:天 天'], ['天王', 'j:天 雜九'], ['天槓', 'j:天 雜八'], ['9 點', 'j:長三 丁三']]},
      {t: '算點數', x: '兩張加起來，只看個位數。', p: [['5 點', 'j:梅花 雜五', '10＋5'], ['1 點', 'j:高腳 板凳', '7＋4＝11'], ['零點', 'j:梅花 紅頭', '最小']]},
      {s: ['pj_2', 'pj_3', 'pj_4'], t: '分牌', x: ['點一張前道的牌。', '再點一張後道的牌，兩張交換。', '分好了就按「排好了」。']},
      {q: '哪一組比較大？', A: ['j:地 地', 'j:天 雜九'], ok: 0, y: '對子比天王大。'}]},
    mo: {o: ['經過起點領薪水，圈數越多領越多', '整組顏色都是你的，過路費更高', '現金加地產最多的人贏'], P: [
      {s: ['mo_over'], t: '環遊城市買地', x: '輪流擲骰前進，買地、蓋房子、收過路費。'},
      {s: ['mo_roll'], t: '擲骰', x: '選想要的點數，按「擲骰」，再按「停」。越中間越準。'},
      {s: ['mo_buy'], t: '買地', x: '停在沒人的地就能買，自己的地可以升級。'},
      {s: ['mo_card'], t: '機會和命運', x: '可能拿獎金，也可能遇到意外。'},
      {s: ['mo_shop'], t: '道具店', x: '買道具，用來保護自己或影響對手。'},
      {s: ['mo_ms'], t: '任務', x: '完成任務拿獎金，每三圈會多三個。'},
      {q: '停在別人的地要做什麼？', A: ['t:付過路費', 't:直接搬走', 't:再擲一次'], ok: 0, y: '付完還可以出錢收購那塊地。'}]}
  },
  G: k => PGS[k] || MO.G,
  has: k => !!TUT.D[k],
  first: k => TUT.has(k) && !(S.tb7 && S.tb7[k]),
  seen(k) { S.tb7 = {...(S.tb7 || {}), [k]: 1}; saveS(); },
  im: n => TSH[n] ? {s: TSH[n].s, b: TSH[n].b, r: 412 / 494} : GSH[n] ? {s: GSH[n].s, b: GSH[n].b, r: GSH[n].r} : null,
  /* ---------- 把一種遊戲攤成書頁 ---------- */
  build(k) { const d = TUT.D[k], P = [{k: 'tc'}, ...d.P.map((p, i) => ({k: 'tu', n: i + 1, ...p}))]; if (P.length % 2 && innerWidth >= 860 && innerHeight >= 520) P.push({k: 'te'}); P.push({k: 'to'}); BK.P = P; BK.C = [{ic: '', t: TUT.G(k).n, at: 0, n: P.length}]; },
  fig(L, p) { return `<figure class="tuF">${L.map((n, i) => { const m = TUT.im(n); return m ? `<div class="tuI ${i ? '' : 'on'}" data-r="${m.r}" data-b="${m.b || ''}"><img alt="" src="${m.s}" draggable="false">${m.b && !(p && i === L.length - 1 && L.length > 1) ? '<i class="tuR"></i><svg class="tuH" viewBox="0 0 48 56"><path d="M17 27V9.500a5 5 0 0 1 10 0V23l12.500 2.600a6 6 0 0 1 4.700 6.700l-1.700 12A9 9 0 0 1 33.600 52H25a11 11 0 0 1-8.600-4.200L6 34.500c-3-4 2-8.600 5.700-5.500z"/></svg>' : m.b ? '<i class="tuR ok"></i>' : ''}</div>` : ''; }).join('')}</figure>`; },
  dots: L => L.length > 1 ? `<span class="tuD">${L.map((_, i) => `<i class="${i ? '' : 'on'}"></i>`).join('')}</span>` : '',
  nb: x => String(x).replace(/ /g, '\u00a0'),
  html(i) { const p = BK.P[i], N = TUT.nb, G = TUT.G(BK.tu), d = TUT.D[BK.tu];
    if (p.k === 'tc') return `<div class="tuC"><span class="tuBig"><span class="gmA pt" style="--c:${G.c}">${ptyArtX(BK.tu)}</span></span><small>翻頁教學</small><h1>${G.n}</h1><i class="bko"></i><h3>${G.d}</h3><p>往左滑，或按「下一頁」</p></div>`;
    if (p.k === 'te') return `<div class="tuFelt"><span class="tuBig"><span class="gmA pt" style="--c:${G.c}">${ptyArtX(BK.tu)}</span></span></div><div class="tuT"><h2>${G.n}</h2><p>${G.d}</p></div>`;
    if (p.k === 'to') return `<div class="tuFelt"><ul class="tuO">${d.o.map((x, j) => `<li><b>${j + 1}</b><span>${N(x)}</span></li>`).join('')}</ul></div><div class="tuT"><h2>記住這三點</h2><p>${BK.tu === 'mo' ? '準備好就開始吧！' : N('忘記的時候，按「⋯ → 遊戲說明」再看一次。')}</p></div>`;
    const x = N(Array.isArray(p.x) ? p.x[0] : p.x || '');
    if (p.s) return `${TUT.fig(p.s, 1)}<div class="tuT">${TUT.dots(p.s)}<h2>${p.t}</h2><p>${x}</p></div>`;
    if (p.p) return `<div class="tuFelt"><div class="tuP n${p.p.length} ${p.p.some(r => r[2]) ? 'nt' : ''} ${p.p.some(r => r[0]) ? '' : 'nl'}">${p.p.map(r => `<div${r[0] || !p.p.some(q => q[0]) ? '' : ' class="al"'}>${r[0] ? `<b>${r[0]}</b>` : ''}<span>${TUT.g(r[1])}</span>${r[2] ? `<small>${r[2]}</small>` : ''}</div>`).join('')}</div></div><div class="tuT"><h2>${p.t}</h2><p>${x}</p></div>`;
    return `<div class="tuFelt">${p.h ? `<div class="tuHd">${TUT.g(p.h)}</div>` : ''}<div class="tuQ">${p.A.map((a, j) => `<button data-tq="${j}">${TUT.g(a)}</button>`).join('')}</div></div><div class="tuT"><h2>${N(p.q)}</h2><p>點一個答案試試看。</p></div>`; },
  /* ---------- 排版：圖片滿版，文字區剛好放得下 ---------- */
  fit(l) { const n = l.n, f = n.firstElementChild, t = $('.tuT', n), W = n.clientWidth, H = n.clientHeight; if (l.p.k === 'tc') { for (const s of [1.2, 1.1, 1, .92, .84, .76, .68, .6]) { n.style.setProperty('--fs', s); if (f.scrollHeight <= f.clientHeight + 1 && f.scrollWidth <= f.clientWidth + 1) break; } return; } if (!f || !t) return; const w = BK.row ? Math.round(Math.min(W * .54, H * 1.35)) : W, h = BK.row ? H : Math.round(Math.min(W * 494 / 412, H * .7)); f.style.width = w + 'px'; f.style.height = h + 'px'; for (const s of [1.24, 1.18, 1.12, 1.06, 1, .94, .88, .82, .76]) { n.style.setProperty('--fs', s); if (t.scrollHeight <= t.clientHeight + 1 && t.scrollWidth <= t.clientWidth + 1) break; }
    $$('.tuI', f).forEach(e => { const r = +e.dataset.r, b = e.dataset.b ? e.dataset.b.split(',').map(Number) : null, iw = Math.max(w, h * r), ih = iw / r, cy = b ? (b[1] + b[3] / 2) / 100 * ih : r < .7 ? ih * .5 : ih * .6, cx = b ? (b[0] + b[2] / 2) / 100 * iw : iw / 2, oy = Math.max(h - ih, Math.min(0, h * .55 - cy)), ox = Math.max(w - iw, Math.min(0, w / 2 - cx)); e.style.cssText = `width:${iw.toFixed(1)}px;height:${ih.toFixed(1)}px;left:${ox.toFixed(1)}px;top:${oy.toFixed(1)}px`; const R = $('.tuR', e), T = $('.tuH', e); if (R && b) R.style.cssText = `left:${b[0]}%;top:${b[1]}%;width:${b[2]}%;height:${b[3]}%`; if (T && b) { const x = Math.min((b[0] + b[2] / 2) / 100 * iw, w - ox - 40), y = Math.min((b[1] + b[3] * .62) / 100 * ih, h - oy - 40); T.style.left = x.toFixed(1) + 'px'; T.style.top = y.toFixed(1) + 'px'; } });
    const q = $('.tuP,.tuQ,.tuO', n); if (q) { let z = 1.3; q.style.setProperty('--z', z); const o = q.parentElement; for (let i = 0; i < 26 && (o.scrollHeight > o.clientHeight + 1 || q.scrollWidth > q.clientWidth + 1 || q.offsetWidth > o.clientWidth - 30); i++) q.style.setProperty('--z', (z -= .035).toFixed(3)); } },
  /* ---------- 一步一步示範 ---------- */
  step(l, j, by) { const L = $$('.tuI', l.n); if (L.length < 2) return; j = (j + L.length) % L.length; l.j = j; L.forEach((e, i) => e.classList.toggle('on', i === j)); $$('.tuD i', l.n).forEach((e, i) => e.classList.toggle('on', i === j)); const p = $('.tuT p', l.n), x = l.p.x; if (Array.isArray(x)) { p.textContent = TUT.nb(x[Math.min(j, x.length - 1)]); p.classList.remove('in'); void p.offsetWidth; p.classList.add('in'); } if (by) { buzzAt = 0; buzz(j === L.length - 1 ? 18 : 8); Sfx.play(j === L.length - 1 ? 'card' : 'tick'); } },
  /* 沒有人點的時候，虛擬手指自己示範；點過一次就改成自己操作 */
  run() { clearTimeout(TUT.h); if (!BK.tu || !BK.el) return; const ks = BK.sp ? [BK.i - 1, BK.i] : [BK.i], A = ks.map(k => BK.L.get(k)).filter(l => l && l.p.s && l.p.s.length > 1); A.forEach(l => { if (!l.own) TUT.step(l, 0); }); if (!A.length || document.hidden) return; const go = () => { TUT.h = setTimeout(() => { if (!BK.tu || !BK.el) return; if (!BK.busy) A.forEach(l => { if (!l.own && l.e.isConnected) { const e = $('.tuI.on', l.n); if (e) { e.classList.add('tap'); setTimeout(() => { e.classList.remove('tap'); if (!l.own && BK.tu) TUT.step(l, (l.j || 0) + 1); }, 420); } } }); go(); }, 2900); }; go(); },
  tap(e) { const b = document.elementFromPoint(e.clientX, e.clientY), lf = b && b.closest('.bkLf'), l = lf && BK.L.get(+lf.dataset.i); if (!l) return false; if (b.closest('.tuF') && l.p.s) { if (l.p.s.length > 1) { l.own = 1; TUT.step(l, (l.j || 0) + 1, 1); } else { const r = $('.tuR', l.n); if (r) { r.classList.add('ok'); $('.tuH', l.n) && $('.tuH', l.n).classList.add('go'); buzz(8); Sfx.play('tick'); } } return true; } return false; },
  ans(l, b) { const p = l.p, j = +b.dataset.tq, ok = j === p.ok, t = $('.tuT p', l.n); $$('[data-tq]', l.n).forEach(x => x.classList.remove('no', 'ok')); b.classList.add(ok ? 'ok' : 'no'); t.innerHTML = ok ? `<b class="y">答對了！</b>${TUT.nb(p.y)}` : '<b class="x">再想想看。</b>換一個試試。'; TUT.fitT(l); buzzAt = 0; buzz(ok ? 26 : [10, 40, 10]); Sfx.play(ok ? 'win' : 'bad'); },
  fitT(l) { const t = $('.tuT', l.n); for (let s = +l.n.style.getPropertyValue('--fs') || 1; s > .7 && t.scrollHeight > t.clientHeight + 1; s -= .05) l.n.style.setProperty('--fs', s.toFixed(2)); },
  /* ---------- 打開 ---------- */
  open(k, cb) { if (BK.el || !TUT.has(k)) { if (cb) cb(); return; } TUT.seen(k); const old = S.bkP; BK.tu = k; const me = BK.open(0), e = me.el, c0 = me.close; e.classList.add('tu'); e.style.setProperty('--gc', TUT.G(k).c); e.setAttribute('aria-label', TUT.G(k).n + '教學'); const m = $('[data-b=t]', e); m.dataset.b = 'r'; m.innerHTML = '<span>完整規則</span><em class="bkPn" hidden><b></b><small></small></em>'; me.close = () => { if (me.closed) return; clearTimeout(TUT.h); c0(); BK.tu = null; S.bkP = old; saveS(); if (cb) cb(); }; BK.size(); BK.L.forEach(BK.fit); BK.rest(); BK.nav(); e.addEventListener('click', ev => { const q = ev.target.closest('[data-tq]'); if (q) { const l = BK.L.get(+q.closest('.bkLf').dataset.i); if (l && !BK.busy) TUT.ans(l, q); return; } const b = ev.target.closest('[data-b]'); if (!b) return; if (b.dataset.b === 'r') TUT.full(k); else if (b.dataset.b === 'n' && b.dataset.end) { ev.stopImmediatePropagation(); me.close(); } }, true); return me; },
  /* 完整規則：文字版 */
  full(k) { if (k === 'mo') return TUT.moR(); const G = PGS[k], sh = sheet({title: `📜 ${G.n}完整規則`, foot: '<button class="btn pri">知道了</button>'}); sh.el.style.zIndex = 130; sh.body.innerHTML = `<ol class="ptR">${G.rule.map(x => `<li>${x}</li>`).join('')}</ol>${k === 'mj' ? '<button class="btn block" data-tai>🧮 看台數表</button>' : ''}`; sh.body.onclick = e => e.target.closest('[data-tai]') && taiSheet(); sh.foot.onclick = () => sh.close(); }
};
const ptyArtX = k => k === 'mj' ? `<span class="tuMj">${[31, 32, 33].map(x => TL.html(x)).join('')}</span>` : ptyArt(k) || '';
/* 接到翻頁引擎上：開的是遊戲教學時，內容和排版換成上面這一套 */
{ const b0 = BK.build, h0 = BK.html, f0 = BK.fit, n0 = BK.nav, l0 = BK.live, d0 = BK.hands, z0 = BK.zoom;
  BK.build = () => BK.tu ? TUT.build(BK.tu) : b0(); BK.html = i => BK.tu ? TUT.html(i) : h0(i); BK.fit = l => BK.tu ? TUT.fit(l) : f0(l);
  BK.nav = () => { n0(); if (!BK.tu) return; const e = BK.el, n = BK.P.length, end = BK.i >= n - 1, b = $('[data-b=n]', e); $('.bkT b', e).textContent = `${TUT.G(BK.tu).n}　${BK.i + 1}／${n}`; b.disabled = false; if (end) b.dataset.end = 1; else delete b.dataset.end; $('span', b).textContent = end ? NET.sh ? '知道了' : '開始玩' : '下一頁'; $('svg', b).style.display = end ? 'none' : ''; };
  BK.live = () => { l0(); if (BK.tu) TUT.run(); };
  /* 點圖片＝下一步，不是放大 */ BK.tapd = e => BK.tu && TUT.tap(e); }
{ const r0 = PT.rule; PT.rule = cb => TUT.has(PT.k) ? TUT.open(PT.k, typeof cb === 'function' ? cb : null) : r0(cb); }
{ const r1 = MO.rules; TUT.moR = () => { const r = r1.call(MO), s = sheets[sheets.length - 1]; if (s && s.el && BK.el) s.el.style.zIndex = 130; return r; }; MO.rules = () => TUT.open('mo'); }
/* 環遊地王第一次進去也先翻教學 */
{ const o1 = MO.open; MO.open = function () { const a = arguments; if (TUT.first('mo')) return TUT.open('mo', () => o1.apply(MO, a)); return o1.apply(MO, a); }; }
/* 線上：第一次開某種牌桌的房間，等人的時候先翻教學；對局一開始就自動收起來 */
{ const n0 = NET.lobby; NET.lobby = function (k) { const r = n0.apply(this, arguments); if (PGS[k] && TUT.first(k)) setTimeout(() => { if (NET.sh && !BK.el && !PT.el) TUT.open(k); }, 700); return r; };
  const p0 = PT.open; PT.open = function (k, o) { if (BK.tu && BK.me && (o || {}).net) BK.me.close(); return p0.apply(this, arguments); }; }
