package com.ian.boarddojo;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;

/** 重新開機、更新 App 之後把背景通知接回去；系統鬧鐘也從這裡叫醒 */
public class NtfBoot extends BroadcastReceiver {
    @Override public void onReceive(Context c, Intent i) { String a = i == null ? null : i.getAction(); if (a == null) return; final Context x = c.getApplicationContext();
        if (a.startsWith("ntf.")) { final PendingResult p = goAsync(); Runnable d = new Runnable() { public void run() { try { p.finish(); } catch (Throwable t) { } } }; if (a.equals("ntf.test")) NtfService.testGo(x, d); else NtfService.tick(x, d); return; }
        if (Intent.ACTION_BOOT_COMPLETED.equals(a) || Intent.ACTION_MY_PACKAGE_REPLACED.equals(a)) NtfService.start(x); }
}
