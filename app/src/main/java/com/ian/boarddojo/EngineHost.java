package com.ian.boarddojo;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.security.MessageDigest;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/** 外部棋類引擎：啟動行程、收發文字指令、下載神經網路檔。只用標準 Java，方便在電腦上測試 */
class EngineHost {
    interface Sink { void lines(String id, List<String> lines); void exit(String id, int code); void progress(String name, long done, long total, String err); }
    final File libs, data; final Sink sink; final Map<String, Proc> procs = new HashMap<String, Proc>(); final Map<String, boolean[]> dls = new HashMap<String, boolean[]>();
    EngineHost(File libs, File data, Sink sink) { this.libs = libs; this.data = data; this.sink = sink; data.mkdirs(); }

    static String safe(String n) { if (n == null || !n.matches("[A-Za-z0-9._-]{1,80}") || n.startsWith(".")) throw new IllegalArgumentException("檔名不合規則"); return n; }
    File file(String name) { return new File(data, safe(name)); }

    class Proc { final String id; final Process p; final OutputStream in; final ArrayList<String> buf = new ArrayList<String>(); volatile boolean dead, killed;
        Proc(String id, Process p) { this.id = id; this.p = p; this.in = p.getOutputStream(); }
        void run() {
            Thread r = new Thread(new Runnable() { public void run() {
                try { BufferedReader b = new BufferedReader(new InputStreamReader(p.getInputStream(), "UTF-8"), 65536); String l; while ((l = b.readLine()) != null) { synchronized (buf) { buf.add(l); buf.notifyAll(); } } } catch (IOException e) { }
                int c = -1; try { c = p.waitFor(); } catch (InterruptedException e) { } dead = true; synchronized (buf) { buf.notifyAll(); }
                try { Thread.sleep(60); } catch (InterruptedException e) { } synchronized (procs) { if (procs.get(id) == Proc.this) procs.remove(id); } if (!killed) sink.exit(id, c); } }, "eng-r-" + id); r.setDaemon(true); r.start();
            /* 合併輸出：引擎每秒可能吐上百行，累積 40ms 再一次送給畫面 */
            Thread w = new Thread(new Runnable() { public void run() { while (true) { ArrayList<String> o; synchronized (buf) { while (buf.isEmpty() && !dead) { try { buf.wait(); } catch (InterruptedException e) { return; } } if (buf.isEmpty()) return; }
                try { Thread.sleep(40); } catch (InterruptedException e) { return; } synchronized (buf) { o = new ArrayList<String>(buf); buf.clear(); } if (killed) return; /* 自己關掉的行程：剩下的輸出不要混進重新啟動的那一個 */ sink.lines(id, o); } } }, "eng-w-" + id); w.setDaemon(true); w.start(); }
        synchronized boolean send(String l) { try { in.write((l + "\n").getBytes("UTF-8")); in.flush(); return true; } catch (IOException e) { return false; } }
    }
    /** args 裡的 @名稱 會換成資料夾內檔案的完整路徑 */
    String start(String id, String lib, List<String> args) {
        stop(id); File exe = new File(libs, safe(lib)); if (!exe.exists()) return "這支手機沒有這個引擎（" + lib + "）";
        ArrayList<String> c = new ArrayList<String>(); c.add(exe.getAbsolutePath()); for (String a : args) c.add(a.startsWith("@") ? file(a.substring(1)).getAbsolutePath() : a);
        try { ProcessBuilder b = new ProcessBuilder(c); b.directory(data); b.redirectErrorStream(true); b.environment().put("HOME", data.getAbsolutePath()); b.environment().put("TMPDIR", data.getAbsolutePath());
            Proc p = new Proc(id, b.start()); synchronized (procs) { procs.put(id, p); } p.run(); return ""; } catch (Exception e) { return "引擎啟動失敗：" + e.getMessage(); }
    }
    boolean send(String id, String line) { Proc p; synchronized (procs) { p = procs.get(id); } return p != null && !p.dead && p.send(line); }
    void stop(String id) { Proc p; synchronized (procs) { p = procs.remove(id); } if (p != null) { p.killed = true; p.dead = true; p.p.destroy(); } }
    void stopAll() { ArrayList<String> k; synchronized (procs) { k = new ArrayList<String>(procs.keySet()); } for (String i : k) stop(i); }

