/* ============================================================
   AI 運算：每一種棋一個背景 Worker；取消時直接重開
   ============================================================ */
const Eng = { w: {}, id: 0,
  spawn(g) { if (!Eng.url) Eng.url = URL.createObjectURL(new Blob([ENG_SRC + ';onmessage=e=>{const{id,op,a}=e.data;try{postMessage({id,r:wkRun(op,a)})}catch(x){postMessage({id,e:x.message})}}'], {type: 'text/javascript'}));
    const W = {w: new Worker(Eng.url), p: new Map()}; W.w.onmessage = e => { const q = W.p.get(e.data.id); if (!q) return; W.p.delete(e.data.id); e.data.e ? q[1](new Error(e.data.e)) : q[0](e.data.r); }; W.w.onerror = e => { W.p.forEach(q => q[1](new Error(e.message || 'AI 運算錯誤'))); W.p.clear(); Eng.w[g] = null; }; return Eng.w[g] = W; },
  call(g, op, a) { const W = Eng.w[g] || Eng.spawn(g), id = ++Eng.id; return new Promise((res, rej) => { W.p.set(id, [res, rej]); W.w.postMessage({id, op, a}); }); },
  /* 放棄還沒算完的工作 */
  stop(g) { const W = Eng.w[g]; if (W && W.p.size) { W.w.terminate(); W.p.forEach(q => q[1](new Error('cancel'))); Eng.w[g] = null; } }
};
