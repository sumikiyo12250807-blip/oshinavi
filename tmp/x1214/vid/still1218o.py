# -*- coding: utf-8 -*-
# 12/18 お笑いの止め絵（筋書きのある紙芝居12枚＋読み札の確かめ）
import os, subprocess, sys
env = dict(os.environ, STILL_TS='5.0,22.0,45.0,62.0,92.0,112.0')
r = subprocess.run([sys.executable, '-X', 'utf8', 'C:/Users/user/oshinavi/tmp/video/render1218.py', 'o', 'still'], env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stderr[-2000:])
