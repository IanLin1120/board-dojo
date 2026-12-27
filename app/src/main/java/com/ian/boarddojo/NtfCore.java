package com.ian.boarddojo;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.BufferedInputStream;
import java.io.ByteArrayOutputStream;
import java.io.DataInputStream;
import java.io.IOException;
import java.io.OutputStream;
import java.math.BigInteger;
import java.net.InetSocketAddress;
import java.net.Socket;
import java.net.SocketTimeoutException;
import java.nio.charset.Charset;
import java.security.AlgorithmParameters;
import java.security.KeyFactory;
import java.security.MessageDigest;
import java.security.PrivateKey;
import java.security.PublicKey;
import java.security.Signature;
import java.security.spec.ECGenParameterSpec;
import java.security.spec.ECParameterSpec;
import java.security.spec.ECPrivateKeySpec;
import java.security.spec.X509EncodedKeySpec;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.regex.Pattern;

import javax.crypto.Cipher;
import javax.crypto.KeyAgreement;
import javax.crypto.spec.GCMParameterSpec;
import javax.crypto.spec.SecretKeySpec;
import javax.net.ssl.SSLParameters;
import javax.net.ssl.SSLSocket;
import javax.net.ssl.SSLSocketFactory;

/** 背景通知的核心：接上中繼站（MQTT over TLS），驗簽章、解開好友訊息，決定要不要通知。沒有用到 Android 的東西，可以在電腦上測 */
class NtfCore implements Runnable {
    interface Sink { void show(String cat, String u, String x, String title, String text); boolean front(); /* 資料來了：讓手機先別睡，處理完再說 */ void wake(); /* App 開在前面：原封不動交給畫面，畫面自己的連線斷了也不會漏 */ void raw(String tp, String r); String load(); void save(String s); String b64d(String s, List<byte[]> out); void state(boolean up); }
    static final Charset U8 = Charset.forName("UTF-8"); static final String AB = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"; static final byte[] SPKI = {0x30, 0x59, 0x30, 0x13, 0x06, 0x07, 0x2a, (byte) 0x86, 0x48, (byte) 0xce, 0x3d, 0x02, 0x01, 0x06, 0x08, 0x2a, (byte) 0x86, 0x48, (byte) 0xce, 0x3d, 0x03, 0x01, 0x07, 0x03, 0x42, 0x00};
    final Sink sink; volatile boolean run = true; JSONObject cfg = new JSONObject(); int port = 8883; boolean tls = true; int ping = 240;
    final LinkedHashSet<String> seen = new LinkedHashSet<String>(); final Map<String, Long> on = new HashMap<String, Long>(), told = new HashMap<String, Long>(); String day = ""; /* 最後一次確定連線還活著的時間 */ volatile long alive; long when; /* 測試通知：送出的時間 */ volatile long tt; /* 只量時間，不跳出來 */ volatile boolean quiet; final ArrayList<Pattern> bad = new ArrayList<Pattern>(); final ArrayList<Link> ln = new ArrayList<Link>();
    NtfCore(String c, Sink s) { sink = s; try { cfg = new JSONObject(c); } catch (Exception e) { } JSONArray w = cfg.optJSONArray("bw"); if (w != null) for (int i = 0; i < w.length(); i++) try { bad.add(Pattern.compile(w.optString(i))); } catch (Exception e) { } try { JSONObject o = new JSONObject(s.load()); JSONArray a = o.optJSONArray("s"); if (a != null) for (int i = 0; i < a.length(); i++) seen.add(a.optString(i)); day = o.optString("d"); alive = o.optLong("a"); rest(o.optJSONObject("o"), on); rest(o.optJSONObject("w"), told); } catch (Exception e) { } }
    static void rest(JSONObject o, Map<String, Long> m) { if (o != null) for (java.util.Iterator<String> i = o.keys(); i.hasNext(); ) { String k = i.next(); m.put(k, o.optLong(k)); } }
    void stop() { run = false; for (Link k : links()) k.close(); }
    synchronized ArrayList<Link> links() { return new ArrayList<Link>(ln); }
    boolean up() { for (Link k : links()) if (k.out != null) return true; return false; } long last() { long t = 0; for (Link k : links()) t = Math.max(t, k.last); return t; } String info() { StringBuilder b = new StringBuilder(); for (Link k : links()) b.append(k.host).append(k.out != null ? " up got=" : " down got=").append(k.got).append(' ').append(k.err).append("; "); return b.toString(); }
    /* 網路換了（Wi-Fi ↔ 行動網路）：直接重連 */ void kick() { for (Link k : links()) k.kick(); }
    /* 系統鬧鐘叫醒時檢查一次。每一條連線各自檢查 */ void beat() { ArrayList<Thread> A = new ArrayList<Thread>(); for (final Link k : links()) { Thread t = new Thread("ntf-beat") { @Override public void run() { k.beat(); } }; t.setDaemon(true); t.start(); A.add(t); } for (Thread t : A) try { t.join(24000); } catch (InterruptedException e) { return; } daily(); keep(); }
    /* 用目前的連線送一包出去（測試通知用），沒連線回 false */ boolean pub(String tp, String r) { boolean ok = false; tt = System.currentTimeMillis(); for (Link k : links()) ok |= k.pub(tp, r); return ok; }
    /* 兩台中繼站同時聽：公開的中繼站偶爾會掉寄放的訊息或整台連不上，只聽一台會漏 */
    @Override public void run() { JSONArray br = cfg.optJSONArray("br"); ArrayList<Thread> A = new ArrayList<Thread>(); synchronized (this) { int n = br == null ? 0 : br.length(); for (int i = 0; i < Math.max(1, n); i++) ln.add(new Link(n == 0 ? "broker.emqx.io" : br.optString(i))); } for (Link k : links()) { Thread t = new Thread(k, "ntf-" + k.host); t.setDaemon(true); t.start(); A.add(t); } for (Thread t : A) try { t.join(); } catch (InterruptedException e) { return; } }

