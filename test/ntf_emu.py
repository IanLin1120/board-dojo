"""模擬器實測背景通知：真的連公開中繼站、真的用好友的金鑰加密送訊息，量從送出到通知欄出現花多久"""
import sys, os, time, json, base64, hashlib, subprocess, re, threading, ssl
from cryptography.hazmat.primitives.asymmetric import ec, utils
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import paho.mqtt.client as mqtt
APK = sys.argv[1]; PKG = 'com.ian.boarddojo'; OUT = open('/tmp/ntf_result.txt', 'w'); bad = 0
def say(*a):
    s = ' '.join(map(str, a)); print(s, flush=True); OUT.write(s + '\n'); OUT.flush()
def ok(n, c, x=''):
    global bad; bad += not c; say(('✅' if c else '❌') + ' ' + n, '' if c else x)
def sh(c, t=60):
    for k in range(4):
        r = subprocess.run(['adb', 'shell', c], capture_output=True, text=True, timeout=t); o = (r.stdout + r.stderr).strip()
        if 'error: closed' not in o and 'not found' not in o[:80]: return o
        time.sleep(4); subprocess.run('timeout 60 adb wait-for-device', shell=True)
    return o
B = lambda b: base64.b64encode(b).decode(); U = lambda b: base64.urlsafe_b64encode(b).decode().rstrip('='); AB = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'
raw = lambda k: k.public_key().public_bytes(serialization.Encoding.X962, serialization.PublicFormat.UncompressedPoint)
class Who:
    def __init__(s): s.a = ec.generate_private_key(ec.SECP256R1()); s.b = ec.generate_private_key(ec.SECP256R1()); s.k = [B(raw(s.a)), B(raw(s.b))]; h = hashlib.sha256('.'.join(s.k).encode()).digest(); s.u = ''.join(AB[x & 31] for x in h[:12])
    def pk(s, tp, o):
        b = json.dumps({**o, 'id': o.get('id') or os.urandom(6).hex(), 'at': int(time.time() * 1000)}, ensure_ascii=False); r, q = utils.decode_dss_signature(s.a.sign((tp + '\n' + b).encode(), ec.ECDSA(hashes.SHA256()))); return json.dumps({'b': b, 's': B(r.to_bytes(32, 'big') + q.to_bytes(32, 'big')), 'k': s.k})
me, fr = Who(), Who()
def dm(x): iv = os.urandom(12); key = fr.b.exchange(ec.ECDH(), me.b.public_key()); return {'t': 'dm', 'iv': B(iv), 'c': B(AESGCM(key).encrypt(iv, json.dumps({'x': x, 'at': int(time.time() * 1000)}).encode(), None))}
def host():
    A = []
    for h in ('broker.emqx.io', 'broker.hivemq.com'):
        try:
            c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id='t' + os.urandom(6).hex()); c.tls_set(); c.connect(h, 8883, 60); c.loop_start(); t = time.time()
            while not c.is_connected() and time.time() - t < 10: time.sleep(.1)
            if c.is_connected(): A.append((h, c))
        except Exception as e: say(h, e)
    if not A: raise SystemExit('連不上中繼站')
    return A
class Both:
    def publish(s, *a, **k): [c.publish(*a, **k) for _, c in HS]
HS = host(); C = Both(); H = [h for h, _ in HS]; say('中繼站', H); EMU = sh('getprop ro.build.version.sdk'); say('Android SDK', EMU)
def send(x, keep=1):
    o = dm(x); o['id'] = os.urandom(6).hex(); C.publish('bdojo/u/' + me.u, fr.pk('bdojo/u/' + me.u, o))
    if keep: tp = f'bdojo/m/{me.u}/{o["id"]}'; C.publish(tp, fr.pk(tp, o), retain=True); USED.append(tp)
USED = []
def shown(x, t):
    t0 = time.time()
    while time.time() - t0 < t:
        if x in sh('dumpsys notification --noredact'): return round(time.time() - t0, 1)
        time.sleep(.3)
    return None
