/* ============================================================
   大富翁 v3.7 規則：地圖縮小、電腦會收購、閒錢稅、角色技能重新平衡、道具成功率重評
   ============================================================ */
/* ---------- 地圖：每張只留最有代表性的城市，格數 24～32；特殊格固定位置，機會命運和道具屋互相隔開 ---------- */
/* P 地產、c 機會、f 命運、s 道具屋、t 稅務局、l 彩券、i 保險、j 監獄門口、h 醫院門口、a 機場、b 高鐵、r 火車、o 警察局 */
MOD.PAT = {24: 'GPPcaPPPstPPfijPPcbhPPPr', 28: 'GPPcaPPPstPPfijPPPcbPPhPPflr', 30: 'GPPcaPPPstPPfijPPPcbPPshPPflrP', 32: 'GPPcaPPPstPPfijPPPcbPPPshPPflPor'};
MOD.PKEY = {G: 'go', P: 'prop', c: 'ch', f: 'fa', s: 'shop', t: 'tax', l: 'lot', i: 'ins', j: 'jx', h: 'hx', a: 'air', b: 'hsr', r: 'rail', o: 'pol'};
MOD.KEEP = {
  tw: [30, '台北 101,淡水,新竹,台中,彰化,日月潭,嘉義,阿里山,台南,高雄,墾丁,台東,花蓮,九份,野柳'],
  tpe: [24, '西門町,龍山寺,大安,貓空,台北 101,東區,饒河夜市,士林夜市,陽明山,北投溫泉,淡水,大稻埕'],
  jp: [30, '橫濱,鎌倉,箱根,富士山,名古屋,京都,奈良,大阪,廣島,福岡,沖繩,白川鄉,仙台,小樽,札幌'],
  kr: [28, '明洞,江南,弘大,全州,麗水,濟州,釜山,海雲台,慶州,大邱,束草,雪嶽山,南怡島,景福宮'],
  cn: [32, '天津,青島,南京,上海,杭州,黃山,香港,廣州,桂林,張家界,重慶,成都,拉薩,西安,哈爾濱,長城'],
  eu: [32, '阿姆斯特丹,柏林,斯德哥爾摩,布拉格,維也納,杜布羅夫尼克,雅典,聖托里尼,羅馬,佛羅倫斯,威尼斯,慕尼黑,巴塞隆納,里斯本,愛丁堡,倫敦'],
  us: [32, '華盛頓,波士頓,尼加拉瀑布,芝加哥,奧蘭多,邁阿密,紐奧良,休士頓,黃石公園,大峽谷,洛杉磯,優勝美地,舊金山,檀香山,安克拉治,西雅圖'],
  sea: [32, '吉隆坡,檳城,普吉島,曼谷,清邁,琅勃拉邦,仰光,河內,下龍灣,會安,峴港,胡志明市,吳哥窟,長灘島,雅加達,峇里島'],
  af: [32, '好望角,克魯格公園,維多利亞瀑布,馬達加斯加,尚吉巴,吉力馬札羅,塞倫蓋蒂,奈洛比,路克索,開羅,馬拉喀什,卡薩布蘭加,撒哈拉沙漠,廷巴克圖,剛果雨林,納米比沙漠'],
  au: [30, '藍山,黃金海岸,布里斯本,聖靈群島,大堡礁,凱恩斯,達爾文,烏魯魯,尖峰石陣,伯斯,阿得雷德,大洋路,墨爾本,塔斯馬尼亞,雪梨'],
  vc: [30, '霓虹大道,全息廣場,量子塔,磁浮環線,機器人工廠,浮空島,能源核心,電競巨蛋,太空電梯,生化溫室,水晶塔,極光穹頂,數據森林,霓光市集,未來美術館']};
{ const old = MOD.board; MOD.board = mk => { const K = MOD.KEEP[mk]; if (!K) return old(mk); const M = MMAP[mk], pat = MOD.PAT[K[0]], nm = K[1].split(','), go = M.S.find(s => s[4] === 'go') || M.S[0], np = nm.length, sz = K[0] >= 32 ? 1.1 : K[0] >= 28 ? 1.05 : 1; let q = 0;
    const T = [...pat].map((c, i) => { const t = MOD.PKEY[c]; if (t === 'go') return {i, t, n: go[2], e: go[3] || '', m: 'walk'}; if (t !== 'prop') return {i, t, n: MOD.NAME[t], e: MOD.ICON[t], m: 'walk'}; const n = nm[q], s = M.S.find(x => x[2] === n), price = Math.round((900 + q / (np - 1) * 4600) * sz / 50) * 50; q++; return {i, t, n, e: s ? s[3] || '' : '', m: 'walk', price, g: 0, own: -1, lv: 0}; });
    const Q = T.filter(x => x.t === 'prop'), ng = Math.min(6, Math.max(4, Math.round(np / 3))), GS = Array.from({length: ng}, (_, j) => Math.floor(np / ng) + (j >= ng - np % ng ? 1 : 0)); let g = 0, c = 0; Q.forEach(x => { x.g = g; if (++c >= GS[g]) { g++; c = 0; } }); return T; }; MOD.bl0 = null; }

