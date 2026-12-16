# -*- coding: utf-8 -*-
# 12/16 14:00 発売（60315 森俊之）の締切を取り込む：鍵の中で heal --ids build → apply → compact → 照合 → 画面の番人 → commit
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
D = 'tmp/x1216/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
o = io.open(D + 'heal1400.txt', 'w', encoding='utf-8')
def run(a):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    o.write('=== %s rc %d\n%s\n' % (' '.join(a), r.returncode, (r.stdout + r.stderr)[-1500:])); o.flush()
    return r.stdout + r.stderr
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'heal1400'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    run(['tools/heal_stale_deadlines.py', '--ids', '60315', '--build'])
    run(['tools/heal_stale_deadlines.py', '--apply', '--ids', '60315'])
    hc = run(['tmp/heal_head_compare_1805.py'])
    run(['tools/compact_events.py', '--apply'])
finally:
    os.remove(LK)
run(['tools/reconcile_pia.py', '--ids', '60315'])
rd = run(['tools/gate_badge_render.js'])
run(['node', 'tools/check_order.js'][1:])
ok = '描画失敗0' in rd and '枠が消えたエントリ 0件' in hc
o.write('ok=%s\n' % ok); o.close()
if ok:
    io.open(D + 'msg_heal1400.txt', 'w', encoding='utf-8').write(
        '12/16 14:00 発売の締切（commit だけ・夜の push に乗る）：60315 森俊之（key）を heal --ids（鍵の中で build → apply・HEAD比べ・compact）→ reconcile_pia --ids → 画面の番人\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48CYgoEib4nVsHs2q5\n')
    print('commit', subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_heal1400.txt', 'index.html', D + 'heal1400.py', D + 'heal1400.txt', D + 'h1400.py']).returncode)
else:
    print('stop')
