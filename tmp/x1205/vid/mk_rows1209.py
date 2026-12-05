# -*- coding: utf-8 -*-
# 12/9(水)発売のまとめの行＝tmp/x1204/vid/rows1208.py を写す（日付・置き場所だけ替える）
import io, os, subprocess, sys
os.makedirs('C:/Users/user/oshinavi/tmp/x1205/vid', exist_ok=True)
s = io.open('C:/Users/user/oshinavi/tmp/x1204/vid/rows1208.py', encoding='utf-8').read()
for x, y in (("'2026-12-08'", "'2026-12-09'"), ("tmp/x1204/vid/", "tmp/x1205/vid/"), ("'rows1208_%s", "'rows1209_%s"), ('12/8(火)', '12/9(水)')):
    assert x in s, x
    s = s.replace(x, y)
p = 'C:/Users/user/oshinavi/tmp/x1205/vid/rows1209.py'
io.open(p, 'w', encoding='utf-8').write(s)
for g in ('owarai', 'jpop', 'idol,seiyu,anime'):
    r = subprocess.run([sys.executable, p, g], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(g, r.returncode, r.stderr[-500:])
