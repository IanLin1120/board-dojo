/* ============================================================
   說明書：一本可以翻的書
   ・紙張沿著斜線捲起來，可以用手指拖著翻，也可以按按鈕；翻頁時有震動和紙張的聲音
   ・直式一次看一頁，平板和電腦攤開成左右兩頁
   ・每一頁都會自動調整圖片和文字大小，剛好放滿一頁，不用捲動
   ・畫面全部用示範資料拍攝（tools/guide_shots.py），不會用到玩家自己的資料
   ============================================================ */
const GSH = __GUIDE__;   /* {名稱: {s: 圖片, r: 寬高比, b: [x, y, w, h] 重點位置百分比}} */
/* 內容：[圖示, 章名, 一句話, 頁…]；頁＝{t 標題, s 圖, live 互動示範, x 說明, b 重點, g 自動產生的表格} */
const BKC = () => [
  ['🏠', '開始使用', '認識首頁，選一種喜歡的落子方式。', [
    {t: '首頁', s: 'home', x: '點一種棋，再選教學、實戰、分析或殘局。往下還有牌桌、大廳和紀錄。', b: ['卡片下方的橫條是學習進度', '右上角是設定，左上角點圖示可以換 App 圖示']},
    {t: '六個分頁', s: 'tabs', x: '畫面最下方可以在選棋、教學、實戰、AI 分析、殘局之間切換。', b: ['教學：課程，圍棋還有定石、開局、術語', '實戰：和 AI 或朋友對局', 'AI 分析：檢討自己的棋局', '殘局：分級題庫和自製題目']},
    {t: '落子方式', live: 'drop', x: '先在這裡試下一手，選最順手的一種。之後可以在「設定 → 下棋操作」更改。'},
    {t: '繼續對局', s: 'cont', x: '還沒下完的棋會留在首頁的「繼續對局」，按一下就接著下。', b: ['不想下了，按右邊的「結束」清掉', '清掉不算輸贏']}]],
  ['⚔️', '棋類實戰', '和 AI 對局，每一手都有分析。', [
    {t: '開新局', s: 'play_new', x: '選 AI 強度、你執哪一方，圍棋還能選路數和讓子。', b: ['選「AI 對打」可以看兩個 AI 下', '開局方式可以選自由，或指定有名的開局', 'AI 確定救不回來會認輸，想練到最後就按「請它下完」']},
    {t: '看形勢', s: 'play', x: '最上面的長條是雙方勝率，會隨著每一手變化。上一手好不好，下方會直接說明。'},
    {t: 'AI 推薦', s: 'play_rec', x: '按「💡 推薦」，棋盤上的 A、B、C 就是 AI 的前三名，每一手都標出勝率。'},
    {t: '為什麼這樣下', s: 'play_why', x: '點開推薦卡片，會說明理由和後續發展，還能一步一步播放。'},
    {t: '分支圖', s: 'play_tree', x: '每一手往下長出不同的下法。綠色對你有利，紅色對你不利，點任何一支就能看後續。'},
    {t: '脫先教練', s: 'play_tenuki', x: '圍棋專用。告訴你現在是「急所，要應」還是「可以脫先」，先自己判斷，再看答案。'},
    {t: '五子棋的規則', s: 'wz_new', x: '可以選無禁手、禁雙三、連珠、剛好五顆、韓式、越南式，或自己決定。', b: ['公平開局有一手交換、Swap2、天元等', '禁手的位置會標紅色 ✕，AI 也會遵守']},
    {t: '更多選單', s: 'play_more', x: '認輸、換引擎、送到 AI 分析、把局面存成殘局、匯出棋譜，都在這裡。', b: ['圍棋可以看形勢判斷、匯出 SGF 檔', '同樣的走法不能連續重複，AI 和你都一樣']}]],
  ['🧠', 'AI 引擎', '自己挑引擎，全部在手機上離線運算。', [
    {t: '下載引擎', s: 'eng', x: 'KataGo 下圍棋，Pikafish 下象棋，Stockfish 下西洋棋，Edax 下黑白棋，Rapfi 下五子棋。', b: ['下載一次，之後沒有網路也能用', '選「自動選最強」最省事']},
    {t: '棋力差多少', live: 'eng', x: '同樣的思考時間，強的引擎看得比較遠。思考時間在設定裡有快速、標準、深入三種，越久越準，也越耗電。'}]],
  ['🔍', 'AI 分析', '把下過的棋拿來檢討。', [
    {t: '放進棋局', s: 'ana_home', x: '可以拍照、貼上棋譜、開檔案，或自己擺盤。', b: ['圍棋的照片和截圖離線就能辨識', '辨識錯了可以直接點棋盤修正']},
    {t: '照片變棋盤', live: 'scan', x: '從一張照片到標出要點，只要幾秒。'},
    {t: '逐手檢討', s: 'ana', x: '拖動滑桿或按左右箭頭，每一手都有當時的狀況、AI 的推薦和理由。'},
    {t: '全局檢討', s: 'ana_rev', x: 'AI 會找出勝率掉最多的轉折點，點一下就看到原因。', b: ['分析過的會自動存起來', '對局紀錄裡會標「已檢討」']}]],
  ['🧩', '殘局', '九種棋、四個等級，下錯也能繼續。', [
    {t: '選題目', s: 'pz_list', x: '先選新手到大師四個等級，再用標籤挑類型。打勾代表已經答對。'},
    {t: '親手解一題', live: 'pz', x: '紅圈是這一題的目標。點棋盤就可以下。'},
    {t: '下錯也能繼續', s: 'pz_bad', x: '下錯時會說明哪裡有問題。按「繼續下，看會怎樣」，可以和 AI 接著下，看到後果。'},
    {t: 'AI 解說', s: 'pz_ai', x: '用「下一手」一手一手看原因：這一手的目的，以及改下別處會怎樣。'},
    {t: '變化樹', s: 'pz_tree', x: '所有的下法畫成一棵樹，點任何一支，棋盤就走到那裡，再展開對方的回應。'},
    {t: 'AI 每日五題', s: 'daily', x: '每種棋每天五題，由手機現場出題，難度配合你平常的等級。', b: ['五題全對會累積連續天數', '過去 30 天的題目都能回頭做']}]],
  ['📘', '教學定石', '從第一步到大師。', [
    {t: '課程地圖', s: 'learn', x: '新手、中階、高手、大師四個等級，照順序學，或挑想看的直接開始。'},
    {t: '圍棋定石', s: 'joseki', x: '分成角上、邊上、圍空、脫先。每個定石一張標準圖，走完的樣子和變化圖都畫好了。', b: ['定型：看最後誰得到哪裡', '一步一步：每一手都有說明', '背圖譜：自己走一次，記得更牢']},
    {t: '開局和術語', s: 'josfu', x: '每種開局的優缺點，還有 AI 現在怎麼開局。小飛、大跳、尖沖這些名詞，一個一張圖。'},
    {t: '點三三', live: 'joseki', x: 'AI 時代最常見的侵入手法，看它一步一步展開。'}]],
  ['🀄', '麻將', '台灣十六張，3D 牌桌。', [
    {t: '牌桌', s: 'mj_tb', x: '中間會大大顯示剛才是誰打了哪張牌。名牌旁邊有門風、輸贏和聽牌標示。', b: ['手牌在下方，點兩下打出', '底 3 台 1，台數可以在台數表查']},
    {t: '該打哪一張', s: 'mj', x: '按「💡 推薦」會標出建議打的牌；「看理由」列出進聽數、進張數和危險度。'},
    {t: '分析手牌', s: 'mj_ana', x: '自己選牌或上傳照片，告訴你該打哪張、聽哪些牌。'}]],
  ['🎉', '歡樂牌桌', '和三十位個性不同的角色一起玩。', [
    {t: '選遊戲', s: 'pt_home', x: '按撲克牌、象棋類、桌遊分類。第一次玩會先打開翻頁教學，之後可以從右上角「⋯ → 遊戲說明」再看。', b: ['四人牌桌預設橫式，也可以改直式', '輪到你沒空時，可以開「AI 代打」']},
    {t: '德州撲克', s: 'pt_te', x: '兩張底牌配五張公牌。可以棄牌、跟注、加注，或按「½ 資金」和「全下」。', b: ['「提示」會算出勝率和划不划算', '每局最多輸起始籌碼的二十分之一']},
    {t: '大老二', s: 'pt_b2', x: '點牌選取，再按「出牌」。鐵支和同花順可以壓任何牌型。', b: ['有人剩一張時，名牌會亮紅色', '「💡 提示」會說明該出什麼']},
    {t: '鬥地主', s: 'pt_dz', x: '三個人玩。叫分最高的當地主，多拿三張底牌，一個人打兩個農民。', b: ['炸彈和王炸讓分數加倍', '有人剩一兩張時，名牌會提醒']},
    {t: '十三支', s: 'pt_ts', x: '點兩張牌就交換位置，排成頭墩、中墩、尾墩。按「提示」會幫你排好，再按換另一種。', b: ['尾墩最大、頭墩最小才能送出', '有特殊牌型可以按「報到」']},
    {t: '橋牌', s: 'pt_br', x: '先叫牌決定王牌和要贏的墩數，再出牌。對家是同一隊。', b: ['同伴是電腦又由他當莊時，換你幫他打', '「提示」會說明叫牌和出牌的理由']},
    {t: '排七', s: 's7', x: '從 7 往兩邊接龍。有牌可以接就一定要接，完全不能接才蓋牌，蓋牌點數最少的人贏。'},
    {t: '21 點', s: 'bj', x: '越接近 21 點越好，超過就爆掉。可以要牌、停牌或加倍。', b: ['前兩張就 21 點，贏 1.5 倍', '拿滿五張沒爆，贏 2 倍']},
    {t: '撿紅點', s: 'pt_hd', x: '點手牌，桌上能配的會亮起來，再按「收」。兩張加起來是 10，或同樣是 10、J、Q、K 就能收。', b: ['紅色牌才有分，A 最多', '可以兩人、三人、四人玩']},
    {t: '99', s: 'pt_n9', x: '輪流出牌加總數，不能超過 99。牌的下方寫著功能：歸零、迴轉、指定、過、加減 10 或 20。沒有牌可以出就淘汰。'},
    {t: '心臟病', s: 'pt_ht', x: '翻出來的點數和喊的數字一樣，馬上拍中間的圓圈，最慢的人收走整堆。', b: ['不該拍的時候拍，牌也由你收走']},
    {t: '抽鬼牌', s: 'om', x: '輪流抽別人一張牌，湊成對就丟掉，最後留著鬼牌的人輸。'},
    {t: '吹牛', s: 'pt_lb', x: '蓋著牌喊點數，不信就按「抓」。抓對了對方收牌，抓錯了自己收。'},
    {t: '暗棋', s: 'pt_dk', x: '點暗棋就翻開。點自己的棋，紅格能吃、綠格能走、紫格可以暗吃。', b: ['有一般版、明棋連吃、暗棋連吃', '連吃時可以按「停手」']},
    {t: '象棋麻將', s: 'xm', x: '每人四顆棋，輪流摸一顆、打一顆，湊成一組面子和一對就胡，一局大約三分鐘。'},
    {t: '自摸搓牌', s: 'pt_rub', x: '麻將和象棋麻將摸到胡的那張時，鏡頭會靠近，拇指慢慢往下搓，圖案從上面一點一點露出來，最後牌轉一圈拍在桌上。', b: ['等不及就點一下畫面，直接看結果', '對手自摸時，也看得到他搓牌']},
    {t: '變色牌', s: 'pt_un', x: '接同顏色、同數字或同符號的牌，先出完就贏。桌上的光環是現在的顏色和方向。', b: ['剩兩張要出牌時，先按「剩一張」', '可以選兩到四人、要不要疊加']},
    {t: '牌九', s: 'pt_pj', x: '四張骨牌分成前道和後道，和莊家各比一次，兩道都贏才算贏。', b: ['點兩張就交換，按「換一種」看別的分法', '四個人輪流當莊，用遊戲籌碼']},
    {t: '鬥獸棋', s: 'pt_jg', x: '點自己的動物，綠點能走，紅圈能吃。先走進對方獸穴就贏。', b: ['只有老鼠能下水，獅子和老虎能跳過河', '「翻棋」玩法是 4×4 蓋著的，翻開才知道']},
    {t: '陸軍棋', s: 'pt_jq', x: '先佈陣，再搶對方的軍旗。點兩顆棋子可以交換位置，也可以按「換一組」。', b: ['有暗棋、翻棋、明棋三種玩法', '暗棋時點對方的棋子，會說明牠可能是什麼']},
    {t: '西瓜棋', s: 'pt_wm', x: '沿著線走一步，把對方圍到沒有路走就能吃掉。對方剩兩顆以下就贏。', b: ['連在一起的棋子要整串圍住']},
    {t: '孔明棋', s: 'pt_pg', x: '隔一顆跳過去，跳過的拿掉，剩越少越厲害。', b: ['「比誰剩得少」各跳各的', '「搶最後一跳」共用一盤', '「自己解」可以一直悔棋']},
    {t: '跳棋', s: 'pt_cc', x: '點自己的棋子，能去的格子會亮起來：藍色是走一步，綠色是跳過去，金色星星最推薦。', b: ['先把十顆都送進對面角落的人贏', '可以兩人或三人玩']},
    {t: '籌碼輸光了', s: 'pt_chip', x: '用籌碼的遊戲輸光就離開。重新入座，會拿到和一開始一樣的籌碼。', b: ['一局結束會倒數自動開下一局', '倒數時間可以在設定改']},
    {t: '情緒貼圖', s: 'pt_emo', x: '按 😀 送出大笑、嘲諷、大哭、翻桌等表情。角色會跳到前面表演，對手也會照自己的個性回應。'},
    {t: '換角色', live: 'cast', x: '點一下聽他說話。牌桌右上角「⋯」或設定的「選角色」，可以換你自己和對手。'},
    {t: '聲音和 3D', s: 'pt_set', x: '可以開關語音和報牌、換成手機的台灣語音。覺得手機發熱或卡頓，可以調低畫面幀率，或關掉 3D 改用平面版。', b: ['「畫面幀率」會偵測這台手機最高能跑多少，例如 120、144、165，支援的都能選', '玩到一半也能改：環遊地王在「視角與畫質」，牌桌在右上角「⋯」', '選 120 覺得忽快忽慢，改選 60 反而更順']}]],
  ['🎲', '環遊地王', '買地、蓋房、躲天災，還有小遊戲和任務。', [
    {t: '開新的一局', s: 'mo_set', x: '選地圖就能開始。八個快速按鈕可以直接跳到要改的那一區，往下捲時會變成上方的分頁。', b: ['十四張地圖，各有特色小遊戲；深海龍宮、銀河星際、糖果王國是特殊地圖', '選「隨機地圖」每局換一張', '棋盤有 28、38、48 格三種大小', '每次開新局，電腦的角色和座駕會自動隨機']},
    {t: '特殊地圖', s: 'mo_sm', x: '深海龍宮、銀河星際、糖果王國，每張 26 個地點都有自己的立體地標，天空、格子、房子和小遊戲也換成那個世界的樣子。', b: ['龍宮：魚群、水母和大鯨魚從旁邊游過', '銀河：行星、飛碟和流星，白天也看得到星星', '糖果王國：棉花糖雲、彩虹和飄落的彩色糖粒']},
    {t: '選角色', s: 'mo_who', x: '點上排的頭像選位子，再點下面的角色換人，中間會寫他的技能。電腦的角色也能換。', b: ['「換對手」重抽電腦，「全部隨機」連你一起抽', '每位角色都有專屬座駕，換角色時會跟著換；也可以改坐六台公用的', '只換環遊地王的角色，其他遊戲不變']},
    {t: '路線形狀', s: 'mo_shape', x: '圓環、方形、葫蘆、星形、愛心、波浪等十一種。預設是「隨機」，每次開局抽一種；選「隨地圖」就用那張地圖原本的形狀。'},
    {t: '擲骰', s: 'mo_roll', x: '先選想要的點數，按「擲骰」後指針左右跑，按「停！」時越靠近中間，越容易擲中。', b: ['擲骰時會出現你的角色專屬 3D 模型', '1～12 會標出那一步是誰的地', '輪到你時人物卡會收起來，點上方的小膠囊就展開', '兩顆一樣可以再擲一次，也可以只用一顆骰子']},
    {t: '單和雙', s: 'mo_par', x: '選「單」或「雙」，擲出來的機率會變高，但不保證。選「雙」時，兩顆一樣的機率也比較高。', b: ['每位角色的機率都一樣', '連續三次一樣會被關，兩次之後會跳出警示並震動', '這時候選「單」，機會比較低']},
    {t: '30 秒倒數', s: 'mo_time', x: '每次有 30 秒，最後 10 秒會震動，而且越來越急。時間到就自動幫你擲。', b: ['輪到你的時候，會震三下並出聲提醒', '看地產、資產或地圖時會先暫停', '一回合最多暫停 15 秒']},
    {t: '暫停', s: 'mo_pause', x: '每人一局可以暫停一次，按「任務」右邊的「暫停」，選 30 秒到 2 分鐘。大家的時間會一起停住，隨時可以回來。', b: ['回來後，其他玩家每人得到補償，由銀行發放', '第 1 圈 $15,000，每多一圈多 $5,000，最多 $80,000', '線上對戰也能用；等的人可以先看地圖']},
    {t: '買地', s: 'mo_buy', x: '停在沒人的地就可以買，圖卡會畫出蓋好的樣子和總價。圈數越後面，買地時能同時蓋的級數越多。同一組顏色都是你的，過路費更高。', b: ['第 1 圈的地價是 $3,000～$8,000，之後每圈漲 5%，最多漲到兩倍', '自己還在跑第 1 圈時，過路費最多付地價的一半', '第 1 圈只能買地，第 2、4、7、9 圈起一次最多蓋 1、2、3、4 級', '經過起點領薪水：第 1 圈 $10,000，每圈多 $5,000，最多 $50,000']},
    {t: '地產卡片', s: 'mo_tile', x: '點地圖上的任何一塊地，看各級過路費、升級費和收購價。', b: ['空地到三棟，再來是大樓和地標', '付完可以收購，免租卡、防護罩免付時也行', '地標不能收購', '走完第一圈才能收購；用防護罩的那一次，第一圈也行', '第 4 圈起，收購後可以順便升級一次']},
    {t: '機會與命運', s: 'mo_card', x: '停在這兩種格子就抽一張卡，有獎金、罰款、免費升級，也可能前進或後退。好牌第 1 圈都是 $5,000，圈數越多給越多，最多 $50,000。'},
    {t: '道具屋', s: 'mo_shop', x: '每次停下來都會重新洗牌，出現八張道具。最多帶三張，輪到你時點一下就能使用。', b: ['成功率最低 75%，失敗退回一半的錢', '第 3 圈每個人都能用七折買一輪', '買完可以繼續逛，按右上角的 X 才離開']},
    ...BKG.items(),
    {t: '火車與飛機', s: 'mo_ride', x: '停在車站或機場，付車資就能馬上搭。火車和高鐵沿著地圖最外圈開，要開的時候才鋪出鐵路。每一種都有自己的聲音。', b: ['火車：往前 10 格以內', '高鐵：往前 20 格以內', '飛機：任何一格', '警車、救護車、飛碟載人時也是跟車視角']},
    {t: '監獄與醫院', s: 'mo_jail', x: '在棋盤外面，車子來的時候才會畫出虛擬道路，直通大門。被送進去會停一回合，出來時車子會載回門口。', b: ['停在門口時裡面有人，要給裡面每個人 $2,000 探監費或探病費', '被關的時候不會被車撞，也不會遭天罰', '免罪卡會自動使用', '彩券行有四分之一機會贏走彩池']},
    {t: '圈數差太多', s: 'mo_lag', x: '跑太快會被攔，跑太慢會送你一程，大家的圈數不會差太遠。', b: ['比其他人平均多跑一圈以上，容易被警察攔下來關兩回合，出來會補發薪水和道具', '這種時候免罪卡不能用，會留在手上，出獄後還能用', '比第一名少兩圈以上，輪到你時免費送回起點，多算一圈，薪水照領', '過完自己的兩回合還是落後兩圈，就再送一次']},
    {t: '天災', s: 'mo_dis', x: '地震、颱風、隕石隨時會來，畫面會帶你站到街上看。被打中的房子會降級或倒塌。', b: ['不想看可以按「跳過」，或在「視角與畫質」改成簡單版', '車禍的駕駛是飆哥，撞完還會嗆你兩句', '前三次威力較小，越後面越重；越有錢越容易被選中', '房屋保險可以賠回六成', '平安符會自動擋掉一次']},
    {t: '世界末日', s: 'mo_doom', x: '第 3～4 圈第一次，之後每隔 2～4 圈隨機來一次。每次一定有房子倒塌，一次比一次嚴重；越有錢的人損失越多。', b: ['連續又窮又衰 1～4 回合，怨氣是 30%、45%、60%、80%；60% 起可能引來末日，80% 馬上爆發', '大海嘯、火山、彗星、龍捲風、超級寒流、外星人入侵、世界大戰，一共七種', '落後太多的人損失最小', '末日過後，下一件大事一定是天神降臨', '戴耳機、開震動最有感覺']},
    {t: '末日重新分配', s: 'mo_eq', x: '末日過後，如果最多和最少的總資產差超過 $150,000，會自動拉近，最後用一張表告訴你每個人多了多少、少了多少。', b: ['落後很多的人，直接拿到領先者隨機一棟房子，等級照舊', '領先的人再倒幾棟，但至少留得住一兩棟', '領先的人現金剩不多，銀行補他 $50,000～$150,000', '房子都調完還差太多，由領先的人分一部分現金']},
    {t: '決勝圈', s: 'mo_f5', x: '最後五圈最刺激：更容易踩到別人的地，過路費也一圈比一圈貴，要留足夠的現金。', b: ['每次擲骰有三成機會被引到別人的地；控制骰子擲中時不算', '過路費每圈再多 15%，最後一圈多 75%', '短局的決勝圈比較少，例如 10 圈的局是最後 4 圈']},
    {t: '外星研究中心', s: 'mo_lab', x: '被飛碟抓走的人會送到這裡檢查，休息一回合，再送回原來的位置。'},
    {t: '特色小遊戲', s: 'mo_mg', x: '停在特色格，四個人同場比賽。先比分數，再比誰快。十四張地圖的玩法都不一樣。', b: ['第一名 $8,000 起，每多一圈多一倍，最多 $50,000', '前面是正常節奏，之後會變難，例如棒球會有變化球', '重重震一下就是出手的時機，連震兩下代表小心', '不管誰踩到都會馬上辦；一整圈沒有人踩到，最後一位走完時自動辦一次']},
    {t: '小遊戲玩法 1', s: 'mo_mg2', x: '點一下、按住或拖曳的七種。', b: ['台灣 夜市套圈：圈圈移到獎品上就點', '台北 珍奶滿杯：按住倒，到虛線放開', '日本 撈金魚：點游動的金魚', '韓國 木頭人：背對你才能跑，回頭要停', '中國 翻燈籠：翻開兩張一樣的', '美國 全壘打：數拍子揮棒', '東南亞 水上市場：左右拖小船接水果']},
    {t: '小遊戲玩法 2', s: 'mo_mg3', x: '滑動、追蹤和動腦的七種。', b: ['歐洲 十二碼：從球滑進球門，可踢弧線', '非洲 草原攝影：拖取景框追動物', '大洋洲 衝浪賽：左右換浪道閃避', '未來都市 光點密碼：記住亮的順序', '深海龍宮 寶珠連線：連起一樣的寶珠', '銀河星際 星光折射：轉鏡子引光', '糖果王國 切糖果：劃開糖果，避開辣椒']},
    {t: '特色任務', s: 'mo_ms', x: '每個人的任務和獎金都一樣，每個至少 $15,000，越後面越高。每跑完 3 圈會再新增三個任務。', b: ['累積完成 3、6、9… 個，每次再加 $50,000', '不用同一批都做完，沒做完的會留著']},
    {t: '看下方地圖', s: 'mo_sight', x: '按 ＋ 上方的地圖按鈕，會先收起棋盤，讓你好好欣賞城市。', b: ['點兩下想看的地方，會飛過去從斜上方看', '一指拖曳移動，兩指縮放和轉方向，鏡頭不會自己動', '再按一次地圖按鈕回到遊戲']},
    {t: '看大家的資產', s: 'mo_info', x: '點上方的玩家卡片，看現金、地產、貸款、目前的狀態和手上的地。最上面是他坐在座駕上的立體模型，手會扶著把手或方向盤。', b: ['左右滑動可以轉著看，點一下他會回應你', '按右下角的方框放大，可以上下左右轉、兩指縮放', '左上角的房子圖示是全部地產一覽']},
    {t: '道具說明', s: 'mo_item', x: '在玩家卡片裡點任何一張道具，看它的效果、成功率、怎麼用，還有失敗會退多少錢。', b: ['免租卡、減租卡、免罪卡不用按，遇到時自動使用', '對手手上的道具也可以點開看']},
    {t: '看整張地圖', s: 'mo_over', x: '按地圖圖示看全圖。左右滑動可以轉，地圖中心固定在正中央；每個人的標示釘在他站的格子上。', b: ['上下滑動改高低角度，兩指縮放', '放大之後，一根手指是移動']},
    {t: '自己看別的地方', s: 'mo_hold', x: '滑開畫面之後會停在你看的地方，換下一位也不會自己跳走。', b: ['按定位鍵回到目前的玩家；畫面停著的時候，定位鍵會發光', '再按一次定位鍵，改成從正面看']},
    {t: '落後也能翻身', s: 'mo_bless', x: '落後的人經過起點領比較多，還可能得到天神祝福。遙遙領先的人蓋房比較貴，也可能遭天罰。', b: ['濟貧：連續兩回合資產不到第一名一半，會拿到第一名總資產的三分之一和防護罩', '讓地：第一名連續兩回合領先這麼多，要把最貴的地送給最後一名', '惡魔不碰落後太多的人，會讓領先太多的人的好房子變空地', '現金放太多不投資，會課閒錢稅', '第一位破產的人可以復活一次，拿到第一名總資產的一半；落後太多的人也會跟著補到一樣多']},
    {t: '說句話', s: 'mo_chat', x: '按對話泡泡，點一句就送出，也可以自己打字，其他人會回你。線上對局的朋友也看得到。', b: ['12 句常用的話，點了會用你的角色聲音唸出來', '每 7 秒可以傳一句', '髒話、網址和電話送不出去']},
    ...BKG.cast(),
    {t: '交通工具', s: 'mo_veh', x: '跑車、檔車、人力車、南瓜馬車、電動機車、老爺車，六台每個人都能選；另外每位角色都有一台別人坐不到的專屬座駕。', b: ['每一台都有自己的輔助技能，點一下就看得到說明，會和角色技能一起算', '控制骰子：角色最多 +20%、座駕最多 +15%，合起來最多 +35%', '每台的坐姿都不一樣：開車握方向盤、騎車跨坐、飛毯上盤腿；貓咪、狗狗和寶寶是短短的小腳', '移動時各有各的特效：排氣、海浪、雲霧、泡泡、花瓣…']},
    {t: '回放', s: 'mo_rp', x: '對局紀錄點一局環遊地王，下面有進度條，拖到哪一回合就從那裡接著演。', b: ['左右箭頭跳一回合，最右邊調速度', '進度條上面寫第幾圈、輪到誰', '規則更新過的舊對局不能回放']},
    {t: '線上對戰', s: 'mo_net', x: '開房間把房號傳給朋友，最多四個人，每個人的畫面都同步。對局中可以傳文字，或按住錄語音訊息。', b: ['開房可以選私人或公開，開好以後也能改；「邀請好友」會傳到好友的聊天室', '開房時只有你，其他位子都空著等朋友；至少兩位真人才能開始，按開始時還缺的位子才由電腦補','開始以後才到的朋友，會在房主下一次擲骰時接手一個電腦', '有人掉線，由電腦高手接手他的整個回合；他回來後，輪到他就換他自己玩', '房主掉線或離開，由還在線上的人接著當房主，遊戲不中斷', '可以和別人選一樣的角色', '玩完的局會存進「對局紀錄」']}]],
  ['🌐', '線上對戰', '不用註冊，傳房號就能一起玩。', [
    {t: '大廳與伺服器', s: 'lb_sv', x: '每一台最多 100 人。右上角的燈號：綠燈可以進，黃燈快滿了，紅燈已滿。', b: ['人滿會自動開新的一台', '好友在不同台也能聊天、一起玩', '有人惡意灌爆大廳時會先暫停接收，私人房間和好友不受影響']},
    {t: '我的檔案', s: 'pf_edit', x: '點左上角的頭像，換照片或角色、改名字，寫 50 字以內的自介。', b: ['名字最多 10 個字，可以用符號和表情；先取先用，不會和別人重複', '還沒取名字時會自動給一個，按骰子可以換', '可以決定所有人或只有好友看得到照片和連結']},
    {t: '社群連結', s: 'pf_view', x: '點一下就打開對方的帳號，直接加好友。', b: ['在 IG、FB 等軟體按「分享」，選「棋樂無窮」就會自動加進來', '也可以貼上網址，會自動辨識是哪一套']},
    {t: '線上大廳', s: 'lb_room', x: '看得到大家公開的房間。按「加入」坐下，按「旁觀」在旁邊看，但看不到別人的手牌。'},
    {t: '開房間', s: 'net', x: '選遊戲、選私人或公開，就會得到六碼房號和 QR Code。', b: ['私人：只有知道房號或收到你邀請的人進得來', '公開：大廳的人都看得到，可以直接加入', '開好以後房主隨時能改']},
    {t: '邀請卡', s: 'net_card', x: '自動畫好一張有 QR Code 的邀請卡，可以傳到 LINE、只傳連結，或存到相簿。'},
    {t: '掃描加入', s: 'scan', x: '按「掃描加入」，對準朋友的 QR Code。可以縮放、點畫面重新對焦，也能從相簿選圖片。'},
    {t: '等人入座', s: 'net_wait', x: '朋友輸入房號就會坐下，按開始時還缺的位子才由電腦補；開始以後也能中途接手電腦的位子。', b: ['斷線會自動重連，電腦先接手', '房主離開會指定新的房主']},
    {t: '對局中', live: 'net', x: '你走一步，朋友馬上收到。線上對戰時 AI 提示都會關閉。', b: ['牌桌有人掉線，馬上由最強的電腦代打', '棋類對方掉線，可以換電腦高手接著跟你下完']},
    {t: '棋類對局室', s: 'net_rm', x: '圍棋、象棋、西洋棋等棋類有獨立的房間，不會動到「實戰」裡你自己的那一局。', b: ['下完按「匯出分析」，直接放進你的 AI 分析；之後也能從「對局紀錄」匯出', '下到一半離開，棋譜一樣會存進對局紀錄', '手機突然關掉也沒關係，首頁會出現這一局，按一下就回到房間']},
    {t: '比賽時間', s: 'net_tc', x: '棋類照正式比賽計時，開房間時選。輪到自己才會扣時間，最後 10 秒會提醒，用完就判負。', b: ['圍棋：雙方一樣的時間，用完後每手 30 秒讀秒', '象棋、西洋棋、西洋跳棋：每下一手會加幾秒', '將棋：NHK 盃的考慮時間；黑白棋：每人 30 分鐘', '也可以選每手 1 分鐘，或不計時']},
    {t: '說句話', s: 'net_say', x: '牌桌和棋類都能聊天：選一句、自己打字，或按住錄最多 8 秒的語音。', b: ['語音會自動播放，點一下可以再聽', '不想被打擾，可以不接收對方的訊息']},
    {t: '公平與防外掛', s: 'net_wait', x: '每一步都有這支手機的簽章，別人冒充不了，也不能替你下棋或擲骰。', b: ['環遊地王的骰子由兩個人的亂數混在一起，誰都不能先偷看', '每次擲骰前，大家的錢和地會互相對一次；偷改自己的錢沒有用，會被抓出來', '不合規則的棋步、結果和開局都會自動擋下', '環遊地王要兩邊都是同一版才能一起玩']},
    {t: '請人離開', s: 'ppl', x: '從「⋯ → 這一桌的人」提議請某人離開，超過一半的人同意就通過。'},
    {t: '大廳聊天', s: 'lb_chat', x: '可以貼房號，別人按一下就進房。髒話、網址和電話都送不出去，也可以封鎖別人。'},
    {t: '好友', s: 'lb_fr', x: '輸入代碼或掃 QR Code 加好友。對方同意後就能聊天、看到誰在線上。'},
    {t: '個人的家', s: 'hm_me', x: '大廳的「家」是你自己的 3D 休息室。點地板走過去，點椅子就坐下；左右滑動可以轉一整圈看。', b: ['點牌桌、麻將桌、棋桌，可以揪在場的人玩一局', '窗外的天色和掛鐘跟著手機的時間', '按左上角的相機，可以拍下整間房子']},
    {t: '裝潢', s: 'hm_ed', x: '從下面挑家具，點一下就放進去；選到之後按住拖動，可以旋轉、換色、複製、收起。', b: ['小東西可以放在桌上、櫃子上', '六套現成佈置，套用後再慢慢改', '左上角的箭頭可以復原']},
    {t: '串門子', s: 'hm_vs', x: '好友和大廳裡開放的家都能進去參觀，按讚、留言，也能和在場的人說話。', b: ['主人不在線上也能參觀', '點人物，他會用自己的聲音說話；點名牌看檔案', '在「⋯」可以改成只有好友能來，或不開放']},
    {t: '玩的時候收訊息', s: 'flt', x: '玩任何遊戲時，好友傳訊息會從上面跳出來，手機震三下。點一下開小視窗，不用離開牌局就能回覆。', b: ['小視窗可以拖到旁邊，按「－」縮成一顆頭像', '視窗上面看得到是不是輪到你、還剩幾秒，倒數照走', '不想被打擾：「通知設定」關掉「遊戲中顯示好友訊息」']},
    {t: '傳照片和影片', s: 'dm', x: '按「＋」傳照片、影片、對局或高光短片，也能邀他一起玩。', b: ['文字離線也收得到；照片和影片要兩個人都在線上才會傳', '影片最大 60 MB，傳送內容都有加密', '收到的對局可以回放，也能存進自己的紀錄']},
    {t: '收回、修改訊息', s: 'dm_menu', x: '長按自己傳的訊息，選「收回」或「修改」。文字、照片、影片、對局和邀請都能收回，對方手機上的也會一起刪掉。', b: ['24 小時內都可以，對方不在線上也行，等他上線就會生效', '只有文字能修改，改過會標「已修改」', '兩邊都要更新到 3.23 以上，對方是舊版就收不回來']},
    {t: '檢舉違規內容', s: 'dm_rep', x: '長按對方的訊息，選「檢舉」。毒品、性交易、詐騙、騷擾都可以檢舉，管理者看過會決定要不要停權。', b: ['私訊有加密，只有你檢舉的那段會傳給管理者', '疑似色情的照片會先打馬賽克，疑似交易毒品的文字會先隱藏', '檢查都在你自己的手機上做，照片不會傳出去', '對方就算先收回，還是可以檢舉']},
    {t: '好友紀念卡', s: 'fc', x: '成為好友滿 100 天、每一週年會自動跳出紀念卡，平常也能從好友檔案打開。', b: ['可以存成圖片，或做成有音樂的影片']},
    {t: '攻略討論', s: 'fo_list', x: '不會解就發「求解」，想考人就「出題」。可以照遊戲、作者和類型找，新的在最上面。', b: ['文章可以附棋局或圖片', '點頭像旁的「⋯」可以只看他的文章、隱藏或封鎖']},
    {t: '試走與回答', s: 'fo_view', x: '直接在文章的棋盤上試走，再按「用這個走法回答」。點別人的走法，會一步一步演給你看。', b: ['長按別人的留言（或按「回覆」）就能標註他', '點留言上的 @名字，會跳到原本那一句']},
    {t: '通知欄', s: 'nt_list', x: '大廳右上角的鈴鐺。誰回答你的文章、誰回覆你、你留過言的文章有新留言，都在這裡。', b: ['點一則就直接跳到那一句', '也會列出好友邀請']},
    {t: '背景通知', s: 'ntf', x: '從通知欄右上角的齒輪打開。螢幕關著，好友上線、私訊、留言也會跳通知。', b: ['「馬上測試」：直接跳一則，並寫出收不收得到、花幾秒', '「關螢幕測試」：15 秒內關掉螢幕或滑掉 App，看會不會跳', '黃色方塊寫最近 24 小時手機停掉背景接收幾次', 'OPPO、小米、vivo 要另外允許背景活動和自動啟動', 'iPhone 只在 App 開著時提醒']}]],
  ['✨', '高光短片', 'AI 幫你剪出最精彩的時刻。', [
    {t: '每個人的高光', s: 'hl', x: '從對局紀錄點一局，選「高光時刻」。先點人，再點任何一刻，就會跳到那裡回放。', b: ['環遊地王要 3.20 版以後玩的局才有']},
    {t: '做成短片', s: 'hl_film', x: '自動剪成有音樂的直式影片，可以存到手機、傳給好友，或分享到 LINE、IG。', b: ['分享時選 IG 的「動態」「限時動態」就能發新貼文']},
    {t: '週、月、年回顧', s: 'hl_home', x: '把這段時間的戰績和最精彩的幾步剪成一支影片。'}]],
  ['📚', '紀錄檢討', '每一局都會自動存下來。', [
    {t: '對局紀錄', s: 'rec_all', x: '從首頁打開，先看總勝率和每種遊戲玩了幾局。點一種遊戲，才會列出那一種的對局。', b: ['棋類、牌桌、環遊地王都在這裡', '按「選取」可以一次刪很多局，「選這一天」會勾選當天全部', '想讓勝率重新算：按「清空全部紀錄」，或進到某一種遊戲只清那一種', '收藏的局不會被整批選到']},
    {t: '找到那一局', s: 'rec_list', x: '照日期排好，可以只看贏的、輸的或收藏的。點一局就能回放、檢討、收藏或刪除。', b: ['收藏的對局不會被自動清掉', '環遊地王規則更新後，舊的對局不能回放']},
    {t: '一局結束', s: 'rec_end', x: '結算畫面可以再來一局、離開，或按右上角 ✕ 先看牌桌。'},
    {t: '回放', s: 'rec_play', x: '下方是播放按鈕，可以拖曳進度、調速度。檢討過的局，播到失誤會自動停。', b: ['右下角的眼睛：攤開大家的牌', '上方的學士帽：AI 檢討這一局', '環遊地王也能拖曳，會跳到那一回合接著演']},
    {t: 'AI 檢討', s: 'rec_rv', x: '只用你當時看得到的牌來判斷，標出失誤和好棋，說明原因，並建議更好的選擇。'}]],
  ['⚙️', '設定備份', '調成你喜歡的樣子，換手機也不怕。', [
    {t: '下棋操作', s: 'set_drop', x: '落子方式、音效、座標和五種棋盤材質都在這裡。', b: ['撲克牌背面也能自己選：10 種花紋、10 種顏色加自訂顏色、3 種邊框']},
    {t: '外觀', s: 'set_look', x: '立體或平面的介面、深色或淺色主題、八種重點顏色，還有四種文字大小。'},
    {t: 'App 圖示', live: 'look', x: '七款圖示可以選，手機桌面的圖示會一起換。'},
    {t: '震動', s: 'set_hap', x: '有關閉、弱、中、強四種。也可以選只有按鈕和落子才震動。'},
    {t: '直式與橫式', s: 'set_ori', x: '牌桌和環遊地王可以每個遊戲分開選，棋盤遊戲固定直式。'},
    {t: '看圖和講解', s: 'set_ai', x: '下棋和分析都是離線的。看照片或請 AI 講解要用 Gemini，在設定貼上自己的金鑰，可以免費申請。'},
    {t: 'Google 登入備份', s: 'set_gd', x: '登入後，資料會自動存到你自己的 Google 雲端硬碟。換手機登入同一個帳號，按「還原」就全部回來。', b: ['環遊地王、牌桌、棋類紀錄都包含在內', '每支手機各存一份，兩邊的紀錄可以合併', '點帳號可以換帳號或登出']},
    {t: '匯出與匯入', s: 'set_bak', x: '不想登入也沒關係。按「匯出備份」存成檔案，換手機後再「匯入備份」。'},
    {t: '更新', s: 'set_upd', x: '有新版會自動提醒，按「下載並安裝」就會升級，紀錄和設定都會保留。', b: ['跳出 Play 安全防護時，按「掃描應用程式」就能繼續']},
    {t: 'iPhone 與電腦', s: 'pwa', x: '用網頁版。iPhone 和 iPad 用 Safari 打開，按「分享 → 加入主畫面」，就像 App 一樣全螢幕。'}]]
];
/* 從遊戲資料自動產生的頁：角色技能、道具，數字永遠和遊戲一致 */
const BKG = {
  cast: () => { const L = CAST.filter(c => MOD.SK[c.id]), n = 4, P = []; for (let i = 0; i < L.length; i += n) P.push({t: `角色技能 ${i / n + 1}`, g: L.slice(i, i + n).map(c => `<li><span class="bkav" style="background:${c.bg}">${chib(c.id, 'n')}</span><div><b>${c.n}<em>${MOD.SK[c.id][0]}</em></b><small>${MOD.SK[c.id][1].replace(/（\$[\d,]+ 起，每圈多 \$[\d,]+，最多 \$[\d,]+）/g, '').replace(/（上限 \$[\d,]+，每圈多 \$[\d,]+，最多 \$[\d,]+）/g, '')}</small></div></li>`).join('') + `<li class="bkFn">獎金 $${n$(MOD.skA[0])} 起，每圈多 $${n$(MOD.skA[1])}，上限 $${n$(MOD.SKCAP)}</li>`}); return P; },
  items: () => { const L = MOD.IT, n = 7, P = []; for (let i = 0; i < L.length; i += n) P.push({t: `道具一覽 ${i / n + 1}`, g: L.slice(i, i + n).map(I => `<li><span class="bkic">${I.i}</span><div><b>${I.n}</b><small>${I.d}</small></div></li>`).join('')}); return P; }
};
/* 可以親手玩的小示範；回傳停止函式 */
const GLive = {
  drop(b) { b.innerHTML = `<div class="seg">${Object.entries(DROP).map(([k, v]) => `<button data-d="${k}" class="${S.drop === k ? 'on' : ''}">${v[0]}</button>`).join('')}</div><div class="gl"></div><div class="cfmH gs">在棋盤上下一手試試看</div>`; const s = St.make('go', {n: 9, b: ['E5'], w: ['C7'], komi: 7.5}); let T; const mk = () => { T = Table($('.gl', b), {s: () => s, can: () => true, noHover: true, play: mv => { St.play(s, mv); clack(); T.draw(true); thud(34); $('.gs', b).innerHTML = `✅ 成功下在 <b>${mv}</b>，就是這樣！`; }}); T.draw(); }; mk(); b.onclick = e => { const x = e.target.closest('[data-d]'); if (!x) return; S.drop = x.dataset.d; saveS(); $$('[data-d]', b).forEach(q => q.classList.toggle('on', q === x)); mk(); $('.gs', b).textContent = DROP[S.drop][1]; }; },
  /* 照片 → 掃描 → 棋盤 */
  scan(b) { b.innerHTML = '<div class="gl scn"><div class="bdWrap"><canvas></canvas></div><i class="scL"></i></div><div class="cfmH gs"></div>'; const V = BoardView($('canvas', b), {size: Math.min(BK.lz(), b.clientWidth - 20)}), B = 'D3 E3 F4 G4 G3 G2 H2 H1'.split(' '), W = 'C4 D4 E4 F5 G5 H6 H4 H3 J2 C3 C2 C1'.split(' '), s = St.make('go', {n: 9, b: B, w: W}), m = St.draw(s); let k = 0; const box = $('.scn', b), tick = () => { k = (k + 1) % 4; box.dataset.k = k; $('.gs', b).textContent = ['① 上傳一張截圖或照片', '② AI 掃描棋盤，找出格線和棋子', '③ 辨識完成，有錯可以點棋盤修正', '④ 立刻標出要點：紅圈就是雙方必爭的地方'][k]; V.set(m, {marks: k === 3 ? [{i: St.ix(s, 'E1'), t: 'ring', c: '#d2603a'}] : []}); if (k === 3) clackQ(); }; tick(); k = -1; tick(); const t = setInterval(tick, 2100); return () => clearInterval(t); },
  /* 親手解一題 */
  pz(b) { const p = PZD.go.find(x => x.lv === 1 && x.type === 'life' && x.reg.length < 7) || PZD.go[0], s0 = () => St.make('go', p.init); let s = s0(), T; b.innerHTML = `<div class="cfmH gs"></div><div class="gl"></div>`; const say = h => { $('.gs', b).innerHTML = h; }; const mk = () => { s = s0(); T = Table($('.gl', b), {s: () => s, can: () => !s.i, noHover: true, view: () => PZ.view(p, 'go'), deco: () => ({marks: s.i ? [] : [{i: St.ix(s, p.tgt), t: 'ring', c: '#d2603a'}]}), play: mv => { const ok = mv === p.sol[0]; St.play(s, mv); clack(); T.draw(true); thud(ok ? 70 : 40); b.classList.remove('yes', 'no'); void b.offsetWidth; b.classList.add(ok ? 'yes' : 'no'); say(ok ? `🎉 答對了！<b>${mv}</b> 就是眼位的要點` : `❌ ${mv} 不行，對方會搶下 <b>${p.sol[0]}</b>。再試一次`); if (!ok) setTimeout(() => document.body.contains(b) && mk(), 1700); }}); T.draw(); }; mk(); say(`親手解一題：<b>${PZ.goal({...p, g: 'go'})}</b>（紅圈是目標）`); },
  /* 兩支手機輪流落子 */
  net(b) { b.innerHTML = '<div class="gnt"><div><small>你</small><canvas></canvas></div><span class="gnA">✉️</span><div><small>朋友</small><canvas></canvas></div></div><div class="cfmH gs"></div>'; const C = $$('canvas', b), z = Math.floor(Math.min(170, (b.clientWidth - 92) / 2)), V = C.map(c => BoardView(c, {small: true, size: z})), M = ['h2e2', 'h9g7', 'h0g2', 'i9h9', 'i0h0', 'g6g5', 'c3c4', 'b9c7'], s = St.make('xq'); let k = 0; const A = $('.gnA', b); const tick = () => { if (k >= M.length) { k = 0; s.mv = []; s.i = 0; } const w = k % 2; St.play(s, M[k++]); const d = St.draw(s); V[w].set(d, {}, true); A.className = 'gnA'; void A.offsetWidth; A.className = 'gnA ' + (w ? 'l' : 'r'); setTimeout(() => document.body.contains(b) && V[1 - w].set(d, {}, true), 620); $('.gs', b).textContent = (w ? '朋友' : '你') + '走了一步，另一邊馬上收到'; }; const d0 = St.draw(s); V.forEach(v => v.set(d0)); const t = setInterval(tick, 1700); return () => clearInterval(t); },
  /* 引擎賽跑 */
  eng(b) { const L = [['內建引擎', 2, '#9a8f7e'], ['Fairy-Stockfish', 4, '#5a7a44'], ['Stockfish・Pikafish・KataGo・Edax・Rapfi', 5, '#b3542f']]; b.innerHTML = `<div class="gEn">${L.map(x => `<div><small>${x[0]}</small><span><i style="--w:${x[1] * 20}%;background:${x[2]}"></i></span></div>`).join('')}</div><div class="cfmH gs">棋力示意：同樣的思考時間，看得越遠越準</div>`; const t = setInterval(() => { const e = $('.gEn', b); if (e) { e.classList.remove('go'); void e.offsetWidth; e.classList.add('go'); } }, 3600); $('.gEn', b).classList.add('go'); return () => clearInterval(t); },
  /* 定石一步一步長出來 */
  joseki(b) { b.innerHTML = '<div class="gl"><div class="bdWrap"><canvas></canvas></div></div><div class="cfmH gs"></div>'; const V = BoardView($('canvas', b), {size: Math.min(BK.lz(), b.clientWidth - 20)}), M = 'Q16 R17 Q17 R16 R15 S15 S14 R14'.split(' '), T = ['黑占星位', '白點三三，AI 時代最常見的侵入', '黑擋住一邊', '白退，準備活在角上', '黑扳，壓低白棋', '白反扳', '黑打吃', '白斷，戰鬥開始']; const s = St.make('go', {n: 19}); let k = 0; const tick = () => { if (k >= M.length) { k = 0; s.mv = []; s.i = 0; } St.play(s, M[k]); V.set(St.draw(s), {view: [9, 0, 18, 9], nums: s.mv.map((m, j) => ({i: St.ix(s, m), x: j + 1, col: j % 2 + 1}))}, true); $('.gs', b).innerHTML = `<b>${k + 1}</b>　${T[k]}`; k++; }; tick(); const t = setInterval(tick, 1500); return () => clearInterval(t); },
  cast(b) { let k = 0; b.innerHTML = '<div class="gCs"></div><div class="cfmH gs"></div>'; const M = ['joy', 'n', 'wow', 'mad', 'sad'], T = {joy: 'hu', n: 'think', wow: 'gun', mad: 'pon', sad: 'lose'}; const tick = () => { const c = CAST[k % 8], m = M[k % 5]; $('.gCs', b).innerHTML = `<span class="pop2" style="background:${c.bg}">${chib(c.id, m)}</span>`; $('.gs', b).innerHTML = `<b>${c.n}</b>：「${c.L[T[m]]}」`; k++; }; tick(); b.onclick = () => { tick(); const c = CAST[(k - 1) % 8]; Vo.say(c.id, T[M[(k - 1) % 5]]); }; const t = setInterval(tick, 2300); return () => clearInterval(t); },
  look(b) { let k = 0; b.innerHTML = '<div class="lkP"><div class="lkI"></div><b></b></div>'; const tick = () => { const I = $('.lkI', b); I.innerHTML = LOOK.icons[k % LOOK.icons.length][1]; I.classList.remove('pop'); void I.offsetWidth; I.classList.add('pop'); $('.lkP b', b).textContent = LOOK.icons[k % LOOK.icons.length][0]; k++; }; tick(); const t = setInterval(tick, 1500); return () => clearInterval(t); }
};
const clackQ = () => {};

