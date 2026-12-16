/* 棋樂無窮網頁版的離線支援：優先用網路上的最新版，連不上或太慢就用上次存好的，所以放到主畫面後沒有網路也能玩。
   只處理這個網站自己的首頁、圖示；版本清單、語音包、線上對戰都直接走網路 */
const C = 'bd-web-1', PAGE = './';
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(C).then(c => c.addAll([PAGE, 'manifest.webmanifest', 'icon-180.png', 'icon-192.png', 'icon-512.png']))); });
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x.startsWith('bd-web-') && x !== C).map(x => caches.delete(x)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const q = e.request, u = new URL(q.url), base = new URL('./', self.location).pathname; if (q.method !== 'GET' || u.origin !== location.origin) return; const n = u.pathname.slice(base.length);
  if (q.mode === 'navigate' && (n === '' || n === 'index.html')) {
    const net = fetch(q).then(r => { if (r.ok) { const k = r.clone(); e.waitUntil(caches.open(C).then(c => c.put(PAGE, k))); } return r; });
    e.respondWith(caches.match(PAGE).then(old => old ? Promise.race([net.catch(() => old), new Promise(r => setTimeout(() => r(old.clone()), 6000))]) : net)); net.catch(() => {}); return; }
  if (/^(icon-\d+\.png|icon-mask\.png|manifest\.webmanifest)$/.test(n)) e.respondWith(fetch(q).then(r => { if (r.ok) { const k = r.clone(); e.waitUntil(caches.open(C).then(c => c.put(n, k))); } return r; }).catch(() => caches.match(n)));
});