/* ---------- 角色技能：數字集中在這裡，說明文字也從這裡產生 ---------- */
/* v3.13：全部升級。拿錢的技能都用同一個「獎金」：第一圈 $4,000，每多跑一圈多 $4,000，最多 12 倍；機率用幾千局模擬調到每個人差不多強 */
MOD.SKCAP = 48000; MOD.skA = [4000, 4000];
MOD.skP = {jun: .18, jun2: .3, gin: 2, jiao: .62, yo: .45, yo2: .8, yue: .75, niu: .5, niu2: .45, mi: .4, bao: .9, pri: .57, pri2: .75, jie: 1.32, stu: .2, stu2: .6, dj: .85, cai: 1.23, ma: .4, wang: .85, bo: .32, shi: .36, gu: .05, gu2: .6, wu: .33, ala: .8, ala2: 8, lulu: .65};
/* 經過起點時，另外有多少機率拿到獎金 */ MOD.skB = {gin: .55, yue: .6, mi: .8, bao: .9, stu: .5, ma: .8, pri: .45, cai: .3, dj: .3, wu: .3, man: .3};
MOD.skAmt = p => Math.min(MOD.SKCAP, MOD.skA[0] + MOD.skA[1] * (p.laps || 0));
MO.skPay = async (p, why) => { MO.skFx(p); await MO.earn(p, MOD.skAmt(p), why); };
MOD.skWhy = {gin: '主持得好，收到大紅包', yue: '有人送禮物', mi: '撒嬌討到零用錢', bao: '討到奶粉錢', stu: '領到獎學金', ma: '翻出私房錢', pri: '收到皇室津貼', cai: '收攤數鈔票', dj: '舞池打賞', wu: '花果山送來蟠桃', man: '元氣加倍'};
{ const P = MOD.skP, B = MOD.skB, pc = v => Math.round(v * 100) + '%', zh = v => Math.round(v * 100) / 10 + ' 折', M = `（$${n$(MOD.skA[0])} 起，每圈多 $${n$(MOD.skA[1])}，最多 $${n$(MOD.SKCAP)}）`, go = k => `經過起點 ${pc(B[k])} 機率拿獎金${M}`;
  MOD.SK = {man: ['元氣滿滿', `擲出兩顆一樣的點數就拿獎金${M}，只用一顆骰子時擲出 6 也算；經過起點 ${pc(B.man)} 機率再拿一份`], jun: ['偷偷練習', `控制骰子的成功率 +${pc(P.jun)}，擲中想要的點數時 ${pc(P.jun2)} 機率拿獎金${M}`], gin: ['老牌主持', `經過起點的薪水${P.gin === 2 ? '加倍' : '多領 ' + pc(P.gin - 1)}，還有 ${pc(B.gin)} 機率拿獎金${M}`], jiao: ['蛤？不給！', `付過路費時 ${pc(P.jiao)} 機率只付一半`], yo: ['睡出好運', `機會、命運抽到好事的機率 +${pc(P.yo)}，抽到好事時 ${pc(P.yo2)} 機率再拿獎金${M}`], yue: ['人家不是故意的', `被別人的道具攻擊時 ${pc(P.yue)} 機率躲掉；${go('yue')}`], niu: ['力氣大', `蓋房子、升級打 ${zh(P.niu)}，還有 ${pc(P.niu2)} 機率多蓋一級`], mi: ['撒嬌殺價', `道具屋買東西打 ${zh(P.mi)}；${go('mi')}`], bao: ['抱一下就好', `要進醫院、監獄時 ${pc(P.bao)} 機率馬上被抱出來（超前太多被攔下來時改成少關一回合）；${go('bao')}`], pri: ['公主不排隊', `買地打 ${zh(P.pri)}，收購別人的地再打 ${zh(P.pri2)}；${go('pri')}`], jie: ['輕聲一句', `別人停在她有房子的地，過路費多 ${pc(P.jie - 1)}`], stu: ['認真班長', `道具成功率 +${pc(P.stu)}，失敗也全額退錢；經過起點 ${pc(P.stu2)} 機率得到道具，${pc(B.stu)} 機率拿獎金${M}`], dj: ['舞池旋風', `經過起點時 ${pc(P.dj)} 機率，隨機一塊自己的地免費升一級，還有 ${pc(B.dj)} 機率拿獎金${M}`], cai: ['夜市叫賣', `所有過路費多收 ${pc(P.cai - 1)}；${go('cai')}`], ma: ['阿嬤的私房錢', `可以貸款兩次，只要還 ${pc(P.ma)}；${go('ma')}`], wang: ['快嘴虧人', `抽到壞事時 ${pc(P.wang)} 機率推給下一位，推掉就拿獎金${M}`], lulu: ['全場站起來', `有人停在她有房子的地，${pc(P.lulu)} 機率開演唱會，大家合買門票${M}`], bo: ['慢慢存', `經過起點領現金 ${pc(P.bo)} 的利息（上限 $${n$(MOD.skA[0])}，每圈多 $${n$(MOD.skA[1])}，最多 $${n$(MOD.SKCAP)}），閒錢稅的安全額度多五成`], shi: ['搖尾巴撿到', `每回合 ${pc(P.shi)} 機率撿到獎金${M}，每圈最多一次`], gu: ['水晶球', `機會、命運先看兩張選比較好的那張，只有 ${pc(P.gu)} 機率看錯；抽完 ${pc(P.gu2)} 機率拿獎金${M}`], wu: ['七十二變', `停在別人的地時，${pc(P.wu)} 機率變成地主的樣子，過路費全免；${go('wu')}`], ala: ['神燈三願', `經過起點時 ${pc(P.ala)} 機率實現願望：一張道具、免費升一級，或獎金${M}，一局最多 ${P.ala2} 次`]}; }
