# -*- coding: utf-8 -*-
# 12/4 夜の便＋夜通しの鎖（全部1本ずつ・push は push_pm04 の1回＝今日2回目）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1204/'
log = io.open(D + 'night_chain04.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
for f in ('night_1204.py', 'push_pm04.py', 'night_collect04.py', 'night_onsale04.py', 'overnight_1204.py', 'night_fany04.py', 'night_more04.py', 'pref04n.py'):
    if os.path.exists(D + f.replace('.py', '.cdone')):
        W(f + ' 済み＝飛ばす'); continue
    W(f + ' 開始')
    r = subprocess.run([sys.executable, D + f], env=env)
    W(f + ' rc=%d' % r.returncode)
    open(D + f.replace('.py', '.cdone'), 'w').write(str(r.returncode))
open(D + 'night_chain04.done', 'w').write('done')
W('おわり')
