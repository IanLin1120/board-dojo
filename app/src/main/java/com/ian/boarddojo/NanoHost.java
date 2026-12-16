package com.ian.boarddojo;

import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.util.Base64;
import com.google.common.util.concurrent.ListenableFuture;
import com.google.mlkit.genai.common.DownloadCallback;
import com.google.mlkit.genai.common.GenAiException;
import com.google.mlkit.genai.prompt.Candidate;
import com.google.mlkit.genai.prompt.GenerateContentRequest;
import com.google.mlkit.genai.prompt.GenerateContentResponse;
import com.google.mlkit.genai.prompt.Generation;
import com.google.mlkit.genai.prompt.ImagePart;
import com.google.mlkit.genai.prompt.TextPart;
import com.google.mlkit.genai.prompt.java.GenerativeModelFutures;
import java.util.List;
import java.util.concurrent.Executor;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import org.json.JSONObject;

/** 手機裡的離線 Gemini（Gemini Nano，由系統的 AICore 提供，經 ML Kit GenAI Prompt API 呼叫）。模型由系統下載與保管，問答都在手機上完成 */
public class NanoHost {
    public interface Sink { void on(String json); }
    private final Sink out; private GenerativeModelFutures m; private long total; private volatile boolean loading;
    private final ExecutorService ex = Executors.newSingleThreadExecutor();
    public NanoHost(Sink s) { out = s; }

    /** 系統有時候下載了卻不回報進度：下載期間每 3 秒送一次「手機總接收流量」給畫面估算，每 9 秒直接問系統模型好了沒，不只靠回呼 */
    private void watch() { new Thread(new Runnable() { public void run() { int n = 0; long idle = 0; while (loading) { try { Thread.sleep(3000); } catch (InterruptedException e) { return; } if (!loading) return; emit("hb", "rx", android.net.TrafficStats.getTotalRxBytes()); if (++n % 3 != 0) continue;
        try { int s = model().checkStatus().get(8, java.util.concurrent.TimeUnit.SECONDS); if (!loading) return; if (s == 3) { loading = false; drop(); emit("dl", "ok", 1); return; } if (s == 1) { if (idle == 0) idle = System.currentTimeMillis(); else if (System.currentTimeMillis() - idle > 60000) { loading = false; emit("dl", "e", "系統沒有開始下載，請接上 Wi-Fi 和充電器再試一次"); return; } } else idle = 0; } catch (Throwable e) { } } } }, "nano-watch").start(); }
    /** 下載完成後要換一個新的連線，舊的連線有時候會一直停在「下載中」 */
    private synchronized void drop() { GenerativeModelFutures o = m; m = null; try { if (o != null) o.getGenerativeModel().close(); } catch (Throwable e) { } }
    public void reset() { if (!loading) drop(); }
    private synchronized GenerativeModelFutures model() { if (m == null) m = GenerativeModelFutures.from(Generation.INSTANCE.getClient()); return m; }
    private void emit(String t, Object... kv) { try { JSONObject o = new JSONObject(); o.put("t", t); for (int i = 0; i + 1 < kv.length; i += 2) o.put((String) kv[i], kv[i + 1]); out.on(o.toString()); } catch (Throwable e) { } }
    private static String msg(Throwable e) { while (e.getCause() != null && !(e instanceof GenAiException)) e = e.getCause(); String s = e.getMessage(); return (e instanceof GenAiException ? "[" + ((GenAiException) e).getErrorCode() + "] " : "") + (s == null ? e.getClass().getSimpleName() : s); }

    /** 0 不支援、1 可下載、2 下載中、3 可以用；-1 查詢失敗 */
    public void status() { ex.execute(new Runnable() { public void run() { try { final ListenableFuture<Integer> f = model().checkStatus(); int s = f.get(20, java.util.concurrent.TimeUnit.SECONDS); String n = ""; if (s == 3) try { n = model().getBaseModelName().get(8, java.util.concurrent.TimeUnit.SECONDS); } catch (Throwable e) { } emit("st", "s", s, "n", n == null ? "" : n); } catch (Throwable e) { emit("st", "s", -1, "e", msg(e)); } } }); }

    public void download() { if (loading) return; loading = true; emit("hb", "rx", android.net.TrafficStats.getTotalRxBytes()); watch(); ex.execute(new Runnable() { public void run() { try { model().download(new DownloadCallback() {
        @Override public void onDownloadStarted(long n) { total = n; emit("dl", "d", 0, "n", n); }
        @Override public void onDownloadProgress(long d) { emit("dl", "d", d, "n", total); }
        @Override public void onDownloadCompleted() { if (!loading) return; loading = false; drop(); emit("dl", "ok", 1); }
        @Override public void onDownloadFailed(GenAiException e) { if (!loading) return; loading = false; emit("dl", "e", msg(e)); } }); } catch (Throwable e) { loading = false; emit("dl", "e", msg(e)); } } }); }

    public void ask(final String id, final String prompt, final String b64, final float temp, final int sec) { ex.execute(new Runnable() { public void run() { Bitmap bm = null; try {
        TextPart t = new TextPart(prompt); GenerateContentRequest.Builder b;
        if (b64 != null && b64.length() > 0) { byte[] d = Base64.decode(b64, Base64.DEFAULT); bm = BitmapFactory.decodeByteArray(d, 0, d.length); if (bm == null) throw new Exception("圖片讀不出來"); b = new GenerateContentRequest.Builder(new ImagePart(bm), t); } else b = new GenerateContentRequest.Builder(t);
        b.setTemperature(temp); GenerateContentResponse r = model().generateContent(b.build()).get(sec, java.util.concurrent.TimeUnit.SECONDS);
        List<Candidate> L = r.getCandidates(); String s = L.isEmpty() ? "" : L.get(0).getText(); emit("re", "id", id, "x", s == null ? "" : s); } catch (Throwable e) { emit("re", "id", id, "e", msg(e)); } } }); }

    public void close() { loading = false; try { if (m != null) m.getGenerativeModel().close(); } catch (Throwable e) { } m = null; ex.shutdown(); }
}
