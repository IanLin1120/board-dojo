/* ============================================================
   大富翁：規則、地圖、道具、角色技能、機會命運、電腦決策（沒有畫面，畫面在 s_mono）
   金額單位：元；地圖大小決定格數、道具屋數量、起始資金
   ============================================================ */
const MOD = {
  /* 地圖：每張地圖的地名照順序放在地產格上（越後面越貴），style 決定房子長什麼樣子 */
  MAPS: {
    tw: {n: '台灣', ic: '🇹🇼', st: 'tw', sea: '#4fa3c7', land: '#8cc27a', P: ['澎湖', '金門', '馬祖', '綠島', '蘭嶼', '台東', '屏東', '墾丁', '花蓮', '太魯閣', '宜蘭', '南投', '日月潭', '阿里山', '雲林', '嘉義', '彰化', '苗栗', '新竹', '桃園', '基隆', '九份', '淡水', '台南', '台中', '高雄', '新北', '台北']},
    tpe: {n: '台北市', ic: '🏙️', st: 'tw', sea: '#5a9fc2', land: '#93c483', P: ['關渡', '北投溫泉', '貓空', '南港', '內湖', '文山', '萬華', '大同', '大稻埕', '迪化街', '士林夜市', '饒河夜市', '天母', '陽明山', '公館', '松山', '中山', '中正', '華山', '松菸', '西門町', '象山', '東區', '大安', '信義', '台北 101', '仁愛路', '敦化南路']},
    jp: {n: '日本', ic: '🇯🇵', st: 'jp', sea: '#4b8fc4', land: '#9cc88a', P: ['沖繩', '鹿兒島', '熊本', '別府', '由布院', '長崎', '福岡', '宮島', '廣島', '神戶', '奈良', '白川鄉', '金澤', '函館', '小樽', '札幌', '仙台', '日光', '輕井澤', '伊豆', '箱根', '富士山', '鎌倉', '名古屋', '橫濱', '京都', '大阪', '東京']},
    kr: {n: '韓國', ic: '🇰🇷', st: 'kr', sea: '#4f95c0', land: '#96c487', P: ['統營', '麗水', '安東', '全州', '光州', '大田', '大邱', '慶州', '春川', '南怡島', '江陵', '束草', '雪嶽山', '水原', '仁川', '濟州', '西面', '海雲台', '釜山', '東大門', '弘大', '梨泰院', '北村', '景福宮', '明洞', '汝矣島', '江南', '首爾']},
    cn: {n: '中國', ic: '🏯', st: 'cn', sea: '#4a8fbd', land: '#a2c483', P: ['烏魯木齊', '拉薩', '大理', '麗江', '昆明', '桂林', '張家界', '黃山', '長沙', '武漢', '重慶', '成都', '西安', '哈爾濱', '大連', '青島', '天津', '南京', '蘇州', '杭州', '廈門', '三亞', '廣州', '深圳', '澳門', '香港', '北京', '上海']},
    eu: {n: '歐洲', ic: '🇪🇺', st: 'eu', sea: '#4787b8', land: '#9dc487', P: ['華沙', '布達佩斯', '布拉格', '維也納', '杜布羅夫尼克', '雅典', '聖托里尼', '里斯本', '馬德里', '巴塞隆納', '都柏林', '愛丁堡', '赫爾辛基', '奧斯陸', '斯德哥爾摩', '哥本哈根', '布魯塞爾', '阿姆斯特丹', '慕尼黑', '柏林', '日內瓦', '蘇黎世', '米蘭', '佛羅倫斯', '威尼斯', '羅馬', '倫敦', '巴黎']},
    us: {n: '美國', ic: '🇺🇸', st: 'us', sea: '#3f86bd', land: '#a7c47e', P: ['安克拉治', '底特律', '鹽湖城', '鳳凰城', '丹佛', '波特蘭', '納許維爾', '亞特蘭大', '紐奧良', '休士頓', '達拉斯', '大峽谷', '黃石公園', '優勝美地', '尼加拉瀑布', '聖地牙哥', '奧蘭多', '邁阿密', '費城', '西雅圖', '芝加哥', '檀香山', '波士頓', '華盛頓', '拉斯維加斯', '舊金山', '洛杉磯', '紐約']},
    sea: {n: '東南亞', ic: '🌴', st: 'sea', sea: '#3fa6b8', land: '#8fc77a', P: ['仰光', '汶萊', '琅勃拉邦', '金邊', '吳哥窟', '河內', '下龍灣', '會安', '峴港', '大叻', '胡志明市', '宿霧', '薄荷島', '長灘島', '馬尼拉', '雅加達', '民丹島', '沙巴', '蘭卡威', '檳城', '吉隆坡', '清邁', '芭達雅', '蘇美島', '普吉島', '峇里島', '曼谷', '新加坡']},
    world: {n: '世界', ic: '🌏', st: 'world', sea: '#3d84b8', land: '#9ac47f', P: ['開羅', '開普敦', '孟買', '馬丘比丘', '里約', '布宜諾斯艾利斯', '墨西哥城', '溫哥華', '奧克蘭', '雪梨', '峇里島', '曼谷', '新加坡', '香港', '上海', '首爾', '東京', '台北', '杜拜', '伊斯坦堡', '莫斯科', '冰島', '羅馬', '倫敦', '馬爾地夫', '舊金山', '巴黎', '紐約']}
  },
  /* 地圖大小：格數、地產數、各種特殊格的數量、起始資金、建議圈數 */
  SIZE: {s: {n: '小', N: 28, ch: 2, fa: 2, sh: 1, tax: 1, pol: 0, lot: 0, cash: 15000, lap: 15, t: '約 25 分鐘'}, m: {n: '中', N: 36, ch: 3, fa: 2, sh: 2, tax: 1, pol: 1, lot: 1, cash: 20000, lap: 20, t: '約 45 分鐘'}, l: {n: '大', N: 44, ch: 3, fa: 3, sh: 3, tax: 1, pol: 1, lot: 1, cash: 25000, lap: 25, t: '約 70 分鐘'}},
  /* 地產顏色（一組一個顏色，整組都是你的過路費更高） */ GC: ['#8a5a3c', '#62b4e8', '#d9529b', '#f08a24', '#e23b3b', '#f2c623', '#2f9e5a', '#2a5bc4'],
  RENT: [.12, .4, .9, 1.6, 2.4, 3.6], LVN: ['空地', '一棟', '兩棟', '三棟', '大樓', '地標'],
  /* 角色技能：每位角色一個，電腦也照用 */
  SK: {man: ['元氣滿滿', '擲出兩顆一樣的點數就多拿錢（$500 起，圈數越多越多）'], jun: ['偷偷練習', '控制骰子的成功率 +12%'], gin: ['老牌主持', '經過起點多領 15%'], jiao: ['蛤？不給！', '付過路費時 20% 機率只付一半'], yo: ['睡出好運', '機會、命運抽到好事的機率 +15%'], yue: ['人家不是故意的', '被別人的道具攻擊時，25% 機率躲掉'], niu: ['力氣大', '蓋房子、升級便宜 20%'], mi: ['撒嬌殺價', '道具屋買東西打 75 折'], bao: ['抱一下就好', '進醫院、監獄時 50% 機率馬上被抱出來'], pri: ['公主不排隊', '買地打 9 折'], jie: ['輕聲一句', '別人停在她的地，過路費多 10%'], stu: ['認真班長', '道具成功率 +10%（最高 95%）'], dj: ['舞池旋風', '經過起點時 30% 機率，隨機一塊自己的地免費升一級'], cai: ['夜市叫賣', '收過路費多收 10%'], ma: ['阿嬤的私房錢', '可以貸款兩次（別人只能一次）'], wang: ['快嘴虧人', '抽到壞事時 30% 機率推給下一位'], lulu: ['全場站起來', '有人停在她的地標，其他人每人再付門票（$300 起）'], bo: ['慢慢存', '經過起點領 3% 利息（上限 $800 起，隨圈數提高）'], shi: ['搖尾巴撿到', '每回合 12% 機率撿到錢（$300～$1,000 起）'], gu: ['水晶球', '機會、命運先看兩張選一張，但 30% 機率看錯'], wu: ['七十二變', '停在別人的地時有機率不用付過路費'], ala: ['神燈三願', '經過起點時有機率實現願望']},
  /* 30 種道具：p 價錢、ok 成功率（越厲害越低，最低 60%、最高 95%，失敗退一半錢）、tg 對象 */
  IT: [
    {id: 'remote', n: '遙控骰子', i: '🎮', p: 1500, ok: .75, tg: 'num', d: '這次擲骰直接指定點數'},
    {id: 'dbl', n: '加倍骰', i: '✖️', p: 800, ok: .85, tg: 'self', d: '這次擲出的點數走兩倍'},
    {id: 'turtle', n: '烏龜卡', i: '🐢', p: 1000, ok: .8, tg: 'foe', d: '對手接下來兩回合每次只能走 1 格'},
    {id: 'portal', n: '傳送門', i: '🌀', p: 2500, ok: .65, tg: 'tile', d: '直接傳送到任何一格（不經過起點）'},
    {id: 'home', n: '回老家', i: '🏁', p: 1200, ok: .8, tg: 'self', d: '馬上回到起點，照樣領錢'},
    {id: 'shoe', n: '跳躍鞋', i: '👟', p: 600, ok: .9, tg: 'self', d: '這次擲骰多走 3 格'},
    {id: 'builder', n: '建築工', i: '👷', p: 1800, ok: .75, tg: 'own', d: '自己的一塊地免費升一級'},
    {id: 'wreck', n: '拆除卡', i: '🔨', p: 2000, ok: .7, tg: 'foeP', d: '拆掉對手一塊地的一級房子（地標不行）'},
    {id: 'monster', n: '怪獸卡', i: '🦖', p: 3500, ok: .62, tg: 'foeP', d: '把對手一塊地的房子全部踩平（地標不行）'},
    {id: 'quake', n: '地震', i: '🌋', p: 3000, ok: .65, tg: 'grp', d: '一整組顏色的房子各少一級（地標不受影響）'},
    {id: 'force', n: '強制收購', i: '📜', p: 4000, ok: .6, tg: 'foeP', d: '打六五折買下對手一塊地（地標不行）'},
    {id: 'swap', n: '換地卡', i: '🔄', p: 2800, ok: .65, tg: 'swap', d: '拿自己一塊地換對手一塊價錢差不多的地'},
    {id: 'angel', n: '天使卡', i: '😇', p: 1200, ok: .9, tg: 'own', d: '保護自己一塊地五回合，道具動不了它'},
    {id: 'gold', n: '黃金地契', i: '📃', p: 2200, ok: .75, tg: 'own', d: '自己一塊地三回合內過路費兩倍'},
    {id: 'free', n: '免租卡', i: '🎫', p: 1500, ok: .95, tg: 'pas', d: '付過路費時自動用：免付，還能收購'},
    {id: 'half', n: '減租卡', i: '✂️', p: 700, ok: .95, tg: 'pas', d: '付過路費時自動用：付一半，還能收購'},
    {id: 'equal', n: '均富卡', i: '⚖️', p: 3000, ok: .6, tg: 'self', d: '所有人的現金平均分'},
    {id: 'robin', n: '羅賓漢', i: '🏹', p: 2000, ok: .7, tg: 'self', d: '從現金最多的人那裡拿走 10%'},
    {id: 'audit', n: '查稅卡', i: '🧾', p: 1500, ok: .75, tg: 'foe', d: '對手繳現金的 10% 給彩池'},
    {id: 'thief', n: '小偷卡', i: '🦝', p: 1000, ok: .7, tg: 'foe', d: '偷走對手一張道具'},
    {id: 'rob', n: '搶劫', i: '💰', p: 900, ok: .8, tg: 'foe', d: '直接拿走對手 $1,000（圈數越多拿越多）'},
    {id: 'pardon', n: '免罪卡', i: '🕊️', p: 800, ok: .9, tg: 'pas', d: '要進監獄或醫院時自動使用：不用停。超前太多被警察攔下來時不能用，會留著'},
    {id: 'bonus', n: '加薪卡', i: '💵', p: 1000, ok: .85, tg: 'self', d: '下次經過起點領兩倍'},
    {id: 'jail', n: '監獄卡', i: '🚓', p: 2500, ok: .65, tg: 'foe', d: '把對手送進監獄，停一回合'},
    {id: 'banana', n: '香蕉皮', i: '🍌', p: 1800, ok: .7, tg: 'foe', d: '對手滑倒進醫院，停一回合'},
    {id: 'freeze', n: '冷凍地產', i: '🧊', p: 1600, ok: .75, tg: 'foe', d: '對手所有的地兩回合收不到過路費'},
    {id: 'block', n: '路障', i: '🚧', p: 600, ok: .9, tg: 'tile', d: '在前面放路障，經過的人要停下來'},
    {id: 'mine', n: '地雷', i: '💣', p: 1200, ok: .75, tg: 'tile', d: '埋一格，下個踩到的對手進醫院'},
    {id: 'fortune', n: '財神卡', i: '🧧', p: 2000, ok: .75, tg: 'self', d: '三回合內自己的地過路費 +50%'},
    {id: 'poor', n: '窮神卡', i: '👻', p: 2000, ok: .7, tg: 'foe', d: '對手三回合內付錢 +30%、收錢 -50%'}],
  it: id => MOD.IT.find(x => x.id === id),
  /* 建造棋盤：四個角落（起點、監獄、機場、醫院），其他特殊格平均散開，剩下的是地產 */
  board(mk, sz) { const M = MOD.MAPS[mk], Z = MOD.SIZE[sz], N = Z.N, side = N / 4, T = Array(N).fill(null), sp = []; T[0] = {t: 'go'}; T[side] = {t: 'jail'}; T[side * 2] = {t: 'air'}; T[side * 3] = {t: 'hosp'};
    const add = (t, n) => { for (let i = 0; i < n; i++) sp.push(t); }; add('ch', Z.ch); add('fa', Z.fa); add('shop', Z.sh); add('tax', Z.tax); add('pol', Z.pol); add('lot', Z.lot);
    const free = []; for (let i = 1; i < N; i++) if (!T[i]) free.push(i); const step = free.length / sp.length; sp.forEach((t, j) => { let k = Math.min(free.length - 1, Math.round(j * step + step * .55)); while (T[free[k]]) k = (k + 1) % free.length; T[free[k]] = {t}; });
    const PI = []; for (let i = 0; i < N; i++) if (!T[i]) PI.push(i); const np = PI.length, ng = np >= 26 ? 8 : np >= 21 ? 7 : 6, names = M.P.slice(M.P.length - np), GS = Array.from({length: ng}, (_, j) => Math.floor(np / ng) + (j >= ng - np % ng ? 1 : 0)); let g = 0, c = 0;
    PI.forEach((i, k) => { const price = Math.round((900 + k / (np - 1) * 4600) * (sz === 'l' ? 1.15 : sz === 'm' ? 1.05 : 1) / 50) * 50; T[i] = {t: 'prop', n: names[k], g, price, own: -1, lv: 0}; if (++c >= GS[g]) { g++; c = 0; } });
    return T.map((x, i) => ({i, ...x})); },
  NAME: {go: '起點', jail: '監獄', air: '機場', hosp: '醫院', ch: '機會', fa: '命運', shop: '道具屋', tax: '稅務局', pol: '警察局', lot: '彩券行'},
  ICON: {go: '🏁', jail: '🚔', air: '✈️', hosp: '🏥', ch: '❓', fa: '🔮', shop: '🛍️', tax: '💸', pol: '👮', lot: '🎰'},
  tname: x => x.t === 'prop' ? x.n : MOD.NAME[x.t],
  /* 新遊戲 */ make(o, ids, R) { const Z = MOD.SIZE[o.sz], n = o.np || 4, T = MOD.board(o.map, o.sz), P = ids.slice(0, n).map((id, i) => ({i, id, cash: Z.cash, pos: 0, laps: 0, pass: 0, skip: 0, out: false, items: [], loan: 0, loans: 0, fx: {}, combo: 0}));
    return {o: {...o, lap: o.lap || Z.lap, cash: Z.cash, np: n}, T, P, turn: R() * n | 0, round: 1, pot: 0, log: [], over: null, marks: {}, t0: Date.now()}; },
  sizeOf: g => g.T.length,
  /* 錢的計算 ---------------------------------------------------------------- */
  /* v3.2：圈數少的局蓋得比較快就能看到地標（15 圈以內 3 次、16～20 圈 4 次、更多圈 5 次） */ lvs: g => { const L = (g && g.o && g.o.lap) || 25; return L <= 15 ? [0, 1, 3, 5] : L <= 20 ? [0, 1, 2, 4, 5] : [0, 1, 2, 3, 4, 5]; }, nx: (g, lv) => MOD.lvs(g).find(v => v > lv) ?? Math.min(5, lv + 1), ups: g => MOD.lvs(g).length - 1,
  bcost(g, x, p) { const n = MOD.nx(g, x.lv); let c0 = 0; for (let l = x.lv; l < n; l++) c0 += x.price * (l >= 4 ? 1 : .5); if (n - x.lv > 1) c0 *= .75; const c = Math.round(c0 / 50) * 50; return p && g.P[p.i] && g.P[p.i].id === 'niu' ? Math.round(c * MOD.skP.niu / 50) * 50 : c; },
  buyPrice(g, x, p) { return p && p.id === 'pri' ? Math.round(x.price * MOD.skP.pri / 50) * 50 : x.price; },
  value: x => { let v = x.price; for (let l = 0; l < x.lv; l++) v += Math.round(x.price * (l >= 4 ? 1 : .5) / 50) * 50; return v; },
  group: (g, k) => g.T.filter(x => x.t === 'prop' && x.g === k),
  full(g, x) { return x.own >= 0 && MOD.group(g, x.g).every(y => y.own === x.own); },
  worth(g, p) { return p.cash + g.T.filter(x => x.t === 'prop' && x.own === p.i).reduce((a, x) => a + MOD.value(x), 0) - p.loan; },
  rich: g => g.P.filter(p => !p.out).sort((a, b) => MOD.worth(g, b) - MOD.worth(g, a)),
  /* 窮的人（翻身規則）：資產最少、而且不到最多的人的 60% */ poor(g, p) { if (!g.o.catch) return false; const L = MOD.rich(g); if (L.length < 2) return false; return L[L.length - 1] === p && MOD.worth(g, p) < MOD.worth(g, L[0]) * .6; },
  rent(g, x, payer) { if (x.own < 0) return 0; const O = g.P[x.own]; if (O.out || (O.fx.freeze || 0) > 0) return 0; let r = x.price * MOD.RENT[x.lv]; if (MOD.full(g, x)) r *= x.lv ? 1.25 : 2; if ((x.gold || 0) > 0) r *= 2; if ((x.fest || 0) > 0) r *= 2; if ((O.fx.fortune || 0) > 0) r *= 1.5; if ((O.fx.poor || 0) > 0) r *= .5; if (O.id === 'cai') r *= MOD.skP.cai; if (O.id === 'jie' && x.lv >= 1) r *= MOD.skP.jie;
    if (payer) { if ((payer.fx.poor || 0) > 0) r *= 1.3; if (g.o.catch && MOD.worth(g, payer) < MOD.worth(g, O) * .4) r *= .7; } return Math.round(r / 10) * 10; },
  salary(g, p, exact) { let s = 1500 + 150 * p.pass; if (exact) s *= 2; if (p.id === 'gin') s *= MOD.skP.gin; if (p.fx.bonus) s *= 2; if (MOD.poor(g, p)) s *= 1.5; return Math.round(s / 10) * 10; },
  /* 擲骰：骰子數 1 或 2；aim 想要的點數、acc 儀表板準度 0～1。準度越高越容易擲出想要的點數 */ ctl(g, p, acc) { let c = .12 + .6 * acc * acc + (p.combo || 0) * .05; if (p.id === 'jun') c += MOD.skP.jun; if (MOD.poor(g, p)) c += .1; return Math.min(.9, c); },
  roll(g, p, aim, acc, R) { const n = g.o.dice, d = () => 1 + (R() * 6 | 0); let D = Array.from({length: n}, d); if (aim && R() < MOD.ctl(g, p, acc)) { if (n === 1) D = [aim]; else { const L = []; for (let a = 1; a <= 6; a++) { const b = aim - a; if (b >= 1 && b <= 6) L.push([a, b]); } if (L.length) D = L[R() * L.length | 0]; } } return D; },
  /* 機會、命運：好事壞事都有，窮的人抽到好事的機率比較高 */
  CARDS: {ch: [
      {n: '中了統一發票二獎', g: 1, f: (g, p) => ({cash: 2000})}, {n: '股票小賺一筆', g: 1, f: (g, p) => ({cash: Math.max(800, Math.round(p.cash * .08 / 10) * 10)})}, {n: '前進到起點', g: 1, f: () => ({to: 0})}, {n: '撿到一張道具', g: 1, f: () => ({item: 1})}, {n: '朋友還錢', g: 1, f: () => ({cash: 1200})}, {n: '大家請你喝飲料，每人給你 $200', g: 1, f: () => ({each: 200})}, {n: '前進 3 格', g: 1, f: () => ({step: 3})},
      {n: '超速罰款', g: 0, f: () => ({cash: -800, pot: 1})}, {n: '手機摔壞了', g: 0, f: () => ({cash: -1000})}, {n: '後退 3 格', g: 0, f: () => ({step: -3})}, {n: '請大家喝飲料，每人 $200', g: 0, f: () => ({each: -200})}, {n: '闖紅燈，進監獄', g: 0, f: () => ({jail: 1})}, {n: '錢包掉了', g: 0, f: (g, p) => ({cash: -Math.min(1500, Math.round(p.cash * .1 / 10) * 10)})}],
    fa: [
      {n: '中了樂透頭彩', g: 1, f: () => ({cash: 5000})}, {n: '政府發紓困金', g: 1, f: (g, p) => ({cash: MOD.poor(g, p) ? 6000 : 1500})}, {n: '你的城市舉辦慶典，自選一塊地過路費兩倍三回合', g: 1, f: () => ({fest: 1})}, {n: '免費升級一塊地', g: 1, f: () => ({up: 1})}, {n: '飛到機場', g: 1, f: (g) => ({to: g.T.length / 2})}, {n: '收到遺產', g: 1, f: () => ({cash: 3000})},
      {n: '房屋稅：每一級房子 $250', g: 0, f: (g, p) => ({cash: -250 * g.T.filter(x => x.own === p.i).reduce((a, x) => a + x.lv, 0), pot: 1})}, {n: '食物中毒，送醫院', g: 0, f: () => ({hosp: 1})}, {n: '颱風，你的一塊地少一級', g: 0, f: () => ({down: 1})}, {n: '投資失利', g: 0, f: (g, p) => ({cash: -Math.min(4000, Math.round(p.cash * .15 / 10) * 10)})}, {n: '被詐騙集團騙了', g: 0, f: () => ({cash: -2000})}, {n: '捐款做公益，給最窮的人 $1,500', g: 0, f: () => ({give: 1500})}]},
  draw(g, p, k, R) { let pg = .5; if (p.id === 'yo') pg += MOD.skP.yo; if (g.o.catch) { const L = MOD.rich(g); if (MOD.poor(g, p)) pg += .2; else if (L[0] === p && L.length > 1) pg -= .15; } const one = () => { const good = R() < pg, L = MOD.CARDS[k].filter(c => !!c.g === good); return L[R() * L.length | 0]; }; if (p.id === 'gu') { const a = one(), b = one(), best = a.g >= b.g ? a : b; return R() < MOD.skP.gu ? (best === a ? b : a) : best; } return one(); },
  /* 電腦：保留多少現金才安心 */ keep: (g, p, lv) => Math.round(g.o.cash * (lv > 2 ? .12 : lv > 1 ? .16 : .1)) + 400,
  aiBuy(g, p, x, lv, R) { const c = MOD.buyPrice(g, x, p), k = MOD.keep(g, p, lv); if (p.cash - c < k * (lv < 2 ? .5 : 1)) return false; if (lv < 2) return R() < .75; const grp = MOD.group(g, x.g), mine = grp.filter(y => y.own === p.i).length, foe = grp.some(y => y.own >= 0 && y.own !== p.i); return mine > 0 || !foe || p.cash - c > k * 2 || R() < .6; },
  aiUp(g, p, x, lv, R) { const c = MOD.bcost(g, x, p); return p.cash - c > MOD.keep(g, p, lv) * (x.lv >= 4 ? 1.6 : 1.1) && (lv > 1 || R() < .7); },
  aiTake(g, p, x, lv, R) { if (lv < 2 || x.lv >= 5) return false; const c = Math.round(MOD.value(x) * 1.5 / 50) * 50, grp = MOD.group(g, x.g), mine = grp.filter(y => y.own === p.i).length; return p.cash - c > MOD.keep(g, p, lv) * 2.2 && (mine >= grp.length - 1 || x.lv >= 3) && R() < (lv > 2 ? .8 : .4); },
  /* 電腦選想要的點數：停在好地方（自己的地可升級、能買的空地、道具屋），避開別人貴的地 */ aiAim(g, p, lv, R) { if (lv < 2 && R() < .5) return 0; const n = g.o.dice, N = g.T.length, lo = n, hi = n * 6; let best = 0, bv = -1e9; for (let s = lo; s <= hi; s++) { const x = g.T[(p.pos + s) % N]; let v = 0; if (x.t === 'prop') { if (x.own < 0) v = p.cash > MOD.buyPrice(g, x, p) + MOD.keep(g, p, lv) ? 40 + x.price / 200 : 5; else if (x.own === p.i) v = x.lv < 5 && p.cash > MOD.bcost(g, x, p) + MOD.keep(g, p, lv) ? 35 : 3; else v = -MOD.rent(g, x, p) / 60; } else if (x.t === 'shop') v = p.items.length < 3 && p.cash > 3000 ? 28 : 2; else if (x.t === 'go') v = 30; else if (x.t === 'ch' || x.t === 'fa') v = 12; else if (x.t === 'jail' || x.t === 'hosp' || x.t === 'pol') v = -25; else if (x.t === 'tax') v = -15; if (n === 2) v += (s === 7 ? 2 : 0); if (v > bv) { bv = v; best = s; } } return bv > 8 ? best : 0; },
  aiAcc: (lv, R) => Math.max(0, Math.min(1, (lv > 2 ? .72 : lv > 1 ? .5 : .25) + (R() - .5) * .5))
};