def alive(): return sh(f'pidof {PKG}')
say(subprocess.run(['adb', 'install', '-g', APK], capture_output=True, text=True).stdout.strip()); subprocess.run(['adb', 'root'], capture_output=True); time.sleep(4); subprocess.run(['adb', 'wait-for-device'])
if int(EMU) >= 33: sh(f'pm grant {PKG} android.permission.POST_NOTIFICATIONS')
cfg = {'on': 1, 'me': me.u, 'F': {fr.u: {'n': '阿華', 'm': 0, 'at': 0}}, 'B': [], 'c': {k: 1 for k in ('dm', 'inv', 'on', 're', 'at', 'jo', 'fr', 'day')}, 'br': ['broker.emqx.io', 'broker.hivemq.com'], 'dk': U(me.b.private_numbers().private_value.to_bytes(32, 'big')), 'T': {}, 'J': {}, 'sr': [], 'G': {}, 'bw': []}
def pref(extra=None):
    x = {'cfg': json.dumps(cfg, ensure_ascii=False), **(extra or {})}; e = lambda s: s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;').replace('\n', '&#10;')
    open('/tmp/ntf.xml', 'w', encoding='utf-8').write("<?xml version='1.0' encoding='utf-8' standalone='yes' ?>\n<map>\n" + ''.join(f'    <string name="{k}">{e(v)}</string>\n' for k, v in x.items()) + '</map>\n'); d = f'/data/data/{PKG}/shared_prefs'; uid = sh(f'stat -c %u /data/data/{PKG}'); sh(f'mkdir -p {d}'); subprocess.run(['adb', 'push', '/tmp/ntf.xml', d + '/ntf.xml'], capture_output=True); sh(f'chown -R {uid}:{uid} {d}; chmod 771 {d}; chmod 660 {d}/ntf.xml; restorecon -R {d}')
pref(); say('啟動服務', sh(f'am start-foreground-service -n {PKG}/.NtfService')); time.sleep(15)
s = sh(f'dumpsys activity services {PKG}'); ok('服務在執行、是前景服務', 'NtfService' in s and 'isForeground=true' in s, s[-600:]); ok('常駐通知有出現', '等候好友訊息' in sh('dumpsys notification --noredact'))
al = sh('dumpsys alarm'); ok('排了系統鬧鐘', 'ntf.tick' in al); ok('排了保險工作', 'NtfJob' in sh('dumpsys jobscheduler'))
def retained():
    G = []
    for h in ('broker.emqx.io', 'broker.hivemq.com'):
        try:
            c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id='r' + os.urandom(6).hex()); c.tls_set(); L = []; c.on_message = lambda a, b, m: L.append((m.topic[-12:], m.retain)); c.on_connect = lambda *a: c.subscribe([('bdojo/u/' + me.u, 0), (f'bdojo/m/{me.u}/#', 0)]); c.connect(h, 8883, 60); c.loop_start(); time.sleep(6); c.loop_stop(); c.disconnect(); G.append((h, len(L)))
        except Exception as e: G.append((h, str(e)))
    return G
i = al.find('ntf.tick'); say('鬧鐘', re.sub(r'\s+', ' ', al[max(0, i - 200):i + 700])); ok('鬧鐘是準時的', bool(re.search(r'ntf\.tick[\s\S]{0,900}?(window=0|exactAllowReason=(?!N/A))', al)) or 'window=0' in al[i:i + 900])
send('連著第一句'); shown('連著第一句', 20); send('連著第二句'); shown('連著第二句', 20); nt = sh('dumpsys notification --noredact'); ok('同一個人連著傳，兩句都看得到', '連著第一句' in nt and '連著第二句' in nt and '（2 則）' in nt)
CHS = [l.strip() for l in nt.split('\n') if 'NotificationChannel{' in l and re.search(r"mId='(dm|svc)", l)]; say('頻道', '\n'.join(x[:420] for x in CHS[:4])); ok('好友訊息的頻道震三下', any("mId='dm3'" in x and re.search(r'mVibrationPattern=\[0, 260, 170, 260, 170, 260\]|260, 170, 260, 170, 260', x) for x in CHS) or 'mVibration' not in ''.join(CHS)); ok('常駐那一則不算在圖示數字裡', any("mId='svc3'" in x and 'mShowBadge=false' in x for x in CHS)); ok('舊的頻道收掉了', not any("mId='dm'" in x and 'mDeleted=false' in x for x in CHS))
def rel(nm, n=10):
    D = []
    for i in range(n): x = f'{nm}{i}號'; send(x); r = shown(x, 45); D.append(r); time.sleep(2)
    G = [d for d in D if d is not None]; say(f'【成功率】{nm}：{len(G)}/{n}，延遲中位 {sorted(G)[len(G) // 2] if G else "-"} 秒、最久 {max(G) if G else "-"} 秒', D); ok(f'{nm} {n} 則都收到', len(G) == n)