/* ============================================================
   翻頁引擎
   ============================================================ */
const BK = {el: null, i: 0, P: null, L: new Map(), busy: 0, stop: null,
  /* 攤平成一頁一頁：封面、目錄、每一章的扉頁和內頁、封底 */
  build() { const C = BKC(), P = [{k: 'cover'}, {k: 'toc'}]; BK.C = C.map(([ic, t, d, pg], c) => { const at = P.length; P.push({k: 'open', c, ic, t, d, L: pg}); pg.forEach(p => P.push({k: p.live ? 'live' : p.g ? 'grid' : 'pic', c, ...p})); return {ic, t, at, n: pg.length}; }); P.push({k: 'end'}); if (P.length % 2) P.splice(P.length - 1, 0, {k: 'note'}); BK.P = P; },
  html(i) { const p = BK.P[i], ch = p.c != null ? BK.C[p.c] : null, no = i, hd = ch ? `<header><span>${ch.ic} ${ch.t}</span></header>` : '', ft = `<footer><i></i><b>${no}</b><i></i></footer>`;
    if (p.k === 'cover') return `<div class="bkCv"><div class="bkCi">${myIcon()}</div><h1>${APP_NAME}</h1><h3>使用說明書</h3><i class="bko"></i><small>第 ${APP_VER.split('.').slice(0, 2).join('.')} 版</small><p>往左滑，翻開第一頁</p></div>`;
    if (p.k === 'end') return `<div class="bkCv end"><i class="bko"></i><h3>祝你玩得開心</h3><small>${APP_NAME}</small></div>`;
    if (p.k === 'note') return `<div class="bkNt"><i class="bko"></i><p>這一頁留白</p></div>${ft}`;
    if (p.k === 'toc') return `<h2 class="c">目錄</h2><div class="bkToc">${BK.C.map(c => `<button data-go="${c.at}"><i>${c.ic}</i><b>${c.t}</b><em>${c.at}</em></button>`).join('')}</div>${ft}`;
    if (p.k === 'open') return `<div class="bkOp"><small>第 ${'一二三四五六七八九十'[p.c] || '十' + '一二三'[p.c - 10]} 章</small><div class="bkb">${p.ic}</div><h1>${p.t}</h1><i class="bko"></i><p>${p.d}</p></div><div class="bkIx ${p.L.length > 32 ? 'mny xl x3' : p.L.length > 21 ? 'mny xl' : p.L.length > 14 ? 'mny' : ''}">${BK.ix(p, i)}</div>${ft}`;
    const tx = `<div class="bkTx"><p>${p.x || ''}</p>${p.b ? `<ul>${p.b.map(x => `<li>${x}</li>`).join('')}</ul>` : ''}</div>`;
    if (p.k === 'grid') return `${hd}<h2>${p.t}</h2><ul class="bkGr">${p.g}</ul>${ft}`;
    if (p.k === 'live') return `${hd}<h2>${p.t}</h2><div class="bkLv bkTry"></div>${tx}${ft}`;
    const g = GSH[p.s]; return `${hd}<h2>${p.t}</h2><figure class="bkFg">${g ? `<div class="bkm" data-r="${g.r}"><img alt="${esc(p.t)}" src="${g.s}" draggable="false"><em class="bkZ">${ik('search')}</em>${g.b ? `<i class="bkr" style="left:${g.b[0]}%;top:${g.b[1]}%;width:${g.b[2]}%;height:${g.b[3]}%"></i>` : ''}</div>` : ''}</figure>${tx}${ft}`; },
  /* 扉頁上的小目錄：同一系列（道具一覽 1、2…）只列一次 */
  ix(p, i) { const s = new Set(), L = p.L.map((x, k) => [x.t.replace(/ \d+$/, ''), i + 1 + k]).filter(([t]) => !s.has(t) && s.add(t)); return L.map(([t, n]) => `<button data-go="${n}">${t}</button>`).join(''); },
  /* ---------- 尺寸 ---------- */
  size() { const w = $('.bkW', BK.el), W = w.clientWidth; let H = w.clientHeight; BK.sp = W >= 860 && H >= 520; BK.row = !BK.sp && W > H * 1.12; /* 橫放時標題列會收起來，要重新量高度 */ BK.el.classList.toggle('row', BK.row); if (BK.row) H = w.clientHeight; if (BK.sp) { BK.h = Math.min(H, 860); BK.w = Math.floor(Math.min(W / 2, BK.h * .74, 620)); } else { BK.w = BK.row ? Math.min(W, 1000) : Math.min(W, 640); BK.h = BK.row ? H : Math.min(H, Math.round(BK.w * 2.05)); } const S = BK.S; S.style.width = (BK.sp ? BK.w * 2 : BK.w) + 'px'; S.style.height = BK.h + 'px'; S.style.setProperty('--w', BK.w + 'px'); S.style.setProperty('--h', BK.h + 'px'); BK.el.classList.toggle('sp', BK.sp); BK.el.classList.toggle('row', BK.row); BK.ox = BK.sp ? BK.w : 0; BK.D = 2 * (BK.w + BK.h); S.style.setProperty('--d', BK.D + 'px'); },
  /* 一頁＝外框（用來裁切）＋內頁；平常外框不裁切 */
  leaf(i) { if (i < 0 || i >= BK.P.length) return null; let l = BK.L.get(i); if (l) return l; const p = BK.P[i], e = el(`<div class="bkLf" data-i="${i}"><div class="bkPg k-${p.k}"><div class="bki">${BK.html(i)}</div><i class="bkg"></i><i class="bkc"></i><i class="bks"></i></div></div>`); l = {i, p, e, g: e.firstElementChild, n: $('.bki', e), crl: $('.bkc', e), shd: $('.bks', e)}; e.style.visibility = 'hidden'; BK.S.append(e); BK.L.set(i, l); BK.fit(l); $$('img', e).forEach(m => m.decode && m.decode().catch(() => {})); return l; },
  /* 自動調整：先試大字，圖片放得下理想大小就用它，不行再縮小字 */
  fit(l) { const n = l.n, fg = $('.bkFg', n), im = $('.bkm', n), lv = $('.bkLv', n); n.style.removeProperty('--fs'); const over = () => n.scrollHeight > n.clientHeight + 1; if (!im) { for (const f of [1.1, 1.05, 1, .95, .9, .86, .82, .78].concat(BK.row || BK.w < 340 ? [.74, .7, .66, .62] : [])) { n.style.setProperty('--fs', f); if (!over()) break; } if (lv) l.lvh = lv.clientHeight; return; }
    const r = +im.dataset.r || 1; for (const f of [1.12, 1.06, 1, .95, .9, .86, .82].concat(BK.row ? [.78, .74, .7] : [])) { n.style.setProperty('--fs', f); im.style.width = im.style.height = '0px'; const w = fg.clientWidth, h = fg.clientHeight, ih = w / r, k = Math.min(ih, h); im.style.height = Math.floor(k) + 'px'; im.style.width = Math.floor(k * r) + 'px'; /* 整頁的直式截圖：夠大就好，不必佔滿寬度 */ if (!over() && (k >= Math.min(ih * .9, BK.h * .54) || f <= .9 && k >= Math.min(ih * .7, BK.h * .5))) break; } },
  /* 擺好現在這一頁（和對面那頁）、下面一頁 */
  rest() { const i = BK.i, S = BK.sp, keep = new Set(), put = (k, left, z) => { const l = BK.leaf(k); if (!l) return; keep.add(k); l.e.className = 'bkLf' + (left ? ' lf' : ''); l.e.style.cssText = `visibility:visible;z-index:${z}`; l.g.style.cssText = left ? `transform:translate3d(${-BK.w}px,0,0)` : ''; l.crl.style.cssText = l.shd.style.cssText = ''; };
    if (S) { put(i - 1, 1, 3); put(i, 0, 3); [i - 3, i - 2, i + 1, i + 2].forEach(k => { if (BK.leaf(k)) keep.add(k); }); } else { put(i, 0, 3); [i - 1, i + 1].forEach(k => { if (BK.leaf(k)) keep.add(k); }); }
    BK.L.forEach((l, k) => { if (!keep.has(k)) { l.e.remove(); BK.L.delete(k); } else if (l.e.style.zIndex !== '3') { l.e.style.cssText = 'visibility:hidden;z-index:1'; l.g.style.cssText = ''; } }); BK.nav(); },
  nav() { const n = BK.P.length, e = BK.el; $('.bkPn b', e).textContent = BK.i ? BK.i : '封面'; $('.bkPn small', e).textContent = '／' + (n - 1); $('.bkBr i', e).style.transform = `scaleX(${BK.i / (n - 1)})`; $('[data-b=p]', e).disabled = BK.i <= 0; $('[data-b=n]', e).disabled = BK.i >= n - 1; e.style.setProperty('--thick', (1 - BK.i / n).toFixed(3)); const c = BK.P[BK.i].c; $('.bkT b', e).textContent = c != null ? BK.C[c].t : '說明書'; },
  /* 互動示範：翻到了、停好了才開始動，離開就停 */
  live() { BK.quiet(); const ks = BK.sp ? [BK.i - 1, BK.i] : [BK.i]; BK.stop = ks.map(k => { const l = BK.L.get(k); if (!l || l.p.k !== 'live') return null; return BK.demo($('.bkLv', l.n), l.p.live); }).filter(f => typeof f === 'function'); },
  /* 示範棋盤先放大，放不下就縮小到剛好 */
  lz: () => BK.lzv || 250, mn: () => BK.row ? 96 : 130,
  demo(b, k) { let z = Math.min(b.clientWidth - 22, 340), f = null; for (let n = 0; n < 4; n++) { b.innerHTML = '<div class="bkx"></div>'; const x = b.firstElementChild; BK.lzv = z; x.style.setProperty('--lz', z + 'px'); try { f = GLive[k](x); } catch (e) { console.info('示範', e.message); return null; } const o = x.scrollHeight - b.clientHeight; if (o <= 0 || z <= BK.mn()) break; if (typeof f === 'function') f(); f = null; z = Math.max(BK.mn(), z - o - 2); } return f; },
  quiet() { (BK.stop || []).forEach(f => f()); BK.stop = null; },
  /* ---------- 紙張彎曲的幾何：角落從 C 移到 P，摺線是兩點的中垂線 ---------- */
  pose(T, x, y) { const W = BK.w, H = BK.h, D = BK.D, cy = T.cy; /* 紙不能從書脊扯開 */ const dy = y - cy, m = W - .01, q = Math.hypot(x, dy); if (q > m) { x *= m / q; y = cy + dy * m / q; } let ux = W - x, uy = cy - y, n = Math.hypot(ux, uy); if (n < .5) { ux = 1; uy = 0; n = 1; } else { ux /= n; uy /= n; } const mx = (W + x) / 2, my = (cy + y) / 2, tx = mx - (ux * D - uy * D / 2), ty = my - (uy * D + ux * D / 2), M = (a, b, c, d, e, f) => `matrix(${a.toFixed(5)},${b.toFixed(5)},${c.toFixed(5)},${d.toFixed(5)},${e.toFixed(2)},${f.toFixed(2)})`, A = [ux, uy, -uy, ux, tx, ty], inv = [ux, -uy, uy, ux, -(ux * tx + uy * ty), uy * tx - ux * ty], mul = (p, r) => [p[0] * r[0] + p[2] * r[1], p[1] * r[0] + p[3] * r[1], p[0] * r[2] + p[2] * r[3], p[1] * r[2] + p[3] * r[3], p[0] * r[4] + p[2] * r[5] + p[4], p[1] * r[4] + p[3] * r[5] + p[5]];
    const c2 = ux * ux - uy * uy, s2 = 2 * ux * uy, k = 2 * (mx * ux + my * uy), F = [c2, s2, -s2, c2, -c2 * W + k * ux, -s2 * W + k * uy], Fi = [c2, -s2, s2, c2, -(c2 * F[4] + s2 * F[5]), s2 * F[4] - c2 * F[5]];
    T.f.e.style.transform = T.b.e.style.transform = M(...A); T.f.g.style.transform = M(...inv); T.b.g.style.transform = M(...mul(inv, F)); T.b.crl.style.transform = M(...mul(Fi, A)); const lift = Math.sin(Math.PI * Math.min(1, Math.max(0, (W - x) / (2 * W)))); if (T.u) { T.u.shd.style.transform = M(...A); T.u.shd.style.opacity = (.25 + .75 * lift).toFixed(3); } T.x = x; T.y = y; },
  /* 準備翻頁：dir 1 往後、-1 往前；to 可以直接跳到任何一頁 */
  grab(dir, to, top) { if (BK.busy) return null; const S = BK.sp, i = BK.i; let j = to != null ? to : i + dir * (S ? 2 : 1); if (S) j += j % 2; j = Math.max(0, Math.min(BK.P.length - 1, j)); if (j === i) return null; dir = j > i ? 1 : -1; const a = dir > 0 ? i : j, z = dir > 0 ? j : i, f = BK.leaf(a), u = BK.leaf(z), b = S ? BK.leaf(z - 1) : BK.back(); BK.quiet(); BK.busy = 1; const T = {dir, j, f, u, b, cy: top ? 0 : BK.h, x: 0, y: 0};
    const on = (l, c, zi) => { l.e.className = 'bkLf ' + c; l.e.style.cssText = `visibility:visible;z-index:${zi}`; l.g.style.cssText = ''; }; on(f, 'cut', 5); on(b, 'cut bkk', 6); on(u, '', 2); u.shd.style.cssText = 'opacity:1'; if (S) { const lf = BK.leaf(a - 1); if (lf) { on(lf, 'lf', 2); lf.g.style.transform = `translate3d(${-BK.w}px,0,0)`; } } BK.S.classList.add('go'); BK.pose(T, dir > 0 ? BK.w : -BK.w, T.cy); return T; },
  /* 直式的書頁背面是空白的紙 */ back() { let l = BK.bl; if (!l || !l.e.isConnected) { const e = el('<div class="bkLf"><div class="bkPg k-back"><i class="bkc"></i></div></div>'); BK.S.append(e); l = BK.bl = {e, g: e.firstElementChild, crl: $('.bkc', e)}; } return l; },
  /* 放開手：翻過去，或是落回來 */
  fly(T, ok, fast) { const W = BK.w, x0 = T.x, y0 = T.y, x1 = (T.dir > 0) === !!ok ? -W : W, dist = Math.abs(x1 - x0) / (2 * W), ms = Math.max(170, (fast ? 420 : 640) * Math.pow(dist, .7)), t0 = performance.now(), arc = dist * BK.h * .17 * (T.cy ? -1 : 1); let hit = 0; if (ok) { buzzAt = 0; buzz(7); BK.snd(); } return new Promise(res => { const fr = now => { if (!BK.el) return res(); const t = Math.min(1, (now - t0) / ms), k = t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; BK.pose(T, x0 + (x1 - x0) * k, y0 + (T.cy - y0) * k + arc * Math.sin(Math.PI * k)); if (ok && !hit && t > .46) { hit = 1; buzzAt = 0; buzz(5); } if (t < 1) return requestAnimationFrame(fr); if (ok) { buzzAt = 0; buzz(20); BK.i = T.j; S.bkP = BK.i; saveS(); } BK.S.classList.remove('go'); if (BK.bl) BK.bl.e.style.visibility = 'hidden'; BK.busy = 0; T.u.shd.style.cssText = ''; BK.rest(); requestAnimationFrame(() => BK.el && !BK.busy && BK.live()); res(); }; requestAnimationFrame(fr); }); },
  /* 不想看動畫的人：直接換頁 */
  go(dir, to) { if (matchMedia('(prefers-reduced-motion:reduce)').matches) { const j = Math.max(0, Math.min(BK.P.length - 1, to != null ? to : BK.i + dir * (BK.sp ? 2 : 1))); BK.quiet(); BK.i = BK.sp ? j + j % 2 : j; BK.rest(); BK.live(); return; } const T = BK.grab(dir, to); if (T) BK.fly(T, true); },
  /* 紙張摩擦的沙沙聲 */
  snd() { if (S.sound === false) return; try { const C = Sfx.c(), n = C.sampleRate * .34 | 0, B = BK.nb || (BK.nb = (() => { const b = C.createBuffer(1, n, C.sampleRate), d = b.getChannelData(0); let l = 0; for (let i = 0; i < n; i++) { const t = i / n; l = l * .55 + (Math.random() * 2 - 1) * .45; d[i] = l * Math.sin(Math.PI * Math.min(1, t * 1.15)) ** 1.6 * (.55 + .45 * Math.sin(t * 34)); } return b; })()), s = C.createBufferSource(), f = C.createBiquadFilter(), g = C.createGain(), a = C.currentTime; s.buffer = B; s.playbackRate.value = .9 + Math.random() * .25; f.type = 'bandpass'; f.Q.value = .7; f.frequency.setValueAtTime(1500, a); f.frequency.linearRampToValueAtTime(3600, a + .3); g.gain.value = .32; s.connect(f); f.connect(g); g.connect(C.destination); s.start(); } catch (e) {} },
  /* 點圖片放大看整個畫面 */ zoom(m) { const w = el(`<div class="mdV bkV" role="dialog" aria-label="放大的圖片"><div class="mdB"><div>${m.innerHTML}</div></div><p class="bkVh">點一下關閉</p></div>`), r = +m.dataset.r || 1; w.style.setProperty('--r', r); document.body.append(w); requestAnimationFrame(() => w.classList.add('on')); const me = {el: w, close() { const i = sheets.indexOf(me); if (i >= 0) sheets.splice(i, 1); w.classList.remove('on'); setTimeout(() => w.remove(), 220); }}; sheets.push(me); /* 放開手指後瀏覽器會再補送一次點擊，會落在剛打開的大圖上；要先在大圖上重新按下才算關閉 */ let dn = 0; w.addEventListener('pointerdown', () => { dn = 1; }); w.addEventListener('click', e => { e.stopPropagation(); if (dn) me.close(); }); buzz(8); },
  /* ---------- 手勢 ---------- */
  hands() { const s = $('.bkW', BK.el); let d = null; s.addEventListener('pointerdown', e => { if (BK.busy || d || e.button) return; if (e.target.closest('.bkTry,button,a,input')) { if (e.target.closest('.bkTry')) return; } const r = BK.S.getBoundingClientRect(); d = {id: e.pointerId, x: e.clientX, y: e.clientY, r, t: performance.now(), px: e.clientX, v: 0, btn: !!e.target.closest('button,a')}; });
    s.addEventListener('pointermove', e => { if (!d || e.pointerId !== d.id) return; const dx = e.clientX - d.x, dy = e.clientY - d.y, now = performance.now(); if (!d.T) { if (Math.abs(dx) < 9 || Math.abs(dx) < Math.abs(dy) * 1.1) return; d.T = BK.grab(dx < 0 ? 1 : -1, null, d.y < d.r.top + d.r.height * .4); if (!d.T) { d = null; return; } try { s.setPointerCapture(e.pointerId); } catch (x) {} d.x = e.clientX; buzz(5); d.lt = now; } d.v = d.v * .6 + (e.clientX - d.px) / Math.max(1, now - (d.lt || now - 8)) * .4; d.px = e.clientX; d.lt = now; const T = d.T, k = e.clientX - d.x, W = BK.w, g = BK.sp ? 1.15 : 1.7, x = T.dir > 0 ? W + Math.min(0, k) * g : -W + Math.max(0, k) * g; d.nx = x; d.ny = T.cy + (e.clientY - d.y) * .35 * Math.min(1, Math.abs(k) / 60); if (!d.q) { d.q = requestAnimationFrame(() => { if (!d || !d.T) return; d.q = 0; BK.pose(d.T, Math.max(-W, Math.min(W, d.nx)), d.ny); }); } });
    const up = e => { if (!d || e.pointerId !== d.id) return; const q = d; d = null; if (q.q) cancelAnimationFrame(q.q); if (q.T) { const p = q.T.dir > 0 ? (BK.w - q.T.x) / (2 * BK.w) : (q.T.x + BK.w) / (2 * BK.w), v = -q.v * q.T.dir; BK.fly(q.T, e.type !== 'pointercancel' && (v > .35 || p > .33 && v > -.25), true); return; } if (q.btn || e.type === 'pointercancel' || performance.now() - q.t > 450 || Math.hypot(e.clientX - q.x, e.clientY - q.y) > 9) return; if (BK.tapd && BK.tapd(e)) return; const im = e.target.closest('.bkm') || document.elementFromPoint(e.clientX, e.clientY)?.closest('.bkm'); if (im) return BK.zoom(im); const x = (e.clientX - q.r.left) / q.r.width; if (x > .72) BK.go(1); else if (x < .28) BK.go(-1); };
    s.addEventListener('pointerup', up); s.addEventListener('pointercancel', up); },
  keys(e) { if (!BK.el || sheets[sheets.length - 1] !== BK.me) return; if (/^(ArrowRight|PageDown| )$/.test(e.key)) { e.preventDefault(); BK.go(1); } else if (/^(ArrowLeft|PageUp)$/.test(e.key)) { e.preventDefault(); BK.go(-1); } },
  open(at) { if (BK.el) return; BK.build(); const n = BK.P.length; BK.i = Math.max(0, Math.min(n - 1, at != null ? (BK.C[at] || {at: 0}).at : S.bkP || 0)); BK.L = new Map(); BK.bl = null; BK.busy = 0; const e = BK.el = el(`<div class="bok" role="dialog" aria-label="說明書"><div class="bkT"><span></span><b></b><button class="btn" data-b="x" aria-label="關閉說明書"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div><div class="bkW"><div class="bkS"><i class="bkEd"></i><i class="bkSpn"></i></div></div><div class="bkBr"><i></i></div><div class="bkN"><button class="btn" data-b="p" aria-label="上一頁"><svg viewBox="0 0 24 24"><path d="M14.5 5.5 8 12l6.5 6.5"/></svg><span>上一頁</span></button><button class="btn" data-b="t"><span>目錄</span><em class="bkPn"><b></b><small></small></em></button><button class="btn pri" data-b="n" aria-label="下一頁"><span>下一頁</span><svg viewBox="0 0 24 24"><path d="M9.5 5.5 16 12l-6.500 6.500"/></svg></button></div></div>`); document.body.append(e); BK.S = $('.bkS', e); const me = BK.me = {el: e, closed: false, close() { if (me.closed) return; me.closed = true; const i = sheets.indexOf(me); if (i >= 0) sheets.splice(i, 1); BK.quiet(); removeEventListener('resize', BK.rs); removeEventListener('keydown', BK.keys); e.classList.remove('on'); BK.el = null; setTimeout(() => e.remove(), 260); }}; sheets.push(me); BK.size(); if (BK.sp) BK.i += BK.i % 2; BK.rest(); BK.hands(); requestAnimationFrame(() => requestAnimationFrame(() => { e.classList.add('on'); BK.live(); }));
    BK.rs = debounce(() => { if (!BK.el || BK.busy) return; const w = $('.bkW', e), k = w.clientWidth + 'x' + w.clientHeight; if (k === BK.wh) return; BK.wh = k; BK.quiet(); BK.L.forEach(l => l.e.remove()); BK.L.clear(); BK.size(); if (BK.sp) BK.i += BK.i % 2; BK.rest(); BK.live(); }, 180); BK.wh = $('.bkW', e).clientWidth + 'x' + $('.bkW', e).clientHeight; addEventListener('resize', BK.rs); addEventListener('keydown', BK.keys); if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { if (BK.el === e && !BK.busy) BK.L.forEach(BK.fit); });
    e.addEventListener('click', ev => { const g = ev.target.closest('[data-go]'); if (g) { thud(8); return BK.go(0, +g.dataset.go); } const b = ev.target.closest('[data-b]'); if (!b) return; const k = b.dataset.b; if (k === 'x') me.close(); else if (k === 'p') BK.go(-1); else if (k === 'n') BK.go(1); else if (k === 't' && BK.i !== 1) BK.go(0, 1); }); return me; }
};
function guide(at) { return BK.open(at); }
