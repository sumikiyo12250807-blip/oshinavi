# -*- coding: utf-8 -*-
# 12/18 発売のまとめ2本の流れる字幕の行を、いまの index.html から数える（tmp/x1213/vid/rows1217_run.py の写し）
#  J-POP の歌にはアイドルを入れなかったが、流れる字幕は昨日までと同じく J-POP＋アイドルの行を全部出す（推しを探す動画）
import os, subprocess, sys, io
sys.stdout.reconfigure(encoding='utf-8')
V = 'C:/Users/user/oshinavi/tmp/video/'
out = io.open('C:/Users/user/oshinavi/tmp/x1214/vid/rows1218_run.txt', 'w', encoding='utf-8')
for name, g in (('matome1218o', 'owarai'), ('matome1218p', 'jpop,idol')):
    os.makedirs(V + name, exist_ok=True)
    r = subprocess.run([sys.executable, V + 'rows_now.py', name, '2026-12-18', g], capture_output=True, text=True, encoding='utf-8', errors='replace')
    out.write('== %s %s rc=%d\n%s\n%s\n' % (name, g, r.returncode, r.stdout, r.stderr[-800:]))
out.close()
print('ok')