sh('input keyevent 3'); time.sleep(2); send('第一則：在背景'); r = shown('第一則', 20); ok(f'App 在背景（{r} 秒）', r is not None and r < 6)
tid = re.findall(r'#(\d+)[^\n]*' + PKG, sh('dumpsys activity recents')) or re.findall(r'taskId=(\d+)[^\n]*' + PKG, sh('dumpsys activity activities')); say('滑掉 App（只有服務在跑時不會有）', tid[:1], sh(f'am stack remove {tid[0]}') if tid else ''); time.sleep(6); ok('滑掉之後服務還在', bool(alive()) and 'NtfService' in sh(f'dumpsys activity services {PKG}'))
send('第二則：滑掉之後'); r = shown('第二則', 20); ok(f'從最近使用滑掉（{r} 秒）', r is not None and r < 6)
def doze(): sh('dumpsys battery unplug'); sh('input keyevent 223'); time.sleep(3); return sh('dumpsys deviceidle force-idle')
sh(f'dumpsys deviceidle whitelist -{PKG}'); say('深度休眠', doze(), sh('dumpsys power | grep mWakefulness=')); time.sleep(20); send('第三則：休眠'); r = shown('第三則', 60); ok(f'螢幕關掉＋深度休眠，沒有允許背景執行（{r} 秒）', r is not None and r < 10)
sh('dumpsys deviceidle unforce'); sh(f'dumpsys deviceidle whitelist +{PKG}'); doze(); time.sleep(20); send('第四則：休眠'); r = shown('第四則', 60); ok(f'螢幕關掉＋深度休眠，有允許（{r} 秒）', r is not None and r < 6)
rel('休眠連續'); sh('dumpsys deviceidle unforce; input keyevent 224; input keyevent 3'); time.sleep(3); rel('背景連續'); doze(); time.sleep(5)
p = me.pk('bdojo/u/' + me.u, {'t': 'tt'}); 
# 行程被系統砍掉（模擬手機的省電管理）
q = alive(); sh(f'kill -9 {q}'); time.sleep(1); send('第五則：被砍掉時'); t0 = time.time(); r = shown('第五則', 300); ok(f'行程被砍掉後自己接回來補通知（{r} 秒）', r is not None, sh(f'dumpsys activity services {PKG}')[-400:]); say('   新的行程', q, '→', alive()); say('   中繼站上寄放的', len(USED), retained()); say('   連線紀錄', sh('logcat -d -s bdntf')[-1500:])
# 測試通知：從鬧鐘醒來、經中繼站繞一圈
sh(f"run-as {PKG} true"); tt = 'bdojo/u/' + me.u + '\n' + p; sh('input keyevent 224'); sh('dumpsys deviceidle unforce'); sh(f'am force-stop {PKG}'); pref({'tt': tt}); sh(f'am start-foreground-service -n {PKG}/.NtfService'); time.sleep(8); doze(); sh(f'am broadcast -n {PKG}/.NtfBoot -a ntf.test'); r = shown('測試成功', 40); ok(f'測試通知（{r} 秒）', r is not None, sh('dumpsys notification --noredact | grep -A3 測試')[:400])
sh('dumpsys deviceidle unforce'); lg = sh("logcat -d -v brief | grep -E 'AndroidRuntime|ForegroundServiceStart|NtfService|NtfBoot' | tail -30"); say('系統紀錄', lg[-2500:]); ok('沒有當掉', 'FATAL' not in lg)
# 最後才開畫面，再滑掉一次
sh('input keyevent 224; wm dismiss-keyguard'); say('開啟 App', sh(f'am start -n {PKG}/.MainActivity')[-80:]); time.sleep(15); sh('input keyevent 3'); time.sleep(3); tid = re.findall(r'taskId=(\d+)[^\n]*' + PKG, sh('am stack list')); say('滑掉', tid[:1], [sh(f'am stack remove {t}') for t in tid[:1]]); time.sleep(8); send('第六則：開過 App 再滑掉'); r = shown('第六則', 30); ok(f'開過 App 再滑掉（{r} 秒）', r is not None and r < 6, sh('logcat -d -s bdntf')[-600:])
for t in USED: C.publish(t, '', retain=True)
time.sleep(2); say('問題', bad); sys.exit(1 if bad else 0)
