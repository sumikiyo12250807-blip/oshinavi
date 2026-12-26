# -*- coding: utf-8 -*-
# 買える枠0の24枚で見つけた抜け5枚＝heal_stale --apply（鍵の中）→ HEAD 比べ。ぴあは読まない（--build 済み）
#  使い方: heal5.py <id,id,...>
import os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
LK = 'tmp/x1112/index.lock'
for _ in range(100):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'heal5'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
else:
    sys.exit('鍵が空かない')
try:
    for a in (['tools/heal_stale_deadlines.py', '--apply', '--ids', sys.argv[1]], ['tmp/heal_head_compare_1805.py']):
        r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
        print('=== %s rc %d\n%s\n%s' % (a[0], r.returncode, r.stdout[-3500:], r.stderr[-800:]))
finally:
    os.remove(LK)
