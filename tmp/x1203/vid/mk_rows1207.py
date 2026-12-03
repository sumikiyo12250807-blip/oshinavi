# -*- coding: utf-8 -*-
# 12/7(月)発売のまとめの行＝tmp/x1202/vid/rows1206.py を写す（日付・置き場所だけ替える）
import io, os, subprocess, sys
os.makedirs('C:/Users/user/oshinavi/tmp/x1203/vid', exist_ok=True)
s = io.open('C:/Users/user/oshinavi/tmp/x1202/vid/rows1206.py', encoding='utf-8').read()
for x, y in (("'2026-12-06'", "'2026-12-07'"), ("tmp/x1202/vid/", "tmp/x1203/vid/"), ("'rows1206_%s", "'rows1207_%s"), ('12/6(日)', '12/7(月)')):
    assert x in s, x
    s = s.replace(x, y)
p = 'C:/Users/user/oshinavi/tmp/x1203/vid/rows1207.py'
io.open(p, 'w', encoding='utf-8').write(s)
for g in ('owarai', 'jpop', 'idol,seiyu,anime'):
    r = subprocess.run([sys.executable, p, g], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(g, r.returncode, r.stderr[-500:])
