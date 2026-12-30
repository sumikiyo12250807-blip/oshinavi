# 12/30 17228 所沢 1/17 15:00 のイープラスの枠＝実ページは受付中（〜1/12 18:00）＝売り切れの印を外す → 番人 → 照合 → 春畑の分もまとめて commit（push しない）
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'; env = dict(os.environ, PYTHONIOENCODING='utf-8')
U = 'https://eplus.jp/sf/detail/0834340001-P0030136P021002'
D = 'tmp/x1230/art30/'
def run(c):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); return r.returncode, r.stdout + r.stderr[-300:]
p = D + 'bakusho.md'; t = io.open(p, encoding='utf-8').read()
a0 = '㊟所沢は、ぴあでは予定枚数終了よ。'; assert t.count(a0) == 1
io.open(p, 'w', encoding='utf-8').write(t.replace(a0, '㊟所沢は、ぴあでは2回とも予定枚数終了よ。イープラスは15:00の回だけ受付が続いていて、1/12(火) 18:00までなの。'))
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_toko'); os.close(fd); break
    except FileExistsError: time.sleep(3)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, z, E = C.locate(s); B = {e['id']: e for e in E}
    T = [x for x in B[17228]['tickets'] if x.get('url') == U]; assert len(T) == 1 and T[0].get('soldout')
    T[0].pop('soldout'); T[0].pop('soldoutSince', None); print(T[0])
    out = s[:a] + C.dump(E, True, '\r\n') + s[z:]; assert C.load(out) == E and '\r\r\n' not in out
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
finally: os.remove(LK)
P = [subprocess.Popen(c, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace', env=env) for c in (['node', 'tools/gate_badge_render.js'], [sys.executable, 'tools/gate_fields.py'], [sys.executable, 'tools/gate_dup_cards.py'], [sys.executable, 'tools/reconcile_eplus.py', '--ids', '42978,17228,33589,64919'])]
O = [q.communicate()[0] for q in P]; R = [q.returncode for q in P]
print('画面', R[0], O[0].strip()[-130:]); print([l for l in O[1].splitlines() if l.startswith('=== 集計')]); print('重なり', R[2], O[2].strip()[-200:]); print('照合', R[3], O[3].strip()[-500:])
if R[0] == 0 and R[3] == 0:
    io.open(D + 'msg_haru.txt', 'w', encoding='utf-8').write('12/30（commit だけ・公開は昼）：記事の下調べで見つけた直し＝春畑道哉 北海道 2/28 のイープラスの一般発売を足した・爆生!!お笑い 所沢 1/17 15:00 はイープラスで受付中なので売り切れの印を外した\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
    print('commit', run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_haru.txt', 'index.html', D + 'fix_haru.py', D + 'fix_toko.py']), time.strftime('%H:%M'))
