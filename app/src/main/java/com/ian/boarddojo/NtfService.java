package com.ian.boarddojo;

import android.app.AlarmManager;
import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.app.Service;
import android.app.job.JobInfo;
import android.app.job.JobScheduler;
import android.content.BroadcastReceiver;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.IntentFilter;
import android.content.SharedPreferences;
import android.net.ConnectivityManager;
import android.net.Network;
import android.os.Build;
import android.os.IBinder;
import android.os.PowerManager;
import android.os.SystemClock;
import android.util.Base64;

import org.json.JSONArray;
import org.json.JSONObject;

import java.util.List;

/** App 沒開著的時候，留一條省電的連線等好友訊息；使用者自己在「通知」裡開啟。
 *  螢幕關掉後手機會睡著，所以：用系統鬧鐘每 4 分鐘叫醒檢查連線、收到資料時先拿住喚醒鎖、螢幕一亮就再確認一次；被系統關掉就由鬧鐘和排程工作接回來 */
public class NtfService extends Service {
    static final String[][] CH = {{"dm", "好友訊息"}, {"inv", "邀我一起玩"}, {"on", "好友上線"}, {"re", "有人回答我的文章"}, {"at", "有人回覆我的留言"}, {"jo", "我留言過的文章"}, {"fr", "好友邀請"}, {"day", "好友紀念日"}};
    static volatile NtfService live; volatile boolean up; NtfCore core; String cur; Thread th; ConnectivityManager.NetworkCallback nc; long lastNet; BroadcastReceiver scr; static PowerManager.WakeLock wl;
    static SharedPreferences sp(Context c) { return c.getSharedPreferences("ntf", Context.MODE_PRIVATE); }
    static boolean allowed(Context c) { return Build.VERSION.SDK_INT < 33 || c.checkSelfPermission("android.permission.POST_NOTIFICATIONS") == android.content.pm.PackageManager.PERMISSION_GRANTED; }
    static boolean free(Context c) { try { return ((PowerManager) c.getSystemService(Context.POWER_SERVICE)).isIgnoringBatteryOptimizations(c.getPackageName()); } catch (Throwable t) { return true; } }
    static boolean on(Context c) { try { return new JSONObject(sp(c).getString("cfg", "{}")).optInt("on") == 1 && allowed(c); } catch (Exception e) { return false; } }
    /** 網頁設定改了就呼叫：存起來，照新設定開或關 */
    static void apply(Context c, String cfg) { String old = sp(c).getString("cfg", ""); sp(c).edit().putString("cfg", cfg).apply(); if (live != null && old.equals(cfg) && on(c)) return; start(c); }
    /** 回傳有沒有成功開起來（在背景時系統可能不准） */
    static boolean start(Context c) { boolean on = on(c); Intent i = new Intent(c, NtfService.class); job(c, on); if (!on) { sp(c).edit().putLong("off", System.currentTimeMillis()).apply(); alarm(c, 0); try { c.stopService(i); } catch (Throwable t) { } return true; } alarm(c, 60000); try { c.startForegroundService(i); return true; } catch (Throwable t) { return false; } }

