# -*- coding: utf-8 -*-
# 12/1 昼の番人（Stop フック）＝全件の隠れ枠ヒール heal_stale_deadlines --build → --apply → 止まった分は足し算 → HEAD比べ → check_order
#  鍵を build から apply まで持つ（昼の便 noon01 の見直しも heal_stale.json を書くので、重ならないように）
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1201/'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'noon_fullheal.txt', 'w', encoding='utf-8')
def run(a):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + '\n' + r.stderr
    log.write(time.strftime('%H:%M:%S ') + '=== %s rc=%d\n%s\n' % (' '.join(a)[:90], r.returncode, t[-3000:])); log.flush()
    return t
for _ in range(180):   # 試しの動画2本が終わるまで（最長45分）
    if os.path.exists('tmp/video/matome1205p/board.done') and os.path.exists('tmp/video/matome1205f/board.done'):
        break
    time.sleep(15)
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'noon_fullheal'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    run(['tools/heal_stale_deadlines.py', '--build'])
    t = run(['tools/heal_stale_deadlines.py', '--apply'])
    if '🛡️' in t:
        blk = t.split('🛡️', 1)[1].split('🚨', 1)[0]
        b = re.findall(r'^\s+id=(\d+)', blk, re.M)
        if b:
            io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
            run(['tools/heal_union_stale.py', '--ids-src', '--apply'])
    run(['tmp/heal_head_compare_1805.py'])
    run(['tools/compact_events.py', '--apply'])
finally:
    os.remove(LK)
run(['tools/check_order.js'])
run(['tools/gate_badge_render.js'])
h = io.open('index.html', encoding='utf-8', newline='').read()
log.write('CRCRLF %d\n' % h.count('\r\r\n'))
log.close()
