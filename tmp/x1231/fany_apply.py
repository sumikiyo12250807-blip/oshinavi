# FANY：13:28 に引いた一覧で 出演者と売り切れ・締切を当てる（鍵の中）→ 詰める → HEAD比べ → 画面の番人 → commit → お昼の公開の合図
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); LK = 'tmp/x1112/index.lock'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
def run(a):
    r = subprocess.run((['node'] if a[0].endswith('.js') else [sys.executable, '-X', 'utf8']) + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + r.stderr; print('==', a[0], r.returncode, t[-900:]); return r.returncode, t
for _ in range(60):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fany_apply'); os.close(fd); break
    except FileExistsError: time.sleep(3)
else: sys.exit('鍵が取れない')
try:
    a, _ = run(['tools/heal_fany.py', '--src', 'tmp/fany_heal_1231.json', '--apply', '--artist'])
    b, _ = run(['tools/compact_events.py', '--apply'])
    c, t = run(['tmp/heal_head_compare_1805.py'])
finally: os.remove(LK)
d, g = run(['tools/gate_badge_render.js'])
if a or b or '描画失敗0' not in g or '枠が消えたエントリ 0件' not in t: sys.exit('🚨 見てから commit する')
io.open('tmp/x1231/msg_fany.txt', 'w', encoding='utf-8').write('''12/31 昼（commit だけ・昼の push で公開）：FANY 全部を読み直し＝あとから増えた出演者を足した（69件と森ノ宮お正月SP 3回）・売り切れの印と 12/30 発売の締切（heal_fany --artist）

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb
''')
run(['tmp/x1112/commit.py', 'tmp/x1231/msg_fany.txt', 'tmp/x1231/fany_apply.py', 'tmp/x1231/spot_guro.py'])
io.open('tmp/x1231/fixes31.done', 'w').write('done'); print('合図を出した')
