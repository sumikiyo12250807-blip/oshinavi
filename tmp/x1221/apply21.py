# -*- coding: utf-8 -*-
# 12/21 朝の当てる段（1本ずつ）：del_run → heal_apply21
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1221/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
log = io.open(D + 'apply21.txt', 'a', encoding='utf-8')
for f in ('del_run.py', 'heal_apply21.py'):
    log.write(time.strftime('%H:%M:%S ') + f + ' 開始\n'); log.flush()
    r = subprocess.run([sys.executable, D + f], env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
    log.write(time.strftime('%H:%M:%S ') + f + ' rc=%d %s\n' % (r.returncode, r.stderr[-500:])); log.flush()
io.open(D + 'apply21.done', 'w').write('done')
