# -*- coding: utf-8 -*-
# 12/25 発売のぴあ5件＝朝の --apply が「3.5時間前の取り直し」で止まった → 新着の直し（ぴあも読む）が終わってから取り直して当てる
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
env = dict(os.environ, PYTHONIOENCODING='utf-8'); D = 'tmp/x1226/'; LK = 'tmp/x1112/index.lock'
ids = '1863,53685,61864,68177,71878'; I = [int(x) for x in ids.split(',')]
log = io.open(D + 'heal_again26.txt', 'w', encoding='utf-8')
def w(t):
    log.write(time.strftime('%H:%M:%S ') + t + '\n'); log.flush()
def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    w('=== %s rc=%d\n%s\n%s' % (' '.join(a[1:])[:90], r.returncode, r.stdout[-2500:], r.stderr[-500:])); return r
def slots():
    E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
    return {e['id']: [(t['type'], t['date']) for t in e['tickets']] for e in E}
while not os.path.exists(D + 'pool_fix26.done'):
    time.sleep(5)
b = run([sys.executable, 'tools/heal_stale_deadlines.py', '--ids', ids, '--build'])
if b.returncode:
    sys.exit(1)
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'heal_again26'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    keep = io.open('index.html', encoding='utf-8', newline='').read()
    a = slots(); r = run([sys.executable, 'tools/heal_stale_deadlines.py', '--apply', '--ids', ids]); z = slots()
    for i in I:
        w('%d\n   前 %s\n   後 %s' % (i, a.get(i), z.get(i)))
    other = [i for i in set(a) | set(z) if i not in I and a.get(i) != z.get(i)]
    less = [i for i in I if len(z.get(i) or []) < len(a.get(i) or [])]
    g = run(['node', 'tools/gate_badge_render.js'])
    ok = r.returncode == 0 and not other and not less and g.returncode == 0 and '描画失敗0' in g.stdout and '\r\r\n' not in io.open('index.html', encoding='utf-8', newline='').read()
    w('ほかが変わった %s ／ 枠が減った %s ／ %s' % (other[:9], less, 'OK' if ok else '戻した'))
    if not ok:
        io.open('index.html', 'w', encoding='utf-8', newline='').write(keep)
finally:
    os.remove(LK)
if ok:
    io.open(D + 'msg_heal_again.txt', 'w', encoding='utf-8').write('12/26 朝（commit だけ）：昨日 12/25 発売のぴあ5件の締切を取り直して入れた\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
    run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_heal_again.txt', 'index.html', D + 'heal_again26.py'])
w('おわり')