/* 經過起點的獎金 */
{ const ps = MO.pass; MO.pass = async (p, exact) => { await ps(p, exact); const b = MOD.skB[p.id]; if (b && !p.out && MO.g && !MO.g.over && MO.rnd() < b) await MO.skPay(p, MOD.skWhy[p.id]); }; }
/* 悠悠抽到好事、仙姑抽完卡的獎金 */
{ const cd = MO.card; MO.card = async (p, k) => { let gd = null; const sh = MO.show; MO.show = function (a, c) { gd = c && c.g; return sh.apply(this, arguments); }; try { await cd(p, k); } finally { MO.show = sh; } if (p.out || !MO.g || MO.g.over) return; if (p.id === 'yo' && gd && MO.rnd() < MOD.skP.yo2) await MO.skPay(p, '睡醒發現好運'); if (p.id === 'gu' && MO.rnd() < MOD.skP.gu2) await MO.skPay(p, '收到算命錢'); }; }
{ const td = MOD.tkD; MOD.tkD = (g, p) => { const d = td(g, p); return p.id === 'pri' ? Math.round(d * MOD.skP.pri2 * 100) / 100 : d; }; }
/* 技能發動：角色頭上跳出技能名稱，玩家卡片也亮一下 */
MO.skFx = p => { const e = MO.el; if (!e || !p) return; const c = $(`[data-pc="${p.i}"]`, e); if (c) { c.classList.remove('sk'); void c.offsetWidth; c.classList.add('sk'); setTimeout(() => c.classList.remove('sk'), 1500); } MO.float(p.i, `✨${MOD.SK[p.id][0]}`, 'sk'); };

