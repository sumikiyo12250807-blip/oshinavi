# -*- coding: utf-8 -*-
# 12/10 の本番 2本を 1本ずつ書き出す（すちこ「いいわね　すっごくいい✨　本番を書き出して」12/6夕）
import subprocess, sys, time
R = 'C:/Users/user/oshinavi/tmp/video/'
for k in ('o', 'p'):
    print(time.strftime('%H:%M:%S'), k, '開始', flush=True)
    subprocess.run([sys.executable, '-X', 'utf8', R + 'render1210.py', k, 'full'])
print(time.strftime('%H:%M:%S'), 'おわり', flush=True)
