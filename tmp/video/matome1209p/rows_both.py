# -*- coding: utf-8 -*-
# 12/9 の2本の流れる字幕の行を いまの index.html から数え直す（たちは使わない＝rows_now.py が出演者を全員出す）
import io, subprocess, sys
V = 'C:/Users/user/oshinavi/tmp/video/'
out = io.open(V + 'matome1209p/rows_both.txt', 'w', encoding='utf-8')
for name, g in (('matome1209p', 'jpop,idol,seiyu,anime'), ('matome1209o', 'owarai')):
    r = subprocess.run([sys.executable, V + 'rows_now.py', name, '2026-12-09', g], capture_output=True, text=True, encoding='utf-8', errors='replace')
    out.write('== %s %s rc=%s\n%s\n%s\n' % (name, g, r.returncode, r.stdout, r.stderr[-800:]))
out.close()
print('ok')
