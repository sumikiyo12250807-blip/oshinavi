# -*- coding: utf-8 -*-
# 12/18 すちこ「カメラの黒い楕円に頭がかかる・5ミリ下げて」＝2本を SHIFT_Y=70 で書き出し直す（お笑い→J-POP の順・1本ずつ）
import subprocess, sys
for f in ('redo_o1222.py', 'redo_p1222.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', 'C:/Users/user/oshinavi/tmp/x1218/vid/' + f])
    print(f, 'rc', r.returncode, flush=True)
r = subprocess.run([sys.executable, '-X', 'utf8', 'C:/Users/user/oshinavi/tmp/x1218/vid/chk_full1222.py'])
print('chk rc', r.returncode)
