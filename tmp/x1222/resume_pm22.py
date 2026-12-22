# -*- coding: utf-8 -*-
# 12/22 15:0x メモリ不足で3本（動画の大きい版・昼の便の続き・昼の集めの鎖）がまとめて止められた＝鍵は空・index.html は書きかけなし
#  → 1本ずつ順番に回し直す（同時に回さない）：full1226 → noon22_after（e+ の照合から）→ day_chain22（済みの段は .cdone で飛ばす）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
log = io.open('tmp/x1222/resume_pm22.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
for f in ('tmp/x1222/vid/full1226.py', 'tmp/x1222/noon22_after.py', 'tmp/x1222/day_chain22.py'):
    W(f + ' 開始')
    r = subprocess.run([sys.executable, '-X', 'utf8', f], env=env)
    W(f + ' rc=%d' % r.returncode)
W('おわり')
