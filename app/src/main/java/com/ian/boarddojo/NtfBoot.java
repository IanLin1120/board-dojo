package com.ian.boarddojo;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;

/** 重新開機、更新 App 之後，把背景通知接回去 */
public class NtfBoot extends BroadcastReceiver {
    @Override public void onReceive(Context c, Intent i) { String a = i == null ? null : i.getAction(); if (Intent.ACTION_BOOT_COMPLETED.equals(a) || Intent.ACTION_MY_PACKAGE_REPLACED.equals(a)) NtfService.start(c); }
}