    /* ---------- 一條連線 ---------- */
    class Link implements Runnable {
    final String host; volatile Socket sk; volatile OutputStream out; volatile Thread th; volatile boolean nap, fast; volatile long last; long alive0; volatile String err = ""; volatile int got;
    Link(String h) { host = h; } void close() { out = null; try { if (sk != null) sk.close(); } catch (Exception e) { } if (nap && th != null) th.interrupt(); } void kick() { fast = true; close(); }
    /* 送一個心跳，10 秒內沒回音就當作斷了、馬上重連。手機睡著時 Java 自己的計時會停，不能只靠讀取逾時 */
    void beat() { OutputStream q = out; if (q == null) { if (nap) kick(); } else { long t = last; try { send(q, 0xc0, new byte[0]); for (int i = 0; i < 40 && last == t && run; i++) Thread.sleep(250); if (last == t && run) kick(); } catch (InterruptedException e) { return; } catch (Throwable e) { kick(); } } for (int i = 0; i < 48 && out == null && run; i++) try { Thread.sleep(250); } catch (InterruptedException e) { return; } }
    boolean pub(String tp, String r) { OutputStream q = out; if (q == null) return false; try { ByteArrayOutputStream b = new ByteArrayOutputStream(); str(b, tp); b.write(r.getBytes(U8)); send(q, 0x30, b.toByteArray()); return true; } catch (Throwable e) { kick(); return false; } }
    @Override public void run() { th = Thread.currentThread(); int n = 0; while (run) { long t0 = System.currentTimeMillis(); fast = false; err = ""; try { serve(host); } catch (Throwable t) { err = String.valueOf(t); } out = null; sink.state(up()); if (!run) return; if (fast) { n++; if (n < 3) continue; } if (System.currentTimeMillis() - t0 > 120000) n = 0; else n++; nap = true; try { if (!fast) Thread.sleep(Math.min(120000L, 2000L << Math.min(n, 6))); } catch (InterruptedException e) { } nap = false; } }

