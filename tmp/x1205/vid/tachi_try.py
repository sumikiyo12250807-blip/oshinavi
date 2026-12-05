# -*- coding: utf-8 -*-
# 直した rows_now.py を 12/9 のお笑い・J-POP で試す（試し用のフォルダ）
import io, os, subprocess, sys
V = 'C:/Users/user/oshinavi/tmp/video/'
o = io.open('C:/Users/user/oshinavi/tmp/x1205/vid/tachi_try.txt', 'w', encoding='utf-8')
for nm, g in (('try1209o', 'owarai'), ('try1209p', 'jpop,idol,seiyu,anime')):
    os.makedirs(V + nm, exist_ok=True)
    r = subprocess.run([sys.executable, V + 'rows_now.py', nm, '2026-12-09', g], capture_output=True, text=True, encoding='utf-8', errors='replace')
    o.write('=== %s rc=%d\n%s\n%s\n' % (nm, r.returncode, r.stdout, r.stderr[-1500:]))
o.close()