    /** 下載到暫存檔，核對大小與 SHA-256 後才改名，中斷不會留下壞檔 */
    void download(final String name, final String url, final String sha, final long size) {
        safe(name); final boolean[] st; synchronized (dls) { if (dls.containsKey(name)) return; st = new boolean[]{false}; dls.put(name, st); }
        Thread t = new Thread(new Runnable() { public void run() { File tmp = new File(data, name + ".part"); HttpURLConnection c = null; String err = null; long n = 0;
            try { if (data.getUsableSpace() < size + (30L << 20)) throw new IOException("手機空間不足，需要約 " + (size >> 20) + " MB"); c = (HttpURLConnection) new URL(url).openConnection(); c.setConnectTimeout(20000); c.setReadTimeout(30000); c.setRequestProperty("Accept-Encoding", "identity"); c.setInstanceFollowRedirects(true); if (c.getResponseCode() != 200) throw new IOException("伺服器回應 " + c.getResponseCode());
                MessageDigest md = MessageDigest.getInstance("SHA-256"); InputStream in = c.getInputStream(); FileOutputStream o = new FileOutputStream(tmp); byte[] b = new byte[65536]; int k; long last = 0;
                try { while ((k = in.read(b)) > 0) { if (st[0]) throw new IOException("已取消"); o.write(b, 0, k); md.update(b, 0, k); n += k; long now = System.currentTimeMillis(); if (now - last > 200) { last = now; sink.progress(name, n, size, null); } } } finally { o.close(); in.close(); }
                StringBuilder h = new StringBuilder(); for (byte x : md.digest()) h.append(String.format("%02x", x)); if (n != size || !h.toString().equals(sha)) throw new IOException("檔案不完整，請再試一次"); File f = file(name); f.delete(); if (!tmp.renameTo(f)) throw new IOException("無法存檔");
            } catch (Exception e) { err = e.getMessage() == null ? "下載失敗" : e.getMessage(); if (e instanceof java.net.UnknownHostException || e instanceof java.net.SocketException || e instanceof java.net.SocketTimeoutException) err = "網路連線中斷"; tmp.delete(); } finally { if (c != null) c.disconnect(); synchronized (dls) { dls.remove(name); } }
            sink.progress(name, err == null ? size : n, size, err == null ? "" : err); } }, "dl-" + name); t.setDaemon(true); t.start(); }
    void cancel(String name) { synchronized (dls) { boolean[] s = dls.get(name); if (s != null) s[0] = true; } }
    String list(File d) { StringBuilder s = new StringBuilder("{"); File[] L = d.listFiles(); if (L != null) for (File f : L) if (f.isFile() && !f.getName().endsWith(".part") && f.getName().matches("[A-Za-z0-9._-]+")) { if (s.length() > 1) s.append(','); s.append('"').append(f.getName()).append("\":").append(f.length()); } return s.append('}').toString(); }
    void write(String name, String text) throws IOException { FileOutputStream o = new FileOutputStream(file(name)); try { o.write(text.getBytes("UTF-8")); } finally { o.close(); } }
    static boolean dotprod() { try { BufferedReader r = new BufferedReader(new InputStreamReader(new FileInputStream("/proc/cpuinfo"))); try { String l; boolean any = false; while ((l = r.readLine()) != null) if (l.startsWith("Features")) { if (!l.contains("asimddp")) return false; any = true; } return any; } finally { r.close(); } } catch (Exception e) { return false; } }
}
