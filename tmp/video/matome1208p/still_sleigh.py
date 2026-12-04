# -*- coding: utf-8 -*-
# 12/8 J-POP：そりの場面の止め絵（83.5秒から）
import os, subprocess, sys
env = dict(os.environ, STILL_TS='82.0,84.2,85.3,87.0,89.0')
r = subprocess.run([sys.executable, 'C:/Users/user/oshinavi/tmp/video/render1208.py', 'p', 'still'], env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
import io
io.open('C:/Users/user/oshinavi/tmp/video/matome1208p/still_sleigh.txt', 'w', encoding='utf-8').write('%s\n%s\n%s' % (r.returncode, r.stdout[-800:], r.stderr[-2500:]))
print(r.returncode)
