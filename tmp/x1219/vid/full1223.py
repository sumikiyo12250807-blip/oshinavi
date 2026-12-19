# -*- coding: utf-8 -*-
# 12/23 まとめ2本の本番の書き出し（すちこ「動画とってもいい内容で良かったわ」）＝重いので1本ずつ（お笑い o → J-POP p）
import subprocess, sys, time, io
L = io.open('C:/Users/user/oshinavi/tmp/x1219/vid/full1223.txt', 'a', encoding='utf-8')
for k in ('o', 'p'):
    t = time.time()
    r = subprocess.run([sys.executable, 'C:/Users/user/oshinavi/tmp/video/render1223.py', k, 'full'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    L.write('%s %s rc=%d %.0f秒\n%s\n%s\n' % (time.strftime('%H:%M:%S'), k, r.returncode, time.time() - t, r.stdout[-1500:], r.stderr[-1500:])); L.flush()
L.write('おわり\n')