/* ---------- 道具成功率：最低 75%。威力越大越低，自己用的和被動的幾乎都會成功 ---------- */
MOD.OK = {force: .75, equal: .75, monster: .75, mega: .75, calam: .75, portal: .78, swap: .78, quake: .78, jail: .78, missile: .8, banana: .8, wreck: .82, poor: .82, robin: .82, thief: .85, gold: .85, builder: .85, freeze: .85, audit: .85, mine: .85, fortune: .85, turtle: .88, rob: .88, remote: .9, home: .9, bonus: .92, dbl: .94, shoe: .95, block: .95, angel: .95, pardon: .95, free: .95, half: .97, charm: 1};
MOD.IT.concat(MOD.IT2).forEach(I => { if (MOD.OK[I.id]) I.ok = MOD.OK[I.id]; });

/* 收購價：地價加房子的 1.4 倍（地價本身已經每圈上漲） */
MOD.tkM = g => 1.4;
MOD.tkC = (g, p, x) => Math.round(MOD.value(x) * MOD.tkM(g) * (MOD.rvOn(p) ? .7 : 1) * MOD.tkD(g, p) / 50) * 50;
/* ---------- 電腦：三種強度都會收購 ---------- */
/* 前面 12 步內別人最貴的過路費：留一點錢才不會一踩就破產 */
MOD.risk = (g, p) => { const N = g.T.length; let m = 0; for (let v = 2; v <= 12; v++) { const x = g.T[(p.pos + v) % N]; if (x.t === 'prop' && x.own >= 0 && x.own !== p.i) m = Math.max(m, MOD.rent(g, x, p) * (v >= 5 && v <= 9 ? 1 : .7)); } return m; };
MOD.aiTake = (g, p, x, lv, R, c) => { if (x.lv >= 5) return false; const left = p.cash - c, need = lv < 2 ? MOD.keep(g, p, lv) : Math.max(MOD.keep(g, p, lv), MOD.risk(g, p) * (lv > 2 ? .6 : .4)); if (left < need) return false;
  const T = g.T, N = T.length, mine = i => { const y = T[(i + N) % N]; return y.t === 'prop' && y.own === p.i; }, grp = MOD.group(g, x.g), own = grp.filter(y => y.own === p.i).length, adj = (mine(x.i - 1) ? 1 : 0) + (mine(x.i + 1) ? 1 : 0);
  let s = .1 + adj * .2 + (own ? .12 : 0) + (own >= grp.length - 1 ? .18 : 0) + (x.lv >= 2 ? .12 : 0) + (p.cash > c * 3 ? .14 : 0) + (p.cash > c * 6 ? .14 : 0) + (p.cash > MOD.safe(g, p) ? .15 : 0) + (p.hd ? .3 : 0); if (g.o.lap - MOD.top(g) <= 1) s -= .5; /* 快結算了，收購來不及回本 */
  return R() < Math.min(.95, s * (lv > 2 ? .85 : lv > 1 ? .62 : .38)); };

