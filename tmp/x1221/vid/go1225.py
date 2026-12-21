# -*- coding: utf-8 -*-
# 12/25 まとめ2本：曲が入った（お笑い 7b14c1e1・J-POP f0e80b47）→ run1225（背景・止め絵）→ trial1225（試し動画2本・1本ずつ）
import subprocess, sys
X = 'C:/Users/user/oshinavi/tmp/x1221/vid/'
for f in ('run1225.py', 'trial1225.py'):
    r = subprocess.run([sys.executable, X + f], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(f, r.returncode, r.stdout[-300:], r.stderr[-800:])
