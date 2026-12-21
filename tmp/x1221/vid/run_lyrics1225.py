# -*- coding: utf-8 -*-
# 歌詞の道具を作り直して回し、突き合わせの結果と歌詞2本を見せる
import subprocess, sys, io
D = 'C:/Users/user/oshinavi/tmp/x1221/vid/'
for f in ('mk_lyrics1225.py', 'lyrics1225.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', D + f], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(f, r.returncode, r.stdout.strip(), r.stderr[-800:])
for f in ('lyrics1225_check.txt', 'suno_owarai_1225j.txt', 'suno_jpop_1225j.txt'):
    print('=====', f)
    print(io.open(D + f, encoding='utf-8').read())
