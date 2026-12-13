# -*- coding: utf-8 -*-
# 12/17(木)発売のまとめの行＝tmp/x1212/vid/rows1216.py を写す（日付・置き場所だけ替える）
import io, os, shutil, subprocess, sys
os.makedirs('C:/Users/user/oshinavi/tmp/x1213/vid', exist_ok=True)
s = io.open('C:/Users/user/oshinavi/tmp/x1212/vid/rows1216.py', encoding='utf-8').read()
for x, y in (("'2026-12-16'", "'2026-12-17'"), ("tmp/x1212/vid/", "tmp/x1213/vid/"), ("'rows1216_%s", "'rows1217_%s"), ('12/16(水)', '12/17(木)')):
    assert x in s, x
    s = s.replace(x, y)
p = 'C:/Users/user/oshinavi/tmp/x1213/vid/rows1217.py'
io.open(p, 'w', encoding='utf-8').write(s)
shutil.copy('C:/Users/user/oshinavi/tmp/x1212/vid/readings.json', 'C:/Users/user/oshinavi/tmp/x1213/vid/readings.json')
o = io.open('C:/Users/user/oshinavi/tmp/x1213/vid/mk_rows1217.txt', 'w', encoding='utf-8')
for g in ('owarai', 'jpop', 'idol,seiyu,anime'):
    r = subprocess.run([sys.executable, p, g], capture_output=True, text=True, encoding='utf-8', errors='replace')
    o.write('%s %s %s %s\n' % (g, r.returncode, r.stdout[-300:], r.stderr[-500:]))