    /* ---------- 連線 ---------- */
    void serve(String host) throws Exception {
        Socket raw = new Socket(); sk = raw; int p = port; int c = host.indexOf(':'); if (c > 0) { p = Integer.parseInt(host.substring(c + 1)); host = host.substring(0, c); } raw.connect(new InetSocketAddress(host, p), 15000); Socket s = raw;
        if (tls) { SSLSocket t = (SSLSocket) ((SSLSocketFactory) SSLSocketFactory.getDefault()).createSocket(raw, host, p, true); SSLParameters q = t.getSSLParameters(); q.setEndpointIdentificationAlgorithm("HTTPS"); t.setSSLParameters(q); t.setSoTimeout(20000); t.startHandshake(); s = t; } sk = s; s.setSoTimeout(20000); s.setKeepAlive(true);
        OutputStream o = s.getOutputStream(); DataInputStream in = new DataInputStream(new BufferedInputStream(s.getInputStream()));
        ByteArrayOutputStream b = new ByteArrayOutputStream(); str(b, "MQTT"); b.write(4); b.write(2); int ka = Math.max(ping * 2, 1800); b.write(ka >> 8); b.write(ka & 255); byte[] id = new byte[8]; new java.security.SecureRandom().nextBytes(id); StringBuilder x = new StringBuilder("bdn"); for (byte v : id) x.append(String.format("%02x", v)); str(b, x.toString()); send(o, 0x10, b.toByteArray());
        int[] h = new int[1]; byte[] d = read(in, h); if ((h[0] >> 4) != 2 || d.length < 2 || d[1] != 0) throw new IOException("connack");
        b = new ByteArrayOutputStream(); b.write(0); b.write(1); for (String t : topics()) { str(b, t); b.write(0); } send(o, 0x82, b.toByteArray()); { long now = System.currentTimeMillis(); /* alive 是兩條裡最後一次有動靜的時間：那之後才上線的人才算剛上線 */ alive0 = alive == 0 ? now : alive; last = alive = now; } out = o; sink.state(true); keep(); daily(); s.setSoTimeout(ping * 1000); boolean wait = false;
        while (run) { try { d = read(in, h); last = alive = System.currentTimeMillis(); if ((h[0] >> 4) == 3) { got++; sink.wake(); } wait = false; if ((h[0] >> 4) == 3 && d.length > 2) { int l = (d[0] & 255) << 8 | d[1] & 255; if (l + 2 <= d.length) { int off = 2 + l + ((h[0] & 6) != 0 ? 2 : 0); if (off < d.length && d.length - off < 60000) try { take(new String(d, 2, l, U8), new String(d, off, d.length - off, U8), (h[0] & 1) == 1, alive0); } catch (Throwable t) { } } } }
            catch (SocketTimeoutException e) { if (wait) throw e; wait = true; send(o, 0xc0, new byte[0]); daily(); } }
    }
    }
    List<String> topics() { ArrayList<String> L = new ArrayList<String>(); String me = cfg.optString("me"); L.add("bdojo/u/" + me); L.add("bdojo/m/" + me + "/#"); if (cat("re") || cat("at")) L.add("bdojo/fr1/" + me + "/#"); /* 我留過言的文章 */ JSONObject J = cfg.optJSONObject("J"); if (J != null && (cat("at") || cat("jo"))) for (java.util.Iterator<String> i = J.keys(); i.hasNext(); ) { String p = i.next(); if (p.matches("[A-HJ-NP-Z2-9]{12}-[a-z0-9]{8}")) L.add("bdojo/fr1/" + p.substring(0, 12) + "/" + p + "/#"); } JSONObject F = cfg.optJSONObject("F"); if (F != null && cat("on")) for (java.util.Iterator<String> i = F.keys(); i.hasNext(); ) { String u = i.next(); if (!mute(u)) L.add("bdojo/b/" + u); } return L; }
    static void str(ByteArrayOutputStream b, String s) { byte[] d = s.getBytes(U8); b.write(d.length >> 8); b.write(d.length & 255); b.write(d, 0, d.length); }
    static void send(OutputStream o, int h, byte[] d) throws IOException { ByteArrayOutputStream b = new ByteArrayOutputStream(); b.write(h); int n = d.length; do { int v = n & 127; n >>= 7; b.write(n > 0 ? v | 128 : v); } while (n > 0); b.write(d, 0, d.length); synchronized (o) { o.write(b.toByteArray()); o.flush(); } }
    static byte[] read(DataInputStream in, int[] h) throws IOException { h[0] = in.readUnsignedByte(); int n = 0, s = 0, v; do { v = in.readUnsignedByte(); n |= (v & 127) << s; s += 7; if (s > 28) throw new IOException("len"); } while ((v & 128) != 0); if (n > 300000) throw new IOException("big"); byte[] d = new byte[n]; in.readFully(d); return d; }

