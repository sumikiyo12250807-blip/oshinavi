# -*- coding: utf-8 -*-
# 12/6 夜の便＋夜通しの鎖（全部1本ずつ・push は push_pm06 の1回＝今日2回目）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1206/'
log = io.open(D + 'night_chain06.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
for f in ('night_1206.py', 'push_pm06.py', 'night_collect06.py', 'night_onsale06.py', 'overnight_1206.py', 'night_fany06.py', 'night_more06.py', 'pref06n.py'):
    if os.path.exists(D + f.replace('.py', '.cdone')):
        W(f + ' 済み＝飛ばす'); continue
    W(f + ' 開始')
    r = subprocess.run([sys.executable, D + f], env=env)
    W(f + ' rc=%d' % r.returncode)
    open(D + f.replace('.py', '.cdone'), 'w').write(str(r.returncode))
open(D + 'night_chain06.done', 'w').write('done')
W('おわり')
