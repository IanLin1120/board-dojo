/* v1.9.0 起每個版本都安裝新的 APK，不再線上替換介面：清掉以前下載過的舊介面 */
(function () { try { if (localStorage.getItem('bd.ota')) { localStorage.removeItem('bd.ota'); localStorage.removeItem('bd.otaFail'); indexedDB.deleteDatabase('bd-ota'); } } catch (e) {} })();