    /* ---------- 判斷 ---------- */
    boolean cat(String c) { JSONObject o = cfg.optJSONObject("c"); return o == null || o.optInt(c, 1) != 0; }
    JSONObject fr(String u) { JSONObject F = cfg.optJSONObject("F"); return F == null ? null : F.optJSONObject(u); } boolean mute(String u) { JSONObject f = fr(u); return f != null && f.optInt("m") == 1; }
    boolean blocked(String u) { JSONArray B = cfg.optJSONArray("B"); if (B != null) for (int i = 0; i < B.length(); i++) if (u.equals(B.optString(i))) return true; return false; }
    byte[] un64(String s) { ArrayList<byte[]> o = new ArrayList<byte[]>(); sink.b64d(s, o); return o.get(0); }
    synchronized boolean once(String id) { if (!seen.add(id)) return false; while (seen.size() > 400) seen.remove(seen.iterator().next()); keep(); return true; }
    synchronized void keep() { try { JSONObject o = new JSONObject(); o.put("s", new JSONArray(new ArrayList<String>(seen))); o.put("d", day); o.put("a", alive); o.put("o", new JSONObject(on)); o.put("w", new JSONObject(told)); sink.save(o.toString()); } catch (Exception e) { } }
    String clean(String s, int n) { s = s.replaceAll("[\\u0000-\\u001f\\u200b-\\u200f\\u202a-\\u202e\\u2066-\\u2069]", " ").trim(); if (s.length() > n) s = s.substring(0, n) + "…"; String z = s.toLowerCase(java.util.Locale.ROOT); for (Pattern p : bad) if (p.matcher(z).find()) return "（有不雅字眼，已隱藏）"; return s; }
    void tell(String c, String u, String x, String t, String m) { if (!cat(c) || u.length() > 0 && mute(u) || sink.front()) return; sink.show(c, u, x, t, m); }

