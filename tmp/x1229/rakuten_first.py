# -*- coding: utf-8 -*-
# 12/29 5:2x 火曜はぴあが 5:30 までメンテナンス＝鎖の順番だと楽天が 6:10 の止めにかかる → 先に回して印を付ける（鎖は印を見て飛ばす）
import os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
cd = 'tmp/x1228/night_extra28_rakuten.cdone'
if os.path.exists(cd) or 'night_extra28.py rakuten 開始' in open('tmp/x1228/night_chain28.txt', encoding='utf-8').read():
    print('もう始まっている＝何もしない'); sys.exit(0)
r = subprocess.run([sys.executable, 'tmp/x1228/night_extra28.py', 'rakuten'], env=dict(os.environ, PYTHONIOENCODING='utf-8'))
open(cd, 'w').write(str(r.returncode))
print('rc', r.returncode)
