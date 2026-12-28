package com.ian.boarddojo;

import android.Manifest;
import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.ContentValues;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.os.VibrationEffect;
import android.os.Vibrator;
import android.provider.MediaStore;
import android.provider.Settings;
import android.util.Base64;
import android.view.View;
import android.view.ViewGroup;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.util.ArrayList;

/** 棋樂無窮：assets/index.html 以 https://app.local/ 載入 WebView；棋類 AI 全部在網頁的背景執行緒離線運算，原生端負責震動、檔案、分享、更新 */
public class MainActivity extends Activity {
    static final String HOST = "app.local"; static final int REQ_FILE = 11, REQ_CAM = 12;
    static MainActivity cur; static volatile boolean fg; String shareTx = "", ntGo = ""; WebView web; ValueCallback<Uri[]> fileCb; OutputStream saveOut; Uri saveUri; String saveName; android.widget.FrameLayout root; EngineHost eng; android.speech.tts.TextToSpeech tts; volatile boolean ttsOk, ttsLis, land, light; NanoHost nano; String link = ""; android.webkit.PermissionRequest camReq;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b); cur = this; if (b == null) { link = linkOf(getIntent()); shareTx = sharedOf(getIntent()); ntGo = ntOf(getIntent()); }
        getWindow().setStatusBarColor(Color.parseColor("#efe5d3")); getWindow().setNavigationBarColor(Color.parseColor("#efe5d3")); setBarsLight(true);
        web = new WebView(this); web.setLayoutParams(new ViewGroup.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        web.setBackgroundColor(Color.parseColor("#efe5d3")); web.setOverScrollMode(View.OVER_SCROLL_NEVER); web.setHapticFeedbackEnabled(false);
        /* Android 15 以上一律「滿版到邊」：自己把狀態列、導覽列、鍵盤的高度留出來，畫面才不會被蓋住 */
        root = new android.widget.FrameLayout(this); root.setBackgroundColor(Color.parseColor("#efe5d3")); root.addView(web); setContentView(root); setVolumeControlStream(android.media.AudioManager.STREAM_MUSIC);
        if (Build.VERSION.SDK_INT >= 35) root.setOnApplyWindowInsetsListener(new View.OnApplyWindowInsetsListener() { @Override public android.view.WindowInsets onApplyWindowInsets(View v, android.view.WindowInsets ins) {
            android.graphics.Insets bars = ins.getInsets(android.view.WindowInsets.Type.systemBars() | android.view.WindowInsets.Type.displayCutout()), ime = ins.getInsets(android.view.WindowInsets.Type.ime());
            v.setPadding(bars.left, bars.top, bars.right, Math.max(bars.bottom, ime.bottom)); return android.view.WindowInsets.CONSUMED; } });
        WebSettings s = web.getSettings(); s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true); s.setDatabaseEnabled(true); s.setAllowFileAccess(false); s.setAllowContentAccess(true);
        s.setSupportZoom(false); s.setTextZoom(100); s.setMediaPlaybackRequiresUserGesture(false); s.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        eng = new EngineHost(new File(getApplicationInfo().nativeLibraryDir), new File(getFilesDir(), "engines"), new EngineHost.Sink() {
            public void lines(String id, java.util.List<String> L) { js("window.NE&&NE.on(" + JSONObject.quote(id) + "," + new JSONArray(L) + ")"); }
            public void exit(String id, int code) { js("window.NE&&NE.exit(" + JSONObject.quote(id) + "," + code + ")"); }
            public void progress(String n, long d, long t, String err) { js("window.NE&&NE.prog(" + JSONObject.quote(n) + "," + d + "," + t + "," + (err == null ? "null" : JSONObject.quote(err)) + ")"); } });
        nano = new NanoHost(new NanoHost.Sink() { public void on(String j) { js("window.NANO&&NANO.on(" + j.replace("\u2028", " ").replace("\u2029", " ") + ")"); } });
        gac = new GAcct(this, new GAcct.Sink() { public void on(String j) { js("window.GDR&&GDR.nat(" + j.replace("\u2028", " ").replace("\u2029", " ") + ")"); } });
        web.addJavascriptInterface(new Bridge(), "NB"); web.setWebViewClient(new Client()); web.setWebChromeClient(new Chrome());
        web.loadUrl("https://" + HOST + "/index.html");
    }
    /** 邀請連結 boarddojo://room/房號、boarddojo://friend/代碼；只接受固定格式，其他內容一律不理 */
    static String linkOf(Intent i) { try { if (i == null || !Intent.ACTION_VIEW.equals(i.getAction()) || (i.getFlags() & Intent.FLAG_ACTIVITY_LAUNCHED_FROM_HISTORY) != 0) return ""; Uri u = i.getData(); if (u == null || !"boarddojo".equals(u.getScheme())) return ""; String h = u.getHost(), p = u.getLastPathSegment(), g = u.getQueryParameter("g"); if (p == null) return ""; p = p.toUpperCase(java.util.Locale.ROOT);
        if ("room".equals(h) && p.matches("[1-9][A-Z0-9]{5}")) return "?room=" + p + (g != null && g.matches("[a-z0-9]{2,5}") ? "&g=" + g : ""); if ("friend".equals(h) && p.matches("[A-HJ-NP-Z2-9]{12}")) return "?friend=" + p; } catch (Throwable t) { } return ""; }
    /** 別的 App 分享進來的文字（社群的個人檔案連結） */
    static String sharedOf(Intent i) { try { if (i == null || !Intent.ACTION_SEND.equals(i.getAction()) || (i.getFlags() & Intent.FLAG_ACTIVITY_LAUNCHED_FROM_HISTORY) != 0) return ""; CharSequence t = i.getCharSequenceExtra(Intent.EXTRA_TEXT); String s = t == null ? "" : t.toString(); return s.length() > 2000 ? s.substring(0, 2000) : s; } catch (Throwable t) { return ""; } }
    /** 點通知進來：種類、好友代碼、文章代碼，只收固定格式 */
    static String ntOf(Intent i) { try { String c = i == null ? null : i.getStringExtra("ntc"), u = i == null ? null : i.getStringExtra("ntu"), x = i == null ? null : i.getStringExtra("ntx"); if (c == null || (i.getFlags() & Intent.FLAG_ACTIVITY_LAUNCHED_FROM_HISTORY) != 0 || !c.matches("dm|inv|on|re|at|jo|fr|day")) return ""; if (u == null || !u.matches("[A-HJ-NP-Z2-9]{12}")) u = ""; if (x == null || !x.matches("[A-HJ-NP-Z2-9]{12}-[a-z0-9]{8}(/[A-HJ-NP-Z2-9]{12}-[a-z0-9]{8})?")) x = ""; return new JSONArray().put(c).put(u).put(x).toString(); } catch (Throwable t) { return ""; } }
    @Override protected void onNewIntent(Intent i) { super.onNewIntent(i); String l = linkOf(i); if (!l.isEmpty()) js("window.onLink&&onLink(" + JSONObject.quote(l) + ")"); String t = sharedOf(i); if (!t.isEmpty()) js("window.onShare&&onShare(" + JSONObject.quote(t) + ")"); String n = ntOf(i); if (!n.isEmpty()) js("window.onNtfGo&&onNtfGo.apply(null," + n + ")"); }
    /** 掃描 QR Code 的相機：只給 App 自己的頁面，而且只給影像 */
    void camera(android.webkit.PermissionRequest r) { boolean v = false, a = false; for (String x : r.getResources()) { if (android.webkit.PermissionRequest.RESOURCE_VIDEO_CAPTURE.equals(x)) v = true; if (android.webkit.PermissionRequest.RESOURCE_AUDIO_CAPTURE.equals(x)) a = true; } if ((!v && !a) || r.getOrigin() == null || !HOST.equals(r.getOrigin().getHost())) { r.deny(); return; }
        ArrayList<String> need = new ArrayList<String>(); if (v && checkSelfPermission(android.Manifest.permission.CAMERA) != PackageManager.PERMISSION_GRANTED) need.add(android.Manifest.permission.CAMERA); if (a && checkSelfPermission(android.Manifest.permission.RECORD_AUDIO) != PackageManager.PERMISSION_GRANTED) need.add(android.Manifest.permission.RECORD_AUDIO);
        if (need.isEmpty()) { r.grant(granted(v, a)); return; } if (camReq != null) camReq.deny(); camReq = r; camV = v; camA = a; requestPermissions(need.toArray(new String[0]), REQ_CAM); }
    boolean camV, camA; GAcct gac;
    /** 只給已經允許的：相機（掃 QR Code）、麥克風（線上對戰的語音訊息） */
    String[] granted(boolean v, boolean a) { ArrayList<String> L = new ArrayList<String>(); if (v && checkSelfPermission(android.Manifest.permission.CAMERA) == PackageManager.PERMISSION_GRANTED) L.add(android.webkit.PermissionRequest.RESOURCE_VIDEO_CAPTURE); if (a && checkSelfPermission(android.Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED) L.add(android.webkit.PermissionRequest.RESOURCE_AUDIO_CAPTURE); return L.toArray(new String[0]); }
    @Override public void onRequestPermissionsResult(int q, String[] p, int[] g) { super.onRequestPermissionsResult(q, p, g); if (q == 13) { js("window.onNtf&&onNtf(" + NtfService.allowed(this) + ")"); return; } if (q != REQ_CAM || camReq == null) return; android.webkit.PermissionRequest r = camReq; camReq = null; String[] ok = granted(camV, camA); if (ok.length > 0) r.grant(ok); else r.deny(); }
    @Override protected void onResume() { super.onResume(); fg = true; NtfService.clear(this); if (web != null) web.onResume(); fastDisplay(); }
    /** 螢幕更新率：沒選幀率時用最高的（有些手機預設只給 60）；選了就用剛好整除的那一種，例如選 60 用 60Hz、選 30 也用 60Hz */
    int fpsWant = -1;
    java.util.List<android.view.Display.Mode> modes(android.view.Display.Mode now) { java.util.List<android.view.Display.Mode> L = new ArrayList<android.view.Display.Mode>(); for (android.view.Display.Mode m : getWindowManager().getDefaultDisplay().getSupportedModes()) if (m.getPhysicalWidth() == now.getPhysicalWidth() && m.getPhysicalHeight() == now.getPhysicalHeight()) L.add(m); return L; }
    void fastDisplay() { try { if (fpsWant < 0) fpsWant = getPreferences(MODE_PRIVATE).getInt("fps", 0); android.view.Display.Mode now = getWindowManager().getDefaultDisplay().getMode(), best = now, fit = null;
        for (android.view.Display.Mode m : modes(now)) { float r = m.getRefreshRate(); if (r > best.getRefreshRate() + .5f) best = m; if (fpsWant > 0 && r > 50) { float q = r / fpsWant; int k = Math.round(q); if (k >= 1 && Math.abs(q - k) < .04f && (fit == null || r < fit.getRefreshRate() - .5f)) fit = m; } }
        if (fit != null) best = fit; android.view.WindowManager.LayoutParams p = getWindow().getAttributes(); if (p.preferredDisplayModeId != best.getModeId()) { p.preferredDisplayModeId = best.getModeId(); p.preferredRefreshRate = best.getRefreshRate(); getWindow().setAttributes(p); }
        if (Build.VERSION.SDK_INT >= 35 && web != null) web.setRequestedFrameRate(fit != null ? fit.getRefreshRate() : View.REQUESTED_FRAME_RATE_CATEGORY_HIGH); } catch (Throwable t) { } }
    @Override protected void onPause() { super.onPause(); fg = false; if (web != null) web.onPause(); }
    @Override protected void onDestroy() { if (cur == this) cur = null; if (eng != null) eng.stopAll(); if (nano != null) nano.close(); if (tts != null) tts.shutdown(); super.onDestroy(); }
    void js(final String code) { runOnUiThread(new Runnable() { public void run() { try { if (web != null) web.evaluateJavascript(code, null); } catch (Throwable t) { } } }); }

    /** 原生 → 網頁的事件（更新進度） */
    static void emit(String type, final String json) {
        final MainActivity a = cur; if (a == null || a.web == null) return; if (!"apk".equals(type)) return;
        final String js = "window.Upd&&Upd.onApk(" + JSONObject.quote(json) + ")";
        a.runOnUiThread(new Runnable() { public void run() { try { a.web.evaluateJavascript(js, null); } catch (Throwable t) { } } });
    }
    void setBarsLight(boolean l) { light = l; int f = 0; if (light) { f |= View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR; if (Build.VERSION.SDK_INT >= 26) f |= View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR; } if (land) f |= View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY; getWindow().getDecorView().setSystemUiVisibility(f); }
    /** 畫面方向：1 橫式（藏起狀態列）、2 固定直式、0 預設（手機直式、平板可以自己旋轉） */
    void orient(int m) { boolean l = m == 1; land = l; boolean tab = m == 0 && getResources().getConfiguration().smallestScreenWidthDp >= 600; setRequestedOrientation(l ? android.content.pm.ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE : tab ? android.content.pm.ActivityInfo.SCREEN_ORIENTATION_UNSPECIFIED : android.content.pm.ActivityInfo.SCREEN_ORIENTATION_PORTRAIT); setBarsLight(light); root.setBackgroundColor(l ? Color.parseColor("#2a1218") : Color.parseColor("#efe5d3")); }
    @Override public void onWindowFocusChanged(boolean f) { super.onWindowFocusChanged(f); if (f && land) setBarsLight(light); }
    @Override public void onBackPressed() { web.evaluateJavascript("(window.__back&&window.__back())?1:0", new ValueCallback<String>() { @Override public void onReceiveValue(String v) { if (!"1".equals(v)) moveTaskToBack(true); } }); }
    static String mime(String p) { p = p.toLowerCase(); if (p.endsWith(".html")) return "text/html"; if (p.endsWith(".js") || p.endsWith(".mjs")) return "application/javascript"; if (p.endsWith(".css")) return "text/css"; if (p.endsWith(".json") || p.endsWith(".webmanifest")) return "application/json"; if (p.endsWith(".png")) return "image/png"; return "application/octet-stream"; }
    void openExternal(String url) { try { Intent i = new Intent(Intent.ACTION_VIEW, Uri.parse(url)); i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK); startActivity(i); } catch (Exception e) { Toast.makeText(this, "無法開啟連結", Toast.LENGTH_SHORT).show(); } }

    class Client extends WebViewClient {
        @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
            Uri u = r.getUrl(); if (!HOST.equals(u.getHost())) return null; String p = u.getPath(); if (p == null || p.equals("/") || p.isEmpty()) p = "/index.html";
            try { InputStream in = getAssets().open(p.substring(1)); String m = mime(p); WebResourceResponse res = new WebResourceResponse(m, m.startsWith("text/") || m.contains("json") || m.contains("javascript") ? "utf-8" : null, in);
                java.util.HashMap<String, String> h = new java.util.HashMap<String, String>(); h.put("Access-Control-Allow-Origin", "*"); res.setResponseHeaders(h); return res; }
            catch (Exception e) { return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", null, new java.io.ByteArrayInputStream(new byte[0])); }
        }
        @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { Uri u = r.getUrl(); if (HOST.equals(u.getHost())) return false; openExternal(u.toString()); return true; }
    }
    class Chrome extends WebChromeClient {
        @Override public void onPermissionRequest(final android.webkit.PermissionRequest r) { runOnUiThread(new Runnable() { public void run() { try { camera(r); } catch (Throwable t) { r.deny(); } } }); }
        @Override public void onPermissionRequestCanceled(android.webkit.PermissionRequest r) { if (camReq == r) camReq = null; }
        @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams p) {
            if (fileCb != null) fileCb.onReceiveValue(null); fileCb = cb;
            String type = "*/*"; String[] acc = p.getAcceptTypes(); ArrayList<String> mimes = new ArrayList<String>();
            if (acc != null) for (String a : acc) if (a != null) for (String x : a.split(",")) { x = x.trim(); if (x.contains("/")) mimes.add(x); }
            Intent pick = new Intent(Intent.ACTION_GET_CONTENT); pick.addCategory(Intent.CATEGORY_OPENABLE);
            if (mimes.size() == 1) type = mimes.get(0); pick.setType(type); if (mimes.size() > 1) pick.putExtra(Intent.EXTRA_MIME_TYPES, mimes.toArray(new String[0]));
            if (p.getMode() == FileChooserParams.MODE_OPEN_MULTIPLE) pick.putExtra(Intent.EXTRA_ALLOW_MULTIPLE, true);
            try { startActivityForResult(Intent.createChooser(pick, "選擇檔案"), REQ_FILE); } catch (Exception e) { fileCb = null; cb.onReceiveValue(null); }
            return true;
        }
    }
    @Override protected void onActivityResult(int req, int res, Intent data) {
        if (gac != null && gac.result(req, res, data)) return;
        if (req != REQ_FILE) { super.onActivityResult(req, res, data); return; }
        ValueCallback<Uri[]> cb = fileCb; fileCb = null; if (cb == null) return; ArrayList<Uri> out = new ArrayList<Uri>();
        if (res == RESULT_OK && data != null) { if (data.getClipData() != null) { ClipData cd = data.getClipData(); for (int i = 0; i < cd.getItemCount(); i++) if (cd.getItemAt(i).getUri() != null) out.add(cd.getItemAt(i).getUri()); } else if (data.getData() != null) out.add(data.getData()); }
        cb.onReceiveValue(out.isEmpty() ? null : out.toArray(new Uri[0]));
    }

    class Bridge {
        /* ---- 背景通知 ---- */
        @JavascriptInterface public void ntf(String cfg) { NtfService.apply(MainActivity.this, cfg); }
        @JavascriptInterface public boolean ntfOk() { return NtfService.allowed(MainActivity.this); }
        /* 已經允許回 true；要問使用者就回 false，結果由 onNtf 通知 */
        @JavascriptInterface public boolean ntfAsk() { if (NtfService.allowed(MainActivity.this)) return true; runOnUiThread(new Runnable() { public void run() { if (Build.VERSION.SDK_INT >= 33) requestPermissions(new String[]{"android.permission.POST_NOTIFICATIONS"}, 13); } }); return false; }
        @JavascriptInterface public void ntfShow(String c, String u, String title, String text) { if (c != null && c.matches("dm|inv|on|re|at|jo|fr|day") && !fg) NtfService.show(MainActivity.this, c, u, "", title, text); }
        @JavascriptInterface public void ntfBat() { runOnUiThread(new Runnable() { public void run() { try { android.os.PowerManager pm = (android.os.PowerManager) getSystemService(Context.POWER_SERVICE); if (pm.isIgnoringBatteryOptimizations(getPackageName())) { Toast.makeText(MainActivity.this, "已經允許了", Toast.LENGTH_SHORT).show(); return; } startActivity(new Intent(Settings.ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS, Uri.parse("package:" + getPackageName()))); } catch (Throwable t) { try { startActivity(new Intent(Settings.ACTION_IGNORE_BATTERY_OPTIMIZATION_SETTINGS)); } catch (Throwable e) { } } } }); }
        /* 背景通知的狀態、測試 */
        /* 馬上測，結果由 onNtfTest 一步一步通知 */ @JavascriptInterface public void ntfNow(String tp, String r) { if (tp != null && r != null && tp.matches("bdojo/u/[A-HJ-NP-Z2-9]{12}") && r.length() < 4000) NtfService.testNow(MainActivity.this, tp, r); }
        /* 畫面在背景時收到的好友訊息，交給背景服務跳通知 */ @JavascriptInterface public void ntfRaw(String tp, String r) { if (tp != null && r != null && !fg && r.length() < 60000) NtfService.feed(getApplicationContext(), tp, r); }
        @JavascriptInterface public String ntfSt() { return NtfService.status(MainActivity.this); }
        @JavascriptInterface public void ntfTest(String tp, String r) { if (tp != null && r != null && tp.matches("bdojo/u/[A-HJ-NP-Z2-9]{12}") && r.length() < 4000) NtfService.test(MainActivity.this, tp, r); }
        /* 系統的通知設定頁（橫幅、鎖定畫面、聲音） */
        @JavascriptInterface public void ntfSys() { runOnUiThread(new Runnable() { public void run() { try { startActivity(new Intent(Settings.ACTION_APP_NOTIFICATION_SETTINGS).putExtra(Settings.EXTRA_APP_PACKAGE, getPackageName())); } catch (Throwable t) { } } }); }
        /* 這個 App 的系統設定頁（電池用量、自動啟動都在裡面） */
        @JavascriptInterface public void ntfApp() { runOnUiThread(new Runnable() { public void run() { try { startActivity(new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.parse("package:" + getPackageName()))); } catch (Throwable t) { } } }); }
        @JavascriptInterface public synchronized String ntfGo() { String l = ntGo; ntGo = ""; return l; }
        @JavascriptInterface public synchronized String shared() { String l = shareTx; shareTx = ""; return l; }
        /* ---- 影片、大張圖片：分段收進暫存檔，再存相簿或分享 ---- */
        File outF; OutputStream outS;
        @JavascriptInterface public synchronized boolean outBegin(String name) { try { File d = ShareFiles.dir(MainActivity.this); File[] old = d.listFiles(); if (old != null) for (File f : old) f.delete(); String n = name.replaceAll("[\\\\/:*?\"<>|\\x00-\\x1f]", "_"); if (n.startsWith(".")) n = "_" + n; outF = new File(d, n); outS = new java.io.BufferedOutputStream(new FileOutputStream(outF)); return true; } catch (Throwable t) { return false; } }
        @JavascriptInterface public synchronized void outChunk(String b64) { try { if (outS != null) outS.write(Base64.decode(b64, Base64.DEFAULT)); } catch (Throwable t) { try { outS.close(); } catch (Throwable e) { } outS = null; } }
        @JavascriptInterface public synchronized boolean outEnd() { if (outS == null) return false; try { outS.close(); outS = null; return outF.length() > 0; } catch (Throwable t) { outS = null; return false; } }
        @JavascriptInterface public boolean saveMedia(String name, String mime) { try { if (outF == null || !outF.exists()) return false; boolean v = mime.startsWith("video"); Uri uri; if (Build.VERSION.SDK_INT >= 29) { ContentValues cv = new ContentValues(); cv.put(MediaStore.MediaColumns.DISPLAY_NAME, outF.getName()); cv.put(MediaStore.MediaColumns.MIME_TYPE, mime); cv.put(MediaStore.MediaColumns.RELATIVE_PATH, (v ? Environment.DIRECTORY_MOVIES : Environment.DIRECTORY_PICTURES) + "/" + getString(R.string.app_name)); cv.put(MediaStore.MediaColumns.IS_PENDING, 1); uri = getContentResolver().insert(v ? MediaStore.Video.Media.EXTERNAL_CONTENT_URI : MediaStore.Images.Media.EXTERNAL_CONTENT_URI, cv); if (uri == null) return false; InputStream in = new java.io.FileInputStream(outF); OutputStream os = getContentResolver().openOutputStream(uri); byte[] b = new byte[65536]; int n; while ((n = in.read(b)) > 0) os.write(b, 0, n); in.close(); os.close(); cv.clear(); cv.put(MediaStore.MediaColumns.IS_PENDING, 0); getContentResolver().update(uri, cv, null, null); return true; }
            if (checkSelfPermission(Manifest.permission.WRITE_EXTERNAL_STORAGE) != PackageManager.PERMISSION_GRANTED) { runOnUiThread(new Runnable() { public void run() { requestPermissions(new String[]{Manifest.permission.WRITE_EXTERNAL_STORAGE}, 14); } }); return false; } File d = new File(Environment.getExternalStoragePublicDirectory(v ? Environment.DIRECTORY_MOVIES : Environment.DIRECTORY_PICTURES), getString(R.string.app_name)); d.mkdirs(); File f = new File(d, outF.getName()); InputStream in = new java.io.FileInputStream(outF); OutputStream os = new FileOutputStream(f); byte[] b = new byte[65536]; int n; while ((n = in.read(b)) > 0) os.write(b, 0, n); in.close(); os.close(); android.media.MediaScannerConnection.scanFile(MainActivity.this, new String[]{f.getPath()}, null, null); return true; } catch (Throwable t) { return false; } }
        @JavascriptInterface public boolean shareOut(String name, final String mime, final String text) { try { if (outF == null || !outF.exists()) return false; final Uri u = ShareFiles.uri(MainActivity.this, outF); runOnUiThread(new Runnable() { public void run() { try { Intent i = new Intent(Intent.ACTION_SEND); i.setType(mime); i.putExtra(Intent.EXTRA_STREAM, u); if (text != null && !text.isEmpty()) i.putExtra(Intent.EXTRA_TEXT, text); i.setClipData(ClipData.newRawUri("media", u)); i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION); startActivity(Intent.createChooser(i, "分享到")); } catch (Throwable t) { Toast.makeText(MainActivity.this, "沒有可以分享的 App", Toast.LENGTH_SHORT).show(); } } }); return true; } catch (Throwable t) { return false; } }
        /* ---- Google 帳戶登入、雲端備份用的授權 ---- */
        @JavascriptInterface public String gInfo() { return gac.info(); }
        @JavascriptInterface public void gPick() { runOnUiThread(new Runnable() { public void run() { gac.pick(); } }); }
        @JavascriptInterface public void gTok(final String id, final boolean ui, final String bad) { runOnUiThread(new Runnable() { public void run() { gac.token(id, ui, bad); } }); }
        @JavascriptInterface public void gOut() { gac.out(); }
        /* ---- 外部引擎 ---- */
        @JavascriptInterface public String engInfo() { return "{\"libs\":" + eng.list(eng.libs) + ",\"files\":" + eng.list(eng.data) + ",\"dp\":" + EngineHost.dotprod() + ",\"cores\":" + Runtime.getRuntime().availableProcessors() + "}"; }
        @JavascriptInterface public String engStart(String id, String lib, String args) { try { JSONArray a = new JSONArray(args); ArrayList<String> L = new ArrayList<String>(); for (int i = 0; i < a.length(); i++) L.add(a.getString(i)); return eng.start(id, lib, L); } catch (Throwable t) { return "引擎啟動失敗：" + t.getMessage(); } }
        @JavascriptInterface public boolean engSend(String id, String line) { return eng.send(id, line); }
        @JavascriptInterface public void engStop(String id) { eng.stop(id); }
        @JavascriptInterface public String engPath(String name) { return eng.file(name).getAbsolutePath(); }
        @JavascriptInterface public boolean engWrite(String name, String text) { try { eng.write(name, text); return true; } catch (Throwable t) { return false; } }
        /* 只允許從本 App 的更新網址下載 */
        @JavascriptInterface public boolean engGet(String name, String sha, double size) { try { eng.download(name, Updater.SOURCE + "engines/" + EngineHost.safe(name), sha, (long) size); return true; } catch (Throwable t) { return false; } }
        @JavascriptInterface public void engCancel(String name) { eng.cancel(name); }
        @JavascriptInterface public void engDel(String name) { try { eng.file(name).delete(); } catch (Throwable t) { } }
        /* ---- 語音（手機內建的文字轉語音） ---- */
        @JavascriptInterface public void say(final String text, final float pitch, final float rate, final float vol) { runOnUiThread(new Runnable() { public void run() { try {
            if (tts == null) { tts = new android.speech.tts.TextToSpeech(MainActivity.this, new android.speech.tts.TextToSpeech.OnInitListener() { public void onInit(int st) { if (st == 0) { int r = tts.setLanguage(java.util.Locale.TAIWAN); if (r < 0) r = tts.setLanguage(java.util.Locale.CHINESE); ttsOk = r >= 0; if (ttsOk) say(text, pitch, rate, vol); } } }); return; }
            if (!ttsOk) return; tts.setPitch(pitch); tts.setSpeechRate(rate); Bundle b = new Bundle(); b.putFloat(android.speech.tts.TextToSpeech.Engine.KEY_PARAM_VOLUME, vol); tts.speak(text, android.speech.tts.TextToSpeech.QUEUE_FLUSH, b, "v"); } catch (Throwable t) { } } }); }
        /* 手機裡有哪些台灣華語語音；第一次呼叫會先啟動語音引擎，下次再問就有 */
        @JavascriptInterface public void hush() { runOnUiThread(new Runnable() { public void run() { try { if (tts != null) tts.stop(); } catch (Throwable t) { } } }); }
        @JavascriptInterface public String ttsVoices() { JSONArray a = new JSONArray(); try { if (tts == null) { say("", 1f, 1f, 0f); return "[]"; } java.util.Set<android.speech.tts.Voice> vs = tts.getVoices(); if (vs != null) for (android.speech.tts.Voice v : vs) { java.util.Locale l = v.getLocale(); if (l == null || !"TW".equals(l.getCountry()) && !"TWN".equals(l.getISO3Country())) continue; java.util.Set<String> f = v.getFeatures(); if (f != null && f.contains("notInstalled")) continue; a.put(v.getName()); } } catch (Throwable t) { } return a.toString(); }
        @JavascriptInterface public void sayV(final String text, final String voice, final float pitch, final float rate) { runOnUiThread(new Runnable() { public void run() { try { if (tts == null) { say(text, pitch, rate, 1f); return; } java.util.Set<android.speech.tts.Voice> vs = tts.getVoices(); if (vs != null) for (android.speech.tts.Voice v : vs) if (v.getName().equals(voice)) { tts.setVoice(v); break; } tts.setPitch(pitch); tts.setSpeechRate(rate); tts.speak(text, android.speech.tts.TextToSpeech.QUEUE_FLUSH, new Bundle(), "v"); } catch (Throwable t) { } } }); }
        /* 合成成聲音檔交給網頁播放，網頁再加上語調起伏；完成時呼叫 Vo.wav(編號, base64) */
        @JavascriptInterface public void synth(final String id, final String text, final String voice, final float pitch, final float rate) { runOnUiThread(new Runnable() { public void run() { final File f = new File(getCacheDir(), "v_" + id.replaceAll("[^A-Za-z0-9]", "") + ".wav"); try { if (tts == null || !ttsOk) { js("window.Vo&&Vo.wav(" + JSONObject.quote(id) + ",'')"); if (tts == null) say("", 1f, 1f, 0f); return; }
            if (!ttsLis) { ttsLis = true; tts.setOnUtteranceProgressListener(new android.speech.tts.UtteranceProgressListener() { public void onStart(String u) { } public void onError(String u) { done(u, false); } public void onDone(String u) { done(u, true); }
                void done(String u, boolean ok) { if (u == null || !u.startsWith("s:")) return; String k = u.substring(2), b = ""; File g = new File(getCacheDir(), "v_" + k.replaceAll("[^A-Za-z0-9]", "") + ".wav"); try { if (ok && g.length() > 100 && g.length() < 4000000) { byte[] d = new byte[(int) g.length()]; java.io.DataInputStream in = new java.io.DataInputStream(new java.io.FileInputStream(g)); in.readFully(d); in.close(); b = Base64.encodeToString(d, Base64.NO_WRAP); } } catch (Throwable t) { } g.delete(); js("window.Vo&&Vo.wav(" + JSONObject.quote(k) + ",'" + b + "')"); } }); }
            java.util.Set<android.speech.tts.Voice> vs = tts.getVoices(); if (vs != null) for (android.speech.tts.Voice v : vs) if (v.getName().equals(voice)) { tts.setVoice(v); break; } tts.setPitch(pitch); tts.setSpeechRate(rate); if (tts.synthesizeToFile(text, new Bundle(), f, "s:" + id) != 0) js("window.Vo&&Vo.wav(" + JSONObject.quote(id) + ",'')"); } catch (Throwable t) { js("window.Vo&&Vo.wav(" + JSONObject.quote(id) + ",'')"); } } }); }
        /* ---- 畫面方向 ---- */
        @JavascriptInterface public void orient(final int l) { runOnUiThread(new Runnable() { public void run() { try { MainActivity.this.orient(l); } catch (Throwable t) { } } }); }
        /* ---- 手機裡的離線 Gemini（Gemini Nano） ---- */
        @JavascriptInterface public void nanoStatus() { nano.status(); }
        @JavascriptInterface public void nanoDown() { nano.download(); }
        @JavascriptInterface public void nanoAsk(String id, String prompt, String b64, float temp) { nano.ask(id, prompt, b64, temp, 120); }
        @JavascriptInterface public void nanoAskT(String id, String prompt, String b64, float temp, int sec) { nano.ask(id, prompt, b64, temp, Math.max(5, Math.min(120, sec))); }
        @JavascriptInterface public void nanoReset() { nano.reset(); }
        /** 剩餘空間與 AICore 版本，卡住時給使用者看 */
        @JavascriptInterface public String nanoInfo() { JSONObject o = new JSONObject(); try { o.put("free", new android.os.StatFs(getFilesDir().getPath()).getAvailableBytes()); } catch (Throwable t) { } try { o.put("ver", getPackageManager().getPackageInfo("com.google.android.aicore", 0).versionName); } catch (Throwable t) { } return o.toString(); }
        /** 0 開 AICore 的應用程式資訊、1 開 Play 商店 */
        @JavascriptInterface public void nanoOpen(final int store) { runOnUiThread(new Runnable() { public void run() { String p = "com.google.android.aicore"; try { startActivity(store == 1 ? new Intent(Intent.ACTION_VIEW, Uri.parse("market://details?id=" + p)) : new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.parse("package:" + p))); } catch (Throwable t) { if (store == 1) openExternal("https://play.google.com/store/apps/details?id=" + p); else try { startActivity(new Intent(Settings.ACTION_APPLICATION_SETTINGS)); } catch (Throwable u) { } } } }); }
        /* ---- App 名稱與圖示（25 種組合，各是一個 activity-alias） ---- */
        @JavascriptInterface public boolean setLook(int name, int icon) { try { PackageManager pm = getPackageManager(); String on = "L" + name + icon; if (!on.matches("L[0-4][0-4]|L0[56]")) return false; String pk = getPackageName();
            pm.setComponentEnabledSetting(new android.content.ComponentName(pk, "com.ian.boarddojo." + on), PackageManager.COMPONENT_ENABLED_STATE_ENABLED, PackageManager.DONT_KILL_APP);
            for (int i = 0; i < 5; i++) for (int j = 0; j < (i == 0 ? 7 : 5); j++) { String c = "L" + i + j; if (!c.equals(on)) pm.setComponentEnabledSetting(new android.content.ComponentName(pk, "com.ian.boarddojo." + c), PackageManager.COMPONENT_ENABLED_STATE_DISABLED, PackageManager.DONT_KILL_APP); } return true; } catch (Throwable t) { return false; } }
        @JavascriptInterface public void vibrate(int ms) { vibrate2(ms, 0); }
        @JavascriptInterface public void vibrate2(int ms, int amp) { try { Vibrator v = (Vibrator) getSystemService(Context.VIBRATOR_SERVICE); if (v == null) return; ms = Math.max(1, Math.min(600, ms)); amp = Math.max(1, Math.min(255, amp));
            if (Build.VERSION.SDK_INT >= 26) v.vibrate(VibrationEffect.createOneShot(ms, v.hasAmplitudeControl() ? amp : VibrationEffect.DEFAULT_AMPLITUDE)); else v.vibrate(ms); } catch (Exception e) { } }
        @JavascriptInterface public String shareFiles(final String b64Json, final String text, final String pkg) {
            try { JSONArray a = new JSONArray(b64Json); File d = ShareFiles.dir(MainActivity.this); File[] old = d.listFiles(); if (old != null) for (File f : old) f.delete();
                final ArrayList<Uri> us = new ArrayList<Uri>(); String mt = null;
                for (int k = 0; k < a.length(); k++) { JSONObject o = a.getJSONObject(k); String m = o.optString("mime", "image/jpeg"); String ext = m.contains("pdf") ? ".pdf" : m.contains("png") ? ".png" : ".jpg";
                    File f = new File(d, "board_" + System.currentTimeMillis() + "_" + k + ext); FileOutputStream os = new FileOutputStream(f); os.write(Base64.decode(o.getString("b64"), Base64.DEFAULT)); os.close(); us.add(ShareFiles.uri(MainActivity.this, f));
                    mt = mt == null ? m : (mt.equals(m) ? mt : (mt.startsWith("image/") && m.startsWith("image/") ? "image/*" : "*/*")); }
                final String type = mt == null ? "*/*" : mt; final String[] res = {"chooser"}; final java.util.concurrent.CountDownLatch done = new java.util.concurrent.CountDownLatch(1);
                runOnUiThread(new Runnable() { public void run() {
                    Intent i = new Intent(us.size() > 1 ? Intent.ACTION_SEND_MULTIPLE : Intent.ACTION_SEND); i.setType(type);
                    if (us.size() > 1) i.putParcelableArrayListExtra(Intent.EXTRA_STREAM, us); else if (us.size() == 1) i.putExtra(Intent.EXTRA_STREAM, us.get(0));
                    if (text != null && !text.isEmpty()) i.putExtra(Intent.EXTRA_TEXT, text); i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
                    if (us.size() > 0) { ClipData cd = ClipData.newRawUri("file", us.get(0)); for (int k = 1; k < us.size(); k++) cd.addItem(new ClipData.Item(us.get(k))); i.setClipData(cd); }
                    boolean ok = false; if (pkg != null && !pkg.isEmpty()) { try { Intent j = new Intent(i); j.setPackage(pkg); startActivity(j); ok = true; res[0] = "app"; } catch (Throwable t) { } }
                    if (!ok) { try { startActivity(Intent.createChooser(i, "傳到哪個 App？")); } catch (Throwable t) { res[0] = "fail"; } }
                    done.countDown(); } });
                done.await(3, java.util.concurrent.TimeUnit.SECONDS); return res[0];
            } catch (Throwable t) { return "fail"; } }
        /** 這個安裝檔的簽章憑證指紋（SHA-256）。後台用來確認是不是原版，被別人重新包裝過就會不一樣 */
        @SuppressWarnings("deprecation") @JavascriptInterface public String cert() { try { android.content.pm.PackageManager pm = getPackageManager(); android.content.pm.Signature[] s = Build.VERSION.SDK_INT >= 28 ? pm.getPackageInfo(getPackageName(), android.content.pm.PackageManager.GET_SIGNING_CERTIFICATES).signingInfo.getApkContentsSigners() : pm.getPackageInfo(getPackageName(), android.content.pm.PackageManager.GET_SIGNATURES).signatures; byte[] h = java.security.MessageDigest.getInstance("SHA-256").digest(s[0].toByteArray()); StringBuilder b = new StringBuilder(); for (byte x : h) b.append(String.format("%02x", x & 255)); return b.toString(); } catch (Throwable t) { return ""; } }
        /** 這支手機在本 App 裡的代號（系統給每個 App 的都不一樣，再打亂一次，查不出是哪支手機）；停權用 */
        @JavascriptInterface public String dev() { try { byte[] h = java.security.MessageDigest.getInstance("SHA-256").digest(("bdojo-dev|" + Settings.Secure.getString(getContentResolver(), Settings.Secure.ANDROID_ID)).getBytes("UTF-8")); StringBuilder b = new StringBuilder(); for (int i = 0; i < 8; i++) b.append(String.format("%02x", h[i] & 255)); return b.toString(); } catch (Throwable t) { return ""; } }
        @JavascriptInterface public String version() { try { return getPackageManager().getPackageInfo(getPackageName(), 0).versionName; } catch (Exception e) { return ""; } }
        @JavascriptInterface public void openUrl(final String url) { runOnUiThread(new Runnable() { public void run() { openExternal(url); } }); }
        @JavascriptInterface public boolean canInstall() { return getPackageManager().canRequestPackageInstalls(); }
        @JavascriptInterface public void askInstall() { runOnUiThread(new Runnable() { public void run() { try { startActivity(new Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:" + getPackageName()))); } catch (Throwable t) { } } }); }
        @JavascriptInterface public void installApk(String url) { Updater.start(MainActivity.this, url); }
        /* 線上對戰或掛機代打時，螢幕保持開著 */
        /** 手機螢幕支援哪些更新率，例如 [60,90,120,144] */
        @JavascriptInterface public String rates() { try { java.util.TreeSet<Integer> T = new java.util.TreeSet<Integer>(); android.view.Display d = getWindowManager().getDefaultDisplay(); android.view.Display.Mode now = d.getMode(); for (android.view.Display.Mode m : modes(now)) T.add(Math.round(m.getRefreshRate())); if (Build.VERSION.SDK_INT >= 31) for (float r : now.getAlternativeRefreshRates()) T.add(Math.round(r)); return T.toString(); } catch (Throwable t) { return "[]"; } }
        /** 螢幕現在實際的更新率 */
        @JavascriptInterface public float hz() { try { return getWindowManager().getDefaultDisplay().getRefreshRate(); } catch (Throwable t) { return 0; } }
        /** 遊戲幀率：0 自動 */
        @JavascriptInterface public void fps(final int n) { runOnUiThread(new Runnable() { public void run() { if (n < 0 || n > 240 || n == fpsWant) return; fpsWant = n; getPreferences(MODE_PRIVATE).edit().putInt("fps", n).apply(); fastDisplay(); } }); }
        @JavascriptInterface public void keepOn(final int on) { runOnUiThread(new Runnable() { public void run() { try { if (on == 1) getWindow().addFlags(android.view.WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); else getWindow().clearFlags(android.view.WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); } catch (Throwable t) { } } }); }
        /* 開 App 時帶進來的邀請連結，讀一次就清掉 */
        @JavascriptInterface public synchronized String link() { String l = link; link = ""; return l; }
        /* 文字直接傳到指定的 App（LINE）；沒裝就讓使用者自己選 */
        @JavascriptInterface public String shareTo(final String text, final String pkg) { final String[] res = {"app"}; final java.util.concurrent.CountDownLatch done = new java.util.concurrent.CountDownLatch(1); runOnUiThread(new Runnable() { public void run() { Intent i = new Intent(Intent.ACTION_SEND); i.setType("text/plain"); i.putExtra(Intent.EXTRA_TEXT, text); try { Intent j = new Intent(i); j.setPackage(pkg); startActivity(j); } catch (Throwable t) { res[0] = "chooser"; try { startActivity(Intent.createChooser(i, "分享")); } catch (Throwable x) { res[0] = "fail"; } } done.countDown(); } }); try { done.await(3, java.util.concurrent.TimeUnit.SECONDS); } catch (InterruptedException e) { } return res[0]; }
        @JavascriptInterface public void share(final String text) { runOnUiThread(new Runnable() { public void run() { try { Intent i = new Intent(Intent.ACTION_SEND); i.setType("text/plain"); i.putExtra(Intent.EXTRA_TEXT, text); startActivity(Intent.createChooser(i, "分享")); } catch (Throwable t) { } } }); }
        @JavascriptInterface public boolean shareImg(final String b64, final String name, final String text, final boolean share) {
            try { byte[] data = Base64.decode(b64, Base64.DEFAULT); Uri uri;
                if (Build.VERSION.SDK_INT >= 29) { ContentValues cv = new ContentValues(); cv.put(MediaStore.Images.Media.DISPLAY_NAME, name); cv.put(MediaStore.Images.Media.MIME_TYPE, "image/png"); cv.put(MediaStore.Images.Media.RELATIVE_PATH, "Pictures/" + getString(R.string.app_name));
                    uri = getContentResolver().insert(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, cv); if (uri == null) return false; OutputStream os = getContentResolver().openOutputStream(uri); os.write(data); os.close(); }
                else { File f = new File(ShareFiles.dir(MainActivity.this), name); FileOutputStream o = new FileOutputStream(f); o.write(data); o.close(); uri = ShareFiles.uri(MainActivity.this, f); }
                if (share) { final Uri fu = uri; runOnUiThread(new Runnable() { public void run() { try { Intent i = new Intent(Intent.ACTION_SEND); i.setType("image/png"); i.putExtra(Intent.EXTRA_STREAM, fu); if (text != null && !text.isEmpty()) i.putExtra(Intent.EXTRA_TEXT, text); i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION); startActivity(Intent.createChooser(i, "分享")); } catch (Throwable t) { } } }); }
                return true; } catch (Throwable t) { return false; } }
        @JavascriptInterface public void copy(String t) { ClipboardManager cm = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE); if (cm != null) cm.setPrimaryClip(ClipData.newPlainText("text", t)); }
        @JavascriptInterface public String paste() { try { ClipboardManager cm = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE); if (cm == null || !cm.hasPrimaryClip()) return ""; CharSequence t = cm.getPrimaryClip().getItemAt(0).coerceToText(MainActivity.this); return t == null ? "" : t.toString(); } catch (Exception e) { return ""; } }
        @JavascriptInterface public void setBars(final String color, final boolean light) { runOnUiThread(new Runnable() { public void run() { try { int c = Color.parseColor(color); getWindow().setStatusBarColor(c); getWindow().setNavigationBarColor(c); web.setBackgroundColor(c); if (root != null) root.setBackgroundColor(c); setBarsLight(light); } catch (Exception e) { } } }); }
        @JavascriptInterface public synchronized boolean saveBegin(String name, String mime) {
            try { if (saveOut != null) { try { saveOut.close(); } catch (Exception e) { } saveOut = null; } saveName = name;
                if (Build.VERSION.SDK_INT >= 29) { ContentValues cv = new ContentValues(); cv.put(MediaStore.MediaColumns.DISPLAY_NAME, name); cv.put(MediaStore.MediaColumns.MIME_TYPE, mime); cv.put(MediaStore.MediaColumns.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS); cv.put(MediaStore.MediaColumns.IS_PENDING, 1);
                    saveUri = getContentResolver().insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, cv); if (saveUri == null) return false; saveOut = getContentResolver().openOutputStream(saveUri); }
                else { File dir = getExternalFilesDir(Environment.DIRECTORY_DOWNLOADS); if (dir == null) return false; dir.mkdirs(); File f = new File(dir, name); saveUri = null; saveName = f.getAbsolutePath(); saveOut = new FileOutputStream(f); }
                return saveOut != null; } catch (Exception e) { return false; } }
        @JavascriptInterface public synchronized boolean saveChunk(String b64) { try { if (saveOut == null) return false; saveOut.write(Base64.decode(b64, Base64.DEFAULT)); return true; } catch (Exception e) { return false; } }
        @JavascriptInterface public synchronized String saveEnd() { try { if (saveOut == null) return ""; saveOut.flush(); saveOut.close(); saveOut = null;
            if (saveUri != null && Build.VERSION.SDK_INT >= 29) { ContentValues cv = new ContentValues(); cv.put(MediaStore.MediaColumns.IS_PENDING, 0); getContentResolver().update(saveUri, cv, null, null); } return saveName; } catch (Exception e) { return ""; } }
    }
}