    synchronized void take(String tp, String r, boolean old, long alive0) throws Exception {
        JSONObject p = new JSONObject(r); String b = p.getString("b"); JSONArray k = p.getJSONArray("k"); String k0 = k.getString(0), k1 = k.getString(1); byte[] hs = MessageDigest.getInstance("SHA-256").digest((k0 + "." + k1).getBytes(U8)); StringBuilder q = new StringBuilder(); for (int i = 0; i < 12; i++) q.append(AB.charAt(hs[i] & 31)); String u = q.toString(), me = cfg.optString("me"); if (blocked(u)) return; if (u.equals(me)) { /* 自己送的只有測試通知要理 */ if (tt > 0 && tp.equals("bdojo/u/" + me) && "tt".equals(new JSONObject(b).optString("t"))) { long d = System.currentTimeMillis() - tt; tt = 0; if (quiet) return; sink.show("dm", "", "test", "測試成功", "關掉 App 也收得到通知（花了 " + (d / 1000) + "." + (d / 100 % 10) + " 秒）"); } return; }
        JSONObject o = new JSONObject(b); String t = o.optString("t"), id = o.optString("id"); long at = o.optLong("at"), now = System.currentTimeMillis(); JSONObject f = fr(u); when = Math.min(at, now);
        /* 先看是不是需要處理的，再花力氣驗簽章 */ boolean bc = tp.startsWith("bdojo/b/"); if (bc && (f == null || !tp.equals("bdojo/b/" + u))) return; if (!bc && !t.equals("dm") && !t.equals("fr") && !t.equals("re")) return; if (t.equals("dm") && f == null) return; if (!bc && seen.contains(id)) return;
        if (!verify(un64(k0), tp + "\n" + b, un64(p.getString("s")))) return;
        if (!bc && sink.front()) sink.raw(tp, r);
        if (bc) { Long l = on.get(u); if (t.equals("x")) { on.remove(u); return; } if (!t.equals("p") || now - at > 300000) return; on.put(u, now); /* 剛連上時中繼站會先給每個人最後的狀態：在我斷線那段時間才上線的才算 */ long jt = o.optLong("jt"); if (old && (jt <= alive0 || now - jt > 1200000) || l != null && now - l < 480000) return; Long w = told.get(u); if (w != null && now - w < 900000) return; told.put(u, now); tell("on", u, "", f.optString("n"), "上線了"); return; }
        if (t.equals("fr")) { if (once(id)) tell("fr", u, "", clean(o.optString("n"), 10), "想加你好友"); return; }
        if (t.equals("re")) { String pid = o.optString("pid"), rid = o.optString("rid"); JSONObject J = cfg.optJSONObject("J"); /* 回覆我的留言＞回答我的文章＞我留過言的文章 */ boolean mine = pid.startsWith(me + "-"), tag = o.optString("to").startsWith(me + "-"), join = J != null && J.has(pid) && at > J.optLong(pid); if (!mine && !tag && !join || !rid.startsWith(u + "-") || pid.length() < 12 || !tp.equals("bdojo/fr1/" + pid.substring(0, 12) + "/" + pid + "/" + rid) || now - at > 3 * 86400000L || !once(rid)) return; JSONArray sr = cfg.optJSONArray("sr"); if (sr != null) for (int i = 0; i < sr.length(); i++) if (rid.equals(sr.optString(i))) return; JSONObject T = cfg.optJSONObject("T"); String ti = T == null ? "" : T.optString(pid); String nm = clean(o.optString("n"), 10), w = clean(o.optString("x"), 60), in = ti.isEmpty() ? "文章" : "「" + ti + "」"; if (w.length() > 0) w = "：" + w; if (tag && cat("at")) tell("at", u, pid + "/" + rid, nm, "回覆了你在" + in + "的留言" + w); else if (mine) tell("re", u, pid + "/" + rid, nm, "回答了你的" + in + w); else tell("jo", u, pid + "/" + rid, nm, "也在" + in + "留言" + w); return; }
        /* 好友訊息：解得開就顯示內容 */ if (!once(id)) return; String m = "傳來一則訊息", c = "dm"; try { JSONObject d = new JSONObject(new String(open(un64(k1), un64(o.getString("iv")), un64(o.getString("c"))), U8)); JSONObject rm = d.optJSONObject("rm"), md = d.optJSONObject("md"); if (now - d.optLong("at", now) > 14 * 86400000L) return; if (rm != null) { c = "inv"; JSONObject G = cfg.optJSONObject("G"); m = "邀你玩" + (G == null ? "一局" : G.optString(rm.optString("k"), "一局")); } else if (md != null) m = "傳來" + ("vid".equals(md.optString("k")) ? "一段影片" : "rec".equals(md.optString("k")) ? "一局對局" : "一張照片"); else m = clean(d.optString("x"), 80); } catch (Throwable e) { } tell(c, u, "", f.optString("n"), m);
    }
    /* 好友紀念日：每天早上九點之後看一次 */ synchronized void daily() { java.util.Calendar n = java.util.Calendar.getInstance(); String d = n.get(java.util.Calendar.YEAR) + "-" + n.get(java.util.Calendar.DAY_OF_YEAR); if (d.equals(day) || n.get(java.util.Calendar.HOUR_OF_DAY) < 9) return; day = d; keep(); JSONObject F = cfg.optJSONObject("F"); if (F == null) return; for (java.util.Iterator<String> i = F.keys(); i.hasNext(); ) { String u = i.next(); JSONObject f = F.optJSONObject(u); String t = mark(f.optLong("at"), n); if (t != null) tell("day", u, "", f.optString("n"), "今天是你們的" + t + "紀念日"); } }
    static String mark(long at, java.util.Calendar n) { if (at <= 0) return null; java.util.Calendar a = java.util.Calendar.getInstance(); a.setTimeInMillis(at); int y = n.get(java.util.Calendar.YEAR) - a.get(java.util.Calendar.YEAR); if (y > 0 && n.get(java.util.Calendar.MONTH) == a.get(java.util.Calendar.MONTH) && n.get(java.util.Calendar.DAY_OF_MONTH) == a.get(java.util.Calendar.DAY_OF_MONTH)) return (y <= 10 ? String.valueOf("一二三四五六七八九十".charAt(y - 1)) : String.valueOf(y)) + "年好友"; java.util.Calendar x = (java.util.Calendar) a.clone(); x.add(java.util.Calendar.DAY_OF_YEAR, 99); return x.get(java.util.Calendar.YEAR) == n.get(java.util.Calendar.YEAR) && x.get(java.util.Calendar.DAY_OF_YEAR) == n.get(java.util.Calendar.DAY_OF_YEAR) ? "百日好友" : null; }

