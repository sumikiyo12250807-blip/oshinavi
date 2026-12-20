# -*- coding: utf-8 -*-
# 12/24 試しの動画の「切り替えの途中」を止め絵で見る（お笑い＝チリン・すぽーん・電飾ぜんぶ／J-POP＝めくりの途中・ぶんちゃん・ララちゃん）
import subprocess, sys, os, io
V = 'C:/Users/user/oshinavi/tmp/video/'
for k, ts in (('o', '41.6,69.0,74.5,97.5'), ('p', '16.2,61.2,63.0,84.5')):
    env = dict(os.environ, PYTHONIOENCODING='utf-8', STILL_TS=ts)
    r = subprocess.run([sys.executable, V + 'render1224.py', k, 'still'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    print(k, r.returncode, r.stderr[-300:])
