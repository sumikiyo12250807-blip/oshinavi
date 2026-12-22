# -*- coding: utf-8 -*-
# 12/26 まとめの背景2本を1本ずつ作る
import subprocess, sys
for p in ('C:/Users/user/oshinavi/tmp/video/matome1226o/mk_bg_dust.py', 'C:/Users/user/oshinavi/tmp/video/matome1226p/mk_bg_travel.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', p], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(p[-20:], r.returncode, r.stdout.strip(), r.stderr[-300:])
