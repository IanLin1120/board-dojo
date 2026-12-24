package com.ian.boarddojo;

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.app.Service;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.net.ConnectivityManager;
import android.net.Network;
import android.os.Build;
import android.os.IBinder;
import android.util.Base64;

import org.json.JSONObject;

import java.util.List;

/** App 沒開著的時候，留一條省電的連線等好友訊息；使用者自己在「通知」裡開啟 */
public class NtfService extends Service {
    static final String[][] CH = {{"dm", "好友訊息"}, {"inv", "邀我一起玩"}, {"on", "好友上線"}, {"re", "有人回答我的文章"}, {"at", "有人回覆我的留言"}, {"jo", "我留言過的文章"}, {"fr", "好友邀請"}, {"day", "好友紀念日"}};
    NtfCore core; Thread th; ConnectivityManager.NetworkCallback nc; long lastNet;
    static SharedPreferences sp(Context c) { return c.getSharedPreferences("ntf", Context.MODE_PRIVATE); }
    static boolean allowed(Context c) { return Build.VERSION.SDK_INT < 33 || c.checkSelfPermission("android.permission.POST_NOTIFICATIONS") == android.content.pm.PackageManager.PERMISSION_GRANTED; }
    /** 網頁設定改了就呼叫：存起來，照新設定開或關 */
    static void apply(Context c, String cfg) { sp(c).edit().putString("cfg", cfg).apply(); start(c); }
    static void start(Context c) { boolean on = false; try { on = new JSONObject(sp(c).getString("cfg", "{}")).optInt("on") == 1 && allowed(c); } catch (Exception e) { } Intent i = new Intent(c, NtfService.class); try { if (on) c.startForegroundService(i); else c.stopService(i); } catch (Throwable t) { } }

    static void channels(Context c) { NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE); for (String[] k : CH) { NotificationChannel n = new NotificationChannel(k[0], k[1], "on".equals(k[0]) ? NotificationManager.IMPORTANCE_DEFAULT : NotificationManager.IMPORTANCE_HIGH); n.enableVibration(true); m.createNotificationChannel(n); } NotificationChannel s = new NotificationChannel("svc", "背景接收", NotificationManager.IMPORTANCE_MIN); s.setShowBadge(false); m.createNotificationChannel(s); }
    static PendingIntent tap(Context c, String cat, String u, String x) { Intent i = new Intent(c, MainActivity.class).setAction("ntf." + cat + "." + u + "." + x).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_SINGLE_TOP).putExtra("ntc", cat).putExtra("ntu", u).putExtra("ntx", x); return PendingIntent.getActivity(c, (cat + u + x).hashCode(), i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE); }
    static void show(Context c, String cat, String u, String x, String title, String text) { if (!allowed(c)) return; channels(c); Notification n = new Notification.Builder(c, cat).setSmallIcon(R.drawable.ic_ntf).setColor(0xffa65f38).setContentTitle(title).setContentText(text).setStyle(new Notification.BigTextStyle().bigText(text)).setAutoCancel(true).setContentIntent(tap(c, cat, u, x)).setCategory(Notification.CATEGORY_MESSAGE).build(); ((NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE)).notify((cat + u + x).hashCode(), n); }
    static void clear(Context c) { try { NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE); for (android.service.notification.StatusBarNotification s : m.getActiveNotifications()) if (s.getId() != 7001) m.cancel(s.getId()); } catch (Throwable t) { } }

    @Override public IBinder onBind(Intent i) { return null; }
    @Override public int onStartCommand(Intent i, int f, int id) {
        channels(this); Notification n = new Notification.Builder(this, "svc").setSmallIcon(R.drawable.ic_ntf).setColor(0xffa65f38).setContentTitle("等候好友訊息").setOngoing(true).setShowWhen(false).setContentIntent(tap(this, "app", "", "")).build();
        try { if (Build.VERSION.SDK_INT >= 34) startForeground(7001, n, android.content.pm.ServiceInfo.FOREGROUND_SERVICE_TYPE_REMOTE_MESSAGING); else startForeground(7001, n); } catch (Throwable t) { stopSelf(); return START_NOT_STICKY; }
        String c = sp(this).getString("cfg", "{}"); try { if (new JSONObject(c).optInt("on") != 1) { stopSelf(); return START_NOT_STICKY; } } catch (Exception e) { stopSelf(); return START_NOT_STICKY; }
        if (core != null) core.stop(); final Context x = this;
        core = new NtfCore(c, new NtfCore.Sink() {
            public void show(String cat, String u, String y, String title, String text) { NtfService.show(x, cat, u, y, title, text); } public boolean front() { return MainActivity.fg; }
            public String load() { return sp(x).getString("st", "{}"); } public void save(String s) { sp(x).edit().putString("st", s).apply(); } public void state(boolean up) { }
            public String b64d(String s, List<byte[]> o) { o.add(Base64.decode(s, s.indexOf('-') >= 0 || s.indexOf('_') >= 0 ? Base64.URL_SAFE : Base64.DEFAULT)); return ""; } });
        th = new Thread(core, "ntf"); th.setDaemon(true); th.start();
        if (nc == null) try { nc = new ConnectivityManager.NetworkCallback() { @Override public void onAvailable(Network w) { long t = System.currentTimeMillis(); if (lastNet > 0 && t - lastNet > 3000 && core != null) { core.kick(); if (th != null) th.interrupt(); } lastNet = t; } }; ((ConnectivityManager) getSystemService(CONNECTIVITY_SERVICE)).registerDefaultNetworkCallback(nc); } catch (Throwable t) { nc = null; }
        return START_STICKY;
    }
    @Override public void onDestroy() { if (core != null) core.stop(); if (th != null) th.interrupt(); if (nc != null) try { ((ConnectivityManager) getSystemService(CONNECTIVITY_SERVICE)).unregisterNetworkCallback(nc); } catch (Throwable t) { } super.onDestroy(); }
}