    /* ---------- 密碼學 ---------- 和網頁的 WebCrypto 相容 */
    static PublicKey pub(byte[] raw) throws Exception { if (raw.length != 65 || raw[0] != 4) throw new IOException("key"); byte[] d = Arrays.copyOf(SPKI, SPKI.length + 65); System.arraycopy(raw, 0, d, SPKI.length, 65); return KeyFactory.getInstance("EC").generatePublic(new X509EncodedKeySpec(d)); }
    /* 簽章是 r‖s 各 32 位元組，Java 要的是 DER */ static byte[] der(byte[] s) { byte[] r = new BigInteger(1, Arrays.copyOf(s, 32)).toByteArray(), q = new BigInteger(1, Arrays.copyOfRange(s, 32, 64)).toByteArray(), o = new byte[6 + r.length + q.length]; o[0] = 0x30; o[1] = (byte) (4 + r.length + q.length); o[2] = 2; o[3] = (byte) r.length; System.arraycopy(r, 0, o, 4, r.length); o[4 + r.length] = 2; o[5 + r.length] = (byte) q.length; System.arraycopy(q, 0, o, 6 + r.length, q.length); return o; }
    static boolean verify(byte[] raw, String m, byte[] s) throws Exception { if (s.length != 64) return false; Signature v = Signature.getInstance("SHA256withECDSA"); v.initVerify(pub(raw)); v.update(m.getBytes(U8)); return v.verify(der(s)); }
    byte[] open(byte[] pk, byte[] iv, byte[] c) throws Exception { AlgorithmParameters a = AlgorithmParameters.getInstance("EC"); a.init(new ECGenParameterSpec("secp256r1")); PrivateKey k = KeyFactory.getInstance("EC").generatePrivate(new ECPrivateKeySpec(new BigInteger(1, un64(cfg.getString("dk"))), a.getParameterSpec(ECParameterSpec.class))); KeyAgreement g = KeyAgreement.getInstance("ECDH"); g.init(k); g.doPhase(pub(pk), true); Cipher z = Cipher.getInstance("AES/GCM/NoPadding"); z.init(Cipher.DECRYPT_MODE, new SecretKeySpec(g.generateSecret(), "AES"), new GCMParameterSpec(128, iv)); return z.doFinal(c); }
}
