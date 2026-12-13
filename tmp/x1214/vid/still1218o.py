# -*- coding: utf-8 -*-
# 12/18 お笑いの止め絵（紙芝居を曲の終わりまで伸ばした確かめ＝終わり近く 105・112・117・119.5 を見る）
import os, subprocess, sys
env = dict(os.environ, STILL_TS='0.6,60.0,105.0,112.0,117.0,119.5')
r = subprocess.run([sys.executable, '-X', 'utf8', 'C:/Users/user/oshinavi/tmp/video/render1218.py', 'o', 'still'], env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stderr[-2000:])
