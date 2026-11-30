# -*- coding: utf-8 -*-
# 11/30 夜：push 前の番人 gate_today_started が出した 18:00 発売の締切なし（59002 天皇杯 3枠・60588 ナルちゃん 配信）を
#  ぴあから取り直す（noon30.py の形＝鍵の中で build → apply・止まった分は足し算・HEAD比べ・compact）→ 番人 → 画面 → commit（朝の push）
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1130/'
LK = 'tmp/x1112/index.lock'
IDS = sys.argv[1] if len(sys.argv) > 1 else '59002,60588'
TAG = sys.argv[2] if len(sys.argv) > 2 else ''
log = io.open(D + 'eve_heal30%s.txt' % TAG, 'w', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
def run(a):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + '\n' + r.stderr
    W('=== %s rc %d\n%s' % (' '.join(a)[:90], r.returncode, t[-1500:]))
    return t
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'eve_heal30'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    run(['tools/heal_stale_deadlines.py', '--ids', IDS, '--build'])
    t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', IDS])
    if '🛡️' in t:
        b = re.findall(r'^\s+id=(\d+)', t.split('🛡️', 1)[1].split('🚨', 1)[0], re.M)
        if b:
            io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
            run(['tools/heal_union_stale.py', '--ids-src', '--apply'])
    hc = run(['tmp/heal_head_compare_1805.py'])
    ok = '枠が消えたエントリ 0件' in hc
    run(['tools/compact_events.py', '--apply'])
finally:
    os.remove(LK)
run(['tools/reconcile_pia.py', '--ids', IDS])
g = run(['tools/gate_today_started.py'])
r = run(['tools/gate_badge_render.js'])
s = io.open('index.html', encoding='utf-8', newline='').read()
cr = s.count('\r\r\n')
W('CRCRLF %d HEAD比べ %s 描画 %s' % (cr, ok, '描画失敗0' in r))
if ok and cr == 0 and '描画失敗0' in r:
    io.open(D + 'msg_eve_heal30.txt', 'w', encoding='utf-8').write(
        '11/30 夜（commit だけ・朝の push）：番人 gate_today_started の 18:00 発売の締切なし＝%s を heal --ids（HEAD比べ・compact）\n\n' % IDS +
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
    c = run(['tmp/x1112/commit.py', D + 'msg_eve_heal30.txt', 'index.html', D + 'eve_heal30.py'])
else:
    W('🚨 止めた')
log.close()
print('done')
