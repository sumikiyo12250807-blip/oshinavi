# -*- coding: utf-8 -*-
# 下見だけ：直した TIGET の道具で 69070・63197・63936・63164 を作り直すと何になるか＋selftest
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
out = io.open('tmp/x1223/day/ochan_tiget_prev.txt', 'w', encoding='utf-8')
for a in (['tools/tiget_harvest.py', '--selftest'], ['tools/build_tiget_entries.py', '--selftest'],
          ['tools/heal_tiget.py', '--ids', '69070,63197,63936,63164']):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    out.write('=== %s rc=%d\n%s\n%s\n' % (' '.join(a), r.returncode, r.stdout[-6000:], r.stderr[-1500:]))
out.close()
print('ok')
