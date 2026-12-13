# -*- coding: utf-8 -*-
# 夜通しの番人の残り：12/12 発売の枠に締切のない4件を、ぴあのページどおりに（鍵の中で apply → HEAD比べ → compact → 画面の番人）
import os, subprocess, sys, io, time
os.chdir('C:/Users/user/oshinavi')
L = 'tmp/x1112/index.lock'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
out = io.open('tmp/x1213/fix_nd13.txt', 'w', encoding='utf-8')
if os.path.exists('tmp/x1213/noon13_tour.txt') or os.path.exists(L):
    out.write('昼の鎖がぴあの見直しに入った／鍵がある＝重なるのでやめた\n'); out.close(); print('skip'); sys.exit(0)
fd = os.open(L, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
os.write(fd, b'fix_nd13'); os.close(fd)
try:
    for a in (['tools/heal_stale_deadlines.py', '--apply', '--ids', '60366,60371,61414,66997'],
              ['tmp/heal_head_compare_1805.py'],
              ['tools/compact_events.py', '--apply']):
        r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
        out.write('=== %s rc=%d\n%s\n%s\n' % (a[0], r.returncode, r.stdout[-3000:], r.stderr[-1000:]))
finally:
    os.remove(L)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
out.write('=== render rc=%d\n%s\n' % (r.returncode, (r.stdout + r.stderr)[-1500:]))
out.close()
print('ok')
