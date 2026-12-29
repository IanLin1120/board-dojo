/* ============================================================
   環遊地王 v3.36：聲音、震動和畫面同一刻
   以前走一格是「起跳時響、落地時震」，差了一整格。現在都在落地那一刻：
   聲音從手機送出來要一點時間（接藍牙耳機更久），所以提早送出；震動幾乎馬上就有，落地那一格才送
   ============================================================ */
MO.hopK = .7;   /* 走一格的時間（跟 v3.35 比） */
/* 「快」和代打時也不要快到看不清楚：一格至少 0.13 秒 */ MO.hopMs = ms => MO.sp() < .1 ? ms : Math.max(ms, 130 / MO.sp());
/* 聲音要多久才會真的響（毫秒） */ MO.lat = () => { const C = AC.ctx; return C ? Math.min(250, Math.max(C.outputLatency || 0, C.baseLatency || 0, .008) * 1000) : 20; };
/* E：[{k 動畫走到哪裡（0～1）, v 震多少, s(幾秒後響)}]；傳回的函式每一格呼叫一次 */
MO.beats = (E, ms) => { const d = ms * MO.sp(), L = MO.lat(); return MO.sp() < .1 ? () => {} : k => { /* 一格畫面多久：幀率低時多抓一點，差距都在半格以內 */ const f = MO.fs * 33; for (const e of E) { const r = (e.k - k) * d; if (!e.a && r <= L + Math.max(17, f)) { e.a = 1; e.s(Math.max(0, r - L) / 1000); } if (!e.b && r <= Math.max(9, f / 2)) { e.b = 1; thud(e.v); } } }; };
/* 沒辦法提早知道的（剛丟出去、手上搖）：震動等聲音一起 */ MO.beatNow = (v, k) => { if (MO.sp() < .1) return; Sfx.play(k); setTimeout(() => thud(v), Math.min(60, MO.lat())); };
/* 走得比較快，鏡頭也跟得比較緊，人不會跑到畫面邊邊 */ { const cr = MO.camR; MO.camR = now => { const r = cr(now); return MO.wk && r === 3 ? 3 / MO.hopK : r; }; }
