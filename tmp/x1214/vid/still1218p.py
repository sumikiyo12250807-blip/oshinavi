# -*- coding: utf-8 -*-
# 12/18 J-POP の止め絵（丸い窓が開く途中・白黒で名前が灯る途中・白黒の終わり・カラーになった瞬間・サビ・終わり）
import os, subprocess, sys
env = dict(os.environ, STILL_TS='0.5,15.4,40.0,44.6,50.0,70.0')
r = subprocess.run([sys.executable, '-X', 'utf8', 'C:/Users/user/oshinavi/tmp/video/render1218.py', 'p', 'still'], env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stderr[-2000:])
