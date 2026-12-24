"""補錄讀音有改的句子（redo23.json）。用法：gen_fix.py <角色…>；輸出 $OUT/fix/<角色>/<包>_<代號>.ogg，包：v 台詞、t 大富翁對話、x 神靈與司機
象棋的「車、相、將、包」用同音字合成，模型才不會唸成ㄔㄜ、ㄒㄧㄤ"""
import os, sys, json, subprocess
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); D = json.load(open(H + '/' + os.environ.get('REDO', 'redo23.json'))); ids = sys.argv[1:]; NC = int(os.environ.get('NC', '8'))
import lines, talk, x1; EM_V = {}; EM_T = dict(talk.EM_OF)
import gen5; EM_V = dict(gen5.E2); O = gen5.O
gen5.CH['sys'] = (43, 1.05, 1.02, 1.0)
def put(f, c, n): os.makedirs(f'{O}fix/{c}', exist_ok=True); os.replace(f, f'{O}fix/{c}/{n}.ogg')
ev = lambda k: k.rstrip('0123456789')
for c in ids:
    if c in x1.GOD:   # 神靈：一句兩種語氣，加回音。其他句子先放空檔，錄音程式看到檔案在就會跳過
        want = {k for _, k, _ in D[c]}; mk = []
        for j in range(len(x1.god(c))):
            for a in 'ab':
                if f'say{j}' not in want: f = f'{O}{c}_say{j}{a}.ogg'; open(f, 'w').close(); mk.append(f)
        subprocess.run([sys.executable, H + '/gen_x1.py', c], check=True, env={**os.environ, 'NC': str(NC)}); [os.remove(f) for f in mk]
        for k in want:
            for a in 'ab': put(f'{O}{c}_{k}{a}.ogg', 'god', f'x_{c}_{k}{a}')
        continue
    for s, k, t in D[c]:
        e = 'joy' if c == 'sys' else (EM_T if s == 't' else EM_V).get(ev(k), 'n'); f = f'{O}{c}_{k}.ogg'
        if os.path.exists(f): os.remove(f)
        if s == 'c':   # 牌名很短：Kokoro 唸，挑聲調最準的
            import gen6; gen6.oldclip = lambda *a: None; gen6.O = O; q = gen5.CH[c]; gen5.CH[c] = (q[0], q[1] * (1.07 if c in gen5.FLOOR else 1), *q[2:]); gen6.one(c, k, t); gen5.CH[c] = q   # 女角的報牌調高一點，不會聽起來像男生
        else: gen5.make(c, k, t, e, NC)
        if os.path.exists(f): put(f, 'god' if c == 'sys' else c, f'{"v" if s == "c" else s}_{"sys_" if c == "sys" else ""}{k}')
        else: print('沒錄到', c, s, k, t)
