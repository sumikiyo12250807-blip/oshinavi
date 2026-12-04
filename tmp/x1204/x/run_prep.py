# -*- coding: utf-8 -*-
# 12/2 発売の X 準備の下ごしらえを1本ずつ（pick → material → count_rest → rank → prep.txt）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1204/x/'
out = io.open(D + 'prep.txt', 'w', encoding='utf-8')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
for a in (['pick.py', '2026-12-05'], ['material_1205.py'], ['count_rest.py'], ['rank_1205.py']):
    r = subprocess.run([sys.executable, D + a[0]] + a[1:], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    out.write('=== %s rc=%d\n%s\n%s\n' % (a[0], r.returncode, r.stdout[-2500:], r.stderr[-1500:]))
out.close()
print('ok')