    /* ---------- 不讓手機睡過頭 ---------- */
    static synchronized void awake(Context c, long ms) { try { if (wl == null) { wl = ((PowerManager) c.getSystemService(Context.POWER_SERVICE)).newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "bdojo:ntf"); wl.setReferenceCounted(false); } wl.acquire(ms); } catch (Throwable t) { } }
    static PendingIntent tickPi(Context c, String a) { return PendingIntent.getBroadcast(c, a.hashCode(), new Intent(c, NtfBoot.class).setAction(a), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE); }
    static void at(Context c, String a, long ms) { try { AlarmManager m = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE); PendingIntent p = tickPi(c, a); if (ms <= 0) { m.cancel(p); return; } long t = SystemClock.elapsedRealtime() + ms; try { if (Build.VERSION.SDK_INT < 31 || m.canScheduleExactAlarms()) { m.setExactAndAllowWhileIdle(AlarmManager.ELAPSED_REALTIME_WAKEUP, t, p); return; } } catch (Throwable e) { } m.setAndAllowWhileIdle(AlarmManager.ELAPSED_REALTIME_WAKEUP, t, p); } catch (Throwable t) { } }
    static void alarm(Context c, long ms) { at(c, "ntf.tick", ms); }
    static void job(Context c, boolean on) { try { JobScheduler j = (JobScheduler) c.getSystemService(Context.JOB_SCHEDULER_SERVICE); if (!on) { j.cancel(7002); return; } for (JobInfo i : j.getAllPendingJobs()) if (i.getId() == 7002) return; j.schedule(new JobInfo.Builder(7002, new ComponentName(c, NtfJob.class)).setPeriodic(900000).setPersisted(true).setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY).build()); } catch (Throwable t) { } }
    /** 鬧鐘或排程工作叫醒：連線還在就檢查心跳；服務不見了就重開，系統不准重開就先連上去看一眼有沒有寄放的訊息。做完呼叫 done */
    static void tick(final Context c, final Runnable done) { if (!on(c)) { alarm(c, 0); done.run(); return; } awake(c, 26000); final NtfService s = live; alarm(c, 240000); new Thread("ntf-tick") { @Override public void run() { try { if (s != null && s.core != null) s.core.beat(); else if (!NtfService.start(c)) { NtfCore k = new NtfCore(sp(c).getString("cfg", "{}"), sink(c, null)); Thread t = new Thread(k); t.setDaemon(true); t.start(); Thread.sleep(8500); k.stop(); } } catch (Throwable t) { } done.run(); } }.start(); }

    /** 頻道建立後震動和圖示數字就改不了，所以 v3.28 換新的代號：好友類的都震三下；常駐的那一則不算在圖示數字裡 */
    static final String V = "3", SVC = "svc3"; static final long[] VIB = {0, 260, 170, 260, 170, 260};
    static void channels(Context c) { NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE); for (String[] k : CH) { NotificationChannel n = new NotificationChannel(k[0] + V, k[1], NotificationManager.IMPORTANCE_HIGH); n.enableVibration(true); n.setVibrationPattern(VIB); n.setShowBadge(true); n.setLockscreenVisibility(Notification.VISIBILITY_PUBLIC); m.createNotificationChannel(n); } NotificationChannel s = new NotificationChannel(SVC, "背景接收", NotificationManager.IMPORTANCE_MIN); s.setShowBadge(false); s.enableVibration(false); s.setSound(null, null); m.createNotificationChannel(s); }
    /** 舊的頻道收掉（正在用的刪不掉，下次再刪） */
    static void old(Context c) { NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE); for (String[] k : CH) try { m.deleteNotificationChannel(k[0]); } catch (Throwable t) { } try { m.deleteNotificationChannel("svc"); } catch (Throwable t) { } }
    static PendingIntent tap(Context c, String cat, String u, String x) { Intent i = new Intent(c, MainActivity.class).setAction("ntf." + cat + "." + u + "." + x).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_SINGLE_TOP).putExtra("ntc", cat).putExtra("ntu", u).putExtra("ntx", x); return PendingIntent.getActivity(c, (cat + u + x).hashCode(), i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE); }
    static int show(Context c, String cat, String u, String x, String title, String text) { return show(c, cat, u, x, title, text, 0); }
    /** 同一個人連續傳的：合在同一則裡一行一行列出來，不會只剩最後一句；每次換一個代號再收掉舊的，才會重新跳出橫幅和震動 */
    static final java.util.HashMap<String, java.util.ArrayList<String>> BOX = new java.util.HashMap<String, java.util.ArrayList<String>>(); static final java.util.HashMap<String, Integer> NID = new java.util.HashMap<String, Integer>();
    static synchronized int show(Context c, String cat, String u, String x, String title, String text, long when) { if (!allowed(c)) return 0; channels(c); String key = cat + u + x; java.util.ArrayList<String> L = BOX.get(key); if (L == null) BOX.put(key, L = new java.util.ArrayList<String>()); if ("test".equals(x)) L.clear(); L.add(text); int n = L.size(); Notification.Builder b = new Notification.Builder(c, cat + V).setSmallIcon(R.drawable.ic_ntf).setColor(0xffa65f38).setContentTitle(n > 1 ? title + "（" + n + " 則）" : title).setContentText(text).setNumber(n).setAutoCancel(true).setContentIntent(tap(c, cat, u, x)).setCategory(Notification.CATEGORY_MESSAGE).setVisibility(Notification.VISIBILITY_PUBLIC).setShowWhen(true); if (n > 1) { Notification.InboxStyle s = new Notification.InboxStyle(); for (int i = Math.max(0, n - 6); i < n; i++) s.addLine(L.get(i)); b.setStyle(s); } else b.setStyle(new Notification.BigTextStyle().bigText(text)); if (when > 0) b.setWhen(when); NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE); int h = key.hashCode() & 0x7ffffffe; Integer o = NID.get(key); int id = o != null && o == h ? h + 1 : h; if (id == 7001) id = 7003; m.notify(id, b.build()); if (o != null && o != id) m.cancel(o); NID.put(key, id); return id; }
    static synchronized void clear(Context c) { BOX.clear(); NID.clear(); try { NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE); for (android.service.notification.StatusBarNotification s : m.getActiveNotifications()) if (s.getId() != 7001) m.cancel(s.getId()); } catch (Throwable t) { } }

    static NtfCore.Sink sink(final Context x, final NtfService s) { return new NtfCore.Sink() {
        public void show(String cat, String u, String y, String title, String text) { NtfCore k = s == null ? null : s.core; NtfService.show(x, cat, u, y, title, text, k == null || "test".equals(y) ? 0 : k.when); } public boolean front() { return MainActivity.fg; } public void raw(String tp, String r) { MainActivity a = MainActivity.cur; if (a != null) a.js("window.onNtfRaw&&onNtfRaw(" + JSONObject.quote(tp) + "," + JSONObject.quote(r) + ")"); } public void wake() { awake(x, 8000); }
        public String load() { return sp(x).getString("st", "{}"); } public void save(String v) { sp(x).edit().putString("st", v).apply(); } public void state(boolean up) { if (s != null) { s.up = up; NtfCore k = s.core; android.util.Log.i("bdntf", k == null ? String.valueOf(up) : k.info()); } }
        public String b64d(String v, List<byte[]> o) { o.add(Base64.decode(v, v.indexOf('-') >= 0 || v.indexOf('_') >= 0 ? Base64.URL_SAFE : Base64.DEFAULT)); return ""; } }; }
    static boolean exact(Context c) { try { return Build.VERSION.SDK_INT < 31 || ((AlarmManager) c.getSystemService(Context.ALARM_SERVICE)).canScheduleExactAlarms(); } catch (Throwable t) { return false; } }
    /** 哪幾類被手機關掉了 */
    static JSONArray off(Context c) { JSONArray off = new JSONArray(); try { NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE); if (!m.areNotificationsEnabled()) off.put("all"); else for (String[] k : CH) { NotificationChannel n = m.getNotificationChannel(k[0] + V); if (n != null && n.getImportance() < NotificationManager.IMPORTANCE_DEFAULT) off.put(k[1]); } } catch (Throwable t) { } return off; }
    /** 勿擾模式、靜音：會讓通知不響不震 */
    static String quiet(Context c) { try { int f = ((NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE)).getCurrentInterruptionFilter(); if (f > NotificationManager.INTERRUPTION_FILTER_ALL) return "dnd"; if (((android.media.AudioManager) c.getSystemService(Context.AUDIO_SERVICE)).getRingerMode() == android.media.AudioManager.RINGER_MODE_SILENT) return "silent"; } catch (Throwable t) { } return ""; }
    /** 服務被手機停掉過的空檔（最近 24 小時）：有幾次、一共幾分鐘 */
    static void gap(Context c) { try { long now = System.currentTimeMillis(), a = new JSONObject(sp(c).getString("st", "{}")).optLong("a"), z = sp(c).getLong("off", 0); if (a <= 0 || now - a < 420000 || z > a) return; JSONArray L = new JSONArray(sp(c).getString("gap", "[]")), o = new JSONArray(); for (int i = 0; i < L.length(); i++) if (now - L.getJSONArray(i).getLong(1) < 86400000L) o.put(L.getJSONArray(i)); o.put(new JSONArray().put(a).put(now)); sp(c).edit().putString("gap", o.toString()).apply(); } catch (Throwable t) { } }
    /** 給設定畫面看的狀態：有沒有在跑、連上沒、多久前確認過、哪些權限還沒開 */
    static String status(Context c) { try { JSONObject o = new JSONObject(); NtfService s = live; o.put("run", s != null).put("up", s != null && s.up).put("ago", s == null || s.core == null || s.core.last() == 0 ? -1 : (System.currentTimeMillis() - s.core.last()) / 1000).put("perm", allowed(c)).put("free", free(c)).put("exact", exact(c)).put("quiet", quiet(c)).put("maker", Build.MANUFACTURER).put("off", off(c)); long now = System.currentTimeMillis(), m = 0; int n = 0; JSONArray G = new JSONArray(sp(c).getString("gap", "[]")); for (int i = 0; i < G.length(); i++) { JSONArray g = G.getJSONArray(i); if (now - g.getLong(1) < 86400000L) { n++; m += g.getLong(1) - g.getLong(0); } } return o.put("gn", n).put("gm", m / 60000).toString(); } catch (Throwable t) { return "{}"; } }

    /* ---------- 測試 ---------- */
    static void tell(JSONObject o) { MainActivity a = MainActivity.cur; if (a != null) a.js("window.onNtfTest&&onNtfTest(" + o + ")"); }
    static void nap(long ms) { try { Thread.sleep(ms); } catch (InterruptedException e) { } }
    /** 馬上測：先直接跳一則（確認手機准不准跳），再送一包到中繼站繞回來（確認收不收得到）。每一步的結果都告訴畫面 */
    static void testNow(final Context c, final String tp, final String r) { awake(c, 30000); new Thread("ntf-now") { @Override public void run() { try {
            JSONObject o = new JSONObject().put("s", "pop"); int id = show(c, "dm", "", "test", "通知測試", "看得到這一則，手機就准許跳出通知"); boolean seen = false; for (int i = 0; i < 12 && id != 0 && !seen; i++) { nap(120); for (android.service.notification.StatusBarNotification n : ((NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE)).getActiveNotifications()) if (n.getId() == id) seen = true; }
            tell(o.put("ok", seen).put("off", off(c)).put("perm", allowed(c)).put("quiet", quiet(c)));
            if (live == null) NtfService.start(c); boolean ok = false; long t0 = System.currentTimeMillis(), ms = -1; String err = ""; while (!ok && System.currentTimeMillis() - t0 < 14000) { NtfService s = live; if (s != null && s.core != null && s.core.up()) { long a = System.currentTimeMillis(); s.core.quiet = true; if (s.core.pub(tp, r)) { for (int j = 0; j < 40 && s.core.tt > 0; j++) nap(100); if (s.core.tt == 0) { ok = true; ms = System.currentTimeMillis() - a; } else { s.core.tt = 0; s.core.kick(); } } s.core.quiet = false; } if (!ok) nap(400); if (s != null && s.core != null) err = s.core.info(); }
            tell(new JSONObject().put("s", "net").put("ok", ok).put("ms", ms).put("run", live != null).put("err", ok ? "" : err)); } catch (Throwable t) { try { tell(new JSONObject().put("s", "net").put("ok", false).put("err", String.valueOf(t))); } catch (Throwable e) { } } } }.start(); }
    /** 關螢幕、滑掉後的測試：十五秒後從中繼站繞一圈回來。服務自己拿著喚醒鎖等；萬一這段時間被手機關掉，鬧鐘會在第二十秒接手 */
    static void test(final Context c, String tp, String r) { sp(c).edit().putString("tt", tp + "\n" + r).apply(); at(c, "ntf.test", 20000); awake(c, 45000); if (live == null) start(c); new Thread("ntf-wait") { @Override public void run() { nap(15000); testGo(c, new Runnable() { public void run() { } }); } }.start(); }
    static void testGo(final Context c, final Runnable done) { awake(c, 30000); final String q; synchronized (NtfService.class) { q = sp(c).getString("tt", ""); sp(c).edit().remove("tt").commit(); } if (q.isEmpty()) { done.run(); return; } at(c, "ntf.test", 0); new Thread("ntf-test") { @Override public void run() { try { String[] p = q.split("\n", 2); boolean ok = false; for (int i = 0; i < 40 && !ok; i++) { NtfService s = live; if (s == null && i == 0) NtfService.start(c); if (s != null && s.core != null) { ok = s.core.pub(p[0], p[1]); if (ok) { for (int j = 0; j < 24 && s.core.tt > 0; j++) Thread.sleep(250); if (s.core.tt > 0) { s.core.kick(); ok = false; } } } if (!ok) Thread.sleep(500); } if (!ok) NtfService.show(c, "dm", "", "test", "測試沒有成功", "連不上訊息中繼站，請檢查網路，或到通知設定看看還有哪些沒開"); } catch (Throwable t) { } done.run(); } }.start(); }
    /** 畫面在背景時先收到的訊息：交給這裡判斷要不要跳（同一則只會跳一次） */
    static void feed(final Context c, final String tp, final String r) { final NtfService s = live; if (s == null || s.core == null) { if (on(c)) start(c); return; } awake(c, 6000); new Thread("ntf-feed") { @Override public void run() { try { s.core.take(tp, r, false, 0); } catch (Throwable t) { } } }.start(); }

    @Override public IBinder onBind(Intent i) { return null; }
    @Override public int onStartCommand(Intent i, int f, int id) {
        channels(this); Notification n = new Notification.Builder(this, SVC).setSmallIcon(R.drawable.ic_ntf).setColor(0xffa65f38).setContentTitle("等候好友訊息").setOngoing(true).setShowWhen(false).setNumber(0).setBadgeIconType(Notification.BADGE_ICON_NONE).setContentIntent(tap(this, "app", "", "")).build();
        try { if (Build.VERSION.SDK_INT >= 34) startForeground(7001, n, android.content.pm.ServiceInfo.FOREGROUND_SERVICE_TYPE_REMOTE_MESSAGING); else startForeground(7001, n); } catch (Throwable t) { stopSelf(); return START_NOT_STICKY; }
        String c = sp(this).getString("cfg", "{}"); try { if (new JSONObject(c).optInt("on") != 1) { stopSelf(); return START_NOT_STICKY; } } catch (Exception e) { stopSelf(); return START_NOT_STICKY; }
        old(this); awake(this, 15000); /* 設定沒變就不用重連，確認一下還活著就好 */ if (core != null && th != null && th.isAlive() && c.equals(cur)) { alarm(this, 240000); tick(this, new Runnable() { public void run() { } }); return START_STICKY; } cur = c; if (core != null) core.stop(); else gap(this); live = this; core = new NtfCore(c, sink(this, this)); th = new Thread(core, "ntf"); th.setDaemon(true); th.start(); alarm(this, 240000); job(this, true); android.util.Log.i("bdntf", "start");
        if (nc == null) try { nc = new ConnectivityManager.NetworkCallback() { @Override public void onAvailable(Network w) { long t = System.currentTimeMillis(); if (lastNet > 0 && t - lastNet > 3000 && core != null) { awake(NtfService.this, 12000); core.kick(); } lastNet = t; } }; ((ConnectivityManager) getSystemService(CONNECTIVITY_SERVICE)).registerDefaultNetworkCallback(nc); } catch (Throwable t) { nc = null; }
        if (scr == null) try { scr = new BroadcastReceiver() { @Override public void onReceive(Context x, Intent j) { NtfCore k = core; if (k != null && System.currentTimeMillis() - k.last() > 20000) tick(x, new Runnable() { public void run() { } }); } }; IntentFilter q = new IntentFilter(Intent.ACTION_SCREEN_ON); q.addAction(Intent.ACTION_USER_PRESENT); registerReceiver(scr, q); } catch (Throwable t) { scr = null; }
        return START_STICKY;
    }
    /* 從最近使用的 App 滑掉：有些手機會把服務一起關掉，三秒後由鬧鐘確認還在不在 */
    @Override public void onTaskRemoved(Intent i) { if (on(this)) alarm(this, 3000); super.onTaskRemoved(i); }
    @Override public void onDestroy() { if (live == this) live = null; if (core != null) { core.keep(); core.stop(); } if (th != null) th.interrupt(); if (nc != null) try { ((ConnectivityManager) getSystemService(CONNECTIVITY_SERVICE)).unregisterNetworkCallback(nc); } catch (Throwable t) { } if (scr != null) try { unregisterReceiver(scr); } catch (Throwable t) { } if (on(this)) alarm(this, 5000); super.onDestroy(); }
}
