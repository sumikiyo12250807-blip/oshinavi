# -*- coding: utf-8 -*-
# 昨日 12/20 発売のぴあ（heal_y で build 済み）を当てる → 止まった分は足し算 → HEAD比べ → commit
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1221/'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'heal_apply21.txt', 'w', encoding='utf-8')
def w(t):
    log.write(time.strftime('%H:%M:%S ') + t + '\n'); log.flush()
def run(a, out):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + '\n' + r.stderr
    io.open(D + out, 'w', encoding='utf-8').write('rc=%d\n%s' % (r.returncode, t))
    w('=== %s rc %d\n%s' % (' '.join(a)[:80], r.returncode, '\n'.join(l for l in t.splitlines() if l.startswith('===') or '枠が消えた' in l)[:1500]))
    return t
ids = io.open(D + 'heal_ids_in.txt', encoding='utf-8').read().strip()
w('ids ' + ids)
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'heal_apply21'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', ids], 'heal_apply.txt')
    if '🛡️' in t:
        blk = t.split('🛡️', 1)[1].split('🚨', 1)[0]
        b = re.findall(r'^\s+id=(\d+)', blk, re.M)
        if b:
            io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
            w('止まった %d：%s' % (len(b), b))
            run(['tools/heal_union_stale.py', '--ids-src', '--apply'], 'heal_union.txt')
    hc = run(['tmp/heal_head_compare_1805.py'], 'heal_hc.txt')
finally:
    os.remove(LK)
if '枠が消えたエントリ 0件' in hc:
    io.open(D + 'msg_heal13.txt', 'w', encoding='utf-8').write(
        '12/21 朝（commit だけ）：昨日 12/20 発売のぴあの締切を heal（--build → --apply・止まった分は足し算・HEAD比べ 消えた0）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48iBQVMjMGHZ7aWJj4\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_heal13.txt', 'index.html'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    w('commit rc=%d' % c.returncode)
else:
    w('🚨 HEAD比べで枠が消えた＝commit しない')
