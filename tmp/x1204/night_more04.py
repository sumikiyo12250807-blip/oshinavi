# -*- coding: utf-8 -*-
# 12/4 夜通しに足す段（鎖の FANY のあと・県を写す前）＝今朝の売り場7つ（松竹・宝塚・チケットボード・ラグビー・チケットペイ・TIGET・Bリーグ）→ CoRich を1本ずつ
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1204/'
log = io.open(D + 'night_more04.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
for f in ('ov_night04.py', 'corich04.py'):
    if os.path.exists(D + f.replace('.py', '.mdone')):
        W(f + ' 済み＝飛ばす'); continue
    W(f + ' 開始')
    r = subprocess.run([sys.executable, D + f], env=env)
    W(f + ' rc=%d' % r.returncode)
    open(D + f.replace('.py', '.mdone'), 'w').write(str(r.returncode))
W('おわり')
