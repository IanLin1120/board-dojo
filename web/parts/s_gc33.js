/* ============================================================
   大富翁 v3.33：玩久了也一樣順
   特效、救護車、拆掉的房子、小遊戲和天災的街景，用完只是從場景拿掉，顯示卡裡的模型、貼圖、著色程式都還留著，
   一局下來越積越多，手機就越跑越慢、越來越燙。這裡放一個清潔工：
   所有上傳到顯示卡的東西都登記起來，棋盤上每隔幾秒看一次，超過 20 秒沒有出現在任何畫過的場景裡就釋放。
   釋放很安全：之後真的又要用，會自動重新上傳
   ============================================================ */
MO.swp = {R: new Map(), S: new Map(), Q: null, at: 0, n: 0, keep: 20000};
{ const G = MO.swp; /* 上傳到顯示卡時，three 會幫那個東西掛上「釋放」的監聽，在那裡登記 */ let P = THREE.BufferGeometry.prototype; while (P && !Object.prototype.hasOwnProperty.call(P, 'addEventListener')) P = Object.getPrototypeOf(P);
  if (P) { const ad = P.addEventListener; P.addEventListener = function (t, f) { if (t === 'dispose' && MO.Z && !this.isRenderTarget && !this.isWebGLRenderTarget && !this.isRenderTargetTexture && typeof this.dispose === 'function' && !G.R.has(this)) { if (G.Q) G.Q.push(this); else G.R.set(this, performance.now()); } return ad.call(this, t, f); }; }
  /* 畫的當下才上傳的東西先排隊，畫完對照場景：場景裡找得到的才登記。找不到的是 three 自己內部用的（天空背景的底板、影子的材質），不能動 */
  const all = s => { const A = new Set(), ad = m => { A.add(m); for (const k in m) { const v = m[k]; if (v && v.isTexture) A.add(v); } if (m.uniforms) for (const k in m.uniforms) { const v = m.uniforms[k] && m.uniforms[k].value; if (v && v.isTexture) A.add(v); } }; for (const v of [s.background, s.environment]) if (v && v.isTexture) A.add(v); s.traverse(o => { A.add(o); if (o.geometry) A.add(o.geometry); for (const k of ['material', 'customDepthMaterial', 'customDistanceMaterial']) { const m = o[k]; if (m) [].concat(m).forEach(ad); } }); return A; };
  const wrap = r => { if (!r || r.__gc) return; const f = r.render; r.__gc = 1; r.render = function (s, c) { const now = performance.now(); G.S.set(s, now); const q0 = G.Q; G.Q = []; try { return f.call(this, s, c); } finally { const Q = G.Q; G.Q = q0; if (Q.length) { const A = all(s); for (const o of Q) if (A.has(o)) G.R.set(o, now); } } }; }; G.wrap = wrap;
  { const ci = MO.c3I; if (ci) MO.c3I = (...a) => { const X = ci(...a); if (X) wrap(X.r); return X; }; }
  /* 記下哪些場景最近畫過（小遊戲、天災有自己的場景） */ const sc = MO.scene; MO.scene = async (...a) => { G.R.clear(); G.S.clear(); const r = await sc(...a), Z = MO.Z; if (Z && Z.r) { Z.eco = S.moHd !== 'h'; wrap(Z.r); } return r; };
  { const cl = MO.close; MO.close = (...a) => { G.R.clear(); G.S.clear(); return cl(...a); }; const hs = MO.hdSet; MO.hdSet = (...a) => { const r = hs(...a); if (MO.Z) MO.Z.eco = S.moHd !== 'h'; return r; }; }
  const tex = (m, now) => { for (const k in m) { const v = m[k]; if (v && v.isTexture && G.R.has(v)) G.R.set(v, now); } if (m.uniforms) for (const k in m.uniforms) { const v = m.uniforms[k] && m.uniforms[k].value; if (v && v.isTexture && G.R.has(v)) G.R.set(v, now); } if (G.R.has(m)) G.R.set(m, now); };
  const mark = (s, now) => { for (const v of [s.background, s.environment]) if (v && v.isTexture && G.R.has(v)) G.R.set(v, now); s.traverse(o => { if (G.R.has(o)) G.R.set(o, now); if (o.geometry && G.R.has(o.geometry)) G.R.set(o.geometry, now); for (const k of ['material', 'customDepthMaterial', 'customDistanceMaterial']) { const m = o[k]; if (!m) continue; if (Array.isArray(m)) m.forEach(q => tex(q, now)); else tex(m, now); } }); };
  /* 場上角色的每種表情都留著，換表情才不會頓一下 */ const faces = now => { const Z = MO.Z, D = [...(Z.D || []), MO.C3 && MO.C3.d]; for (const d of D) if (d && d.F) for (const k in d.F) for (const m in d.F[k]) { const t = d.F[k][m]; if (t && G.R.has(t)) G.R.set(t, now); } };
  MO.swpRun = now => { const Z = MO.Z; if (!Z) return 0; now = now || performance.now(); mark(Z.s, now); for (const [s, t] of G.S) { if (now - t > G.keep) { G.S.delete(s); continue; } if (s !== Z.s && s.traverse) mark(s, now); } if (MO.C3 && MO.C3.s) mark(MO.C3.s, now); faces(now); let n = 0; for (const [o, t] of G.R) if (now - t > G.keep) { G.R.delete(o); try { o.dispose(); n++; } catch (e) {} if (n >= 160) break; /* 一次不要清太多，免得頓一下 */ } G.n += n; return n; };
  { const vt = MO.vtick; MO.vtick = () => { vt(); const n = performance.now(); if (n - G.at > 6000) { G.at = n; try { MO.swpRun(n); } catch (e) { console.info('清理', e.message); } } }; }
  /* 名牌和標示跟著棋盤的張數走就好，不用每一格螢幕都算 */ { const mt = MO.markTick; let l = -1; MO.markTick = () => { const Z = MO.Z; if (Z && Z.t === l) return; l = Z ? Z.t : -1; return mt(); }; } }