/* ---------- 閒錢稅：錢多又整圈都不投資，才會被罰 ---------- */
MO.invest = (p, v) => { if (v > 0) p.inv = (p.inv || 0) + v; };
/* 安全額度：起始資金，或「別人地上最貴過路費的一半」，看哪個高。留這麼多現金都不算囤錢 */
MOD.safe = (g, p) => { let m = 0; for (const x of g.T) if (x.t === 'prop' && x.own >= 0 && x.own !== p.i) m = Math.max(m, MOD.rent(g, x)); const v = Math.max(g.o.cash, m / 2) * (p.id === 'bo' ? 1.5 : 1) + MOD.skAmt(p); /* 技能獎金變多了，安全額度也跟著加一份，才不會剛拿到就被課稅 */ return Math.ceil(v / 1000) * 1000; };
MOD.HD = {min: .1, r: [0, .1, .2, .3]};
MOD.hdTax = (g, p, k) => Math.round(Math.max(0, p.cash - MOD.safe(g, p)) * MOD.HD.r[Math.min(3, k)] / 10) * 10;
MO.hoard = async p => { const g = MO.g, inv = p.inv || 0, safe = MOD.safe(g, p); p.inv = 0; if (p.out || p.laps >= g.o.lap) return; if (p.cash <= safe || inv >= p.cash * MOD.HD.min) { p.hd = 0; return; }
  p.hd = (p.hd || 0) + 1; const nm = esc(MO.cn(p.i));
  if (p.hd === 1) { MO.banner(`💤 ${nm}錢多卻沒投資！下一圈再不花就要繳閒錢稅`, 2200); MO.log(p.i, `💤 ${MO.cn(p.i)}現金超過 $${n$(safe)} 又沒投資，警告一次`); MO.draw(); return MO.w(700); }
  const v = MOD.hdTax(g, p, p.hd - 1); if (v <= 0) return; const rate = Math.round(MOD.HD.r[Math.min(3, p.hd - 1)] * 100);
  /* 稅金可以先拿去升級自己的地（照原價），用不完的才繳 */ let due = v; for (let k = 0; k < 4 && due > 0; k++) { const L = g.T.filter(x => x.t === 'prop' && x.own === p.i && x.lv < 5 && MOD.bcost(g, x, p) <= p.cash), gain = x => MOD.rent(g, {...x, lv: MOD.nx(g, x.lv)}) - MOD.rent(g, x); if (!L.length) break; L.sort((a, b) => gain(b) - gain(a)); let i = null;
    if (MO.hum(p)) { MO.who = p; if (!k) { const a = await MO.choose('💤 閒錢稅', `你的現金 <b>$${n$(p.cash)}</b>，超過安全額度 $${n$(safe)}，而且這一圈投資不到一成。<br>超過的部分課 ${rate}%：<b>$${n$(v)}</b>。<br><small>可以先拿這筆錢升級自己的地，用不完的才繳稅。</small>`, [['up', '🏗️ 拿去升級我的地', 'pri'], ['tax', `直接繳 $${n$(v)}`]]); if (a !== 'up') break; MO.who = p; } i = await MO.pickTile(`🏗️ 升級抵稅：還有 $${n$(due)}`, L.map(x => x.i), '夠了，剩下的繳稅'); } else i = L[0].i;
    if (i == null) break; due -= MOD.bcost(g, g.T[i], p); await MO.up(p, g.T[i]); p.inv = 0; if (p.out) return; }
  if (due <= 0) { p.hd = 0; MO.banner(`🏗️ ${nm}把閒錢拿去蓋房子，不用繳稅`, 1600); return; } due = Math.round(Math.min(due, p.cash) / 10) * 10; if (due <= 0) return;
  const q = MOD.rich(g).filter(z => z !== p).pop(), half = q ? Math.round(due / 2 / 10) * 10 : 0; MO.banner(`💤 ${nm}繳閒錢稅 $${n$(due)}<br><small>${q ? `一半給${esc(MO.cn(q.i))}，一半進彩池` : '全部進彩池'}</small>`, 2600); if (half) await MO.pay(p, half, q, '繳閒錢稅'); await MO.pay(p, due - half, 'pot', '繳閒錢稅'); };
{ const ps = MO.pass; MO.pass = async (p, exact) => { await ps(p, exact); if (MO.g && !MO.g.over) await MO.hoard(p); }; }
/* 鐵牛：付錢升級時有機會多蓋一級；認真班長：經過起點有機會多拿一張道具 */
{ const up0 = MO.up; MO.up = async (p, x, free) => { await up0(p, x, free); if (!free && p.id === 'niu' && !p.out && x.own === p.i && x.lv < 5 && MO.rnd() < MOD.skP.niu2) { MO.skFx(p); MO.banner(`💪 ${esc(MO.cn(p.i))}力氣大，${esc(x.n)}多蓋一級！`, 1600); await up0(p, x, true); } }; }
{ const ps = MO.pass; MO.pass = async (p, exact) => { await ps(p, exact); if (p.id === 'stu' && !p.out && p.items.length < 3 && MO.rnd() < MOD.skP.stu2) { const I = MOD.IT[MO.rnd() * MOD.IT.length | 0]; p.items.push(I.id); MO.skFx(p); MO.banner(`📚 ${esc(MO.cn(p.i))}準備充分，拿到「${I.i} ${I.n}」`, 1600); MO.log(p.i, `${MO.cn(p.i)}準備充分，拿到道具${I.n}`); MO.draw(); await MO.w(600); } }; }
