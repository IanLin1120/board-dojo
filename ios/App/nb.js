/* iPhone 外殼和網頁之間的介面，名稱和 Android 版（MainActivity 的 Bridge）一樣，網頁不用分兩套 */
(function () {
  var H = window.webkit && webkit.messageHandlers && webkit.messageHandlers.nb; if (!H) return;
  var p = function (f) { try { H.postMessage({f: f, a: Array.prototype.slice.call(arguments, 1)}); return true; } catch (e) { return false; } };
  /* 需要馬上拿到結果的（只有貼上）用系統對話框的管道傳，外殼會攔下來，不會真的跳出視窗 */
  var ask = function (f) { try { return window.prompt('__nb__', f) || ''; } catch (e) { return ''; } };
  var sv = '', lk = '__LINK__';
  window.NB = {
    os: 'ios', version: function () { return '__VER__'; }, pad: __PAD__, dev: function () { return '__DEV__'; },
    vibrate: function (ms) { p('vib', ms, 0); }, vibrate2: function (ms, a) { p('vib', ms, a); },
    say: function (t, pi, r, v) { p('say', String(t), +pi || 1, +r || 1, v == null ? 1 : +v); }, hush: function () { p('hush'); },
    orient: function (m) { p('orient', m | 0); }, keepOn: function (n) { p('keepOn', n | 0); }, setBars: function (c, l) { p('bars', String(c), !!l); },
    openUrl: function (u) { p('open', String(u)); }, copy: function (t) { p('copy', String(t)); }, paste: function () { return ask('paste'); },
    share: function (t) { p('share', String(t)); }, shareTo: function (t) { p('line', String(t)); return 'app'; },
    shareImg: function (b, n, t, s) { return p(s ? 'shareImg' : 'saveImg', b, String(n || ''), String(t || '')); },
    shareFiles: function (j, t) { p('shareFiles', j, String(t || '')); return 'chooser'; },
    saveBegin: function (n) { sv = String(n); return p('saveBegin', sv); }, saveChunk: function (b) { return p('saveChunk', b); }, saveEnd: function () { return p('saveEnd') ? sv : ''; },
    link: function () { var l = lk; lk = ''; return l; }, webUpd: function (v) { p('webUpd', String(v)); }, reload: function () { p('reload'); }, setLook: function (n, i) { return p('look', i | 0); }
  };
  document.addEventListener('DOMContentLoaded', function () { document.documentElement.classList.add('iosApp'); });
})();
