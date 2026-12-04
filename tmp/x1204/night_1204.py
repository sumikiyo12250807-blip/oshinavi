# -*- coding: utf-8 -*-
# 12/4 夜の便：今日発売のぴあ heal --ids → 止まった分は足し算 → HEAD比べ → commit（このあと push_pm04 で今日2回目の push）
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1204/'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'night_1204.txt', 'w', encoding='utf-8')
def w(t):
    log.write(time.strftime('%H:%M:%S ') + t + '\n'); log.flush()
def run(a, out):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + '\n' + r.stderr
    io.open(D + out, 'w', encoding='utf-8').write('rc=%d\n%s' % (r.returncode, t))
    w('=== %s rc %d\n%s' % (' '.join(a)[:80], r.returncode, '\n'.join(l for l in t.splitlines() if l.startswith('===') or '枠が消えた' in l or 'FIX' in l)[:1500]))
    return t
def lock(tag):
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, tag.encode()); os.close(fd); return
        except FileExistsError:
            time.sleep(15)
import datetime as _dt
_until = _dt.datetime(2026, 12, 4, 22, 5)   # 今日いちばん遅い発売 22:00（tmp/x1130/today_times1201.txt）のあと
while _dt.datetime.now() < _until:
    time.sleep(20)
w('22:05 を過ぎた')
run(['tmp/x0930/today_pia_ids.py', '2026-12-04'], 'night04p_ids.txt')
ids = io.open('tmp/x0930/today_pia_ids.txt', encoding='utf-8').read().strip()
w('ids ' + ids)
if ids:
    run(['tools/heal_stale_deadlines.py', '--ids', ids, '--build'], 'night04p_build.txt')
    lock('night04')
    try:
        t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', ids], 'night04p_apply.txt')
        if '🛡️' in t:
            blk = t.split('🛡️', 1)[1].split('🚨', 1)[0]
            b = re.findall(r'^\s+id=(\d+)', blk, re.M)
            if b:
                io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
                w('止まった %d：%s' % (len(b), b))
                run(['tools/heal_union_stale.py', '--ids-src', '--apply'], 'night04p_union.txt')
        run(['tmp/heal_head_compare_1805.py'], 'night04p_hc.txt')
    finally:
        os.remove(LK)
io.open(D + 'msg_night04p.txt', 'w', encoding='utf-8').write(
    '12/4 夜の便：今日発売のぴあ heal --ids（22:00 の発売のあと）・止まった分は足し算・HEAD比べ\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_night04p.txt', 'index.html'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
w('commit rc=%d %s %s' % (c.returncode, c.stdout[-300:], c.stderr[-300:]))
