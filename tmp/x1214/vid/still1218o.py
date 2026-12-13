# -*- coding: utf-8 -*-
# 12/18 お笑いの止め絵（扉が開く途中・めくりがめくれる途中・紙芝居を引き抜く途中・サビ・終わり）
import os, subprocess, sys
env = dict(os.environ, STILL_TS='0.6,28.3,33.0,60.0,85.0,110.0')
r = subprocess.run([sys.executable, '-X', 'utf8', 'C:/Users/user/oshinavi/tmp/video/render1218.py', 'o', 'still'], env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stderr[-2000:])
