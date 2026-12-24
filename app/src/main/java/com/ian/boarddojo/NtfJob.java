package com.ian.boarddojo;

import android.app.job.JobParameters;
import android.app.job.JobService;

/** 每 15 分鐘的保險：服務被手機關掉時把它接回來，接不回來就先看一眼有沒有寄放的訊息 */
public class NtfJob extends JobService {
    @Override public boolean onStartJob(final JobParameters p) { NtfService.tick(getApplicationContext(), new Runnable() { public void run() { try { jobFinished(p, false); } catch (Throwable t) { } } }); return true; }
    @Override public boolean onStopJob(JobParameters p) { return true; }
}
