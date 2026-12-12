# -*- coding: utf-8 -*-
# 12/16(水)発売のまとめの行＝tmp/x1211/vid/rows1215.py を写す（日付・置き場所だけ替える）
import io, os, shutil, subprocess, sys
os.makedirs('C:/Users/user/oshinavi/tmp/x1212/vid', exist_ok=True)
s = io.open('C:/Users/user/oshinavi/tmp/x1211/vid/rows1215.py', encoding='utf-8').read()
for x, y in (("'2026-12-15'", "'2026-12-16'"), ("tmp/x1211/vid/", "tmp/x1212/vid/"), ("'rows1215_%s", "'rows1216_%s"), ('12/15(火)', '12/16(水)')):
    assert x in s, x
    s = s.replace(x, y)
p = 'C:/Users/user/oshinavi/tmp/x1212/vid/rows1216.py'
io.open(p, 'w', encoding='utf-8').write(s)
shutil.copy('C:/Users/user/oshinavi/tmp/x1211/vid/readings.json', 'C:/Users/user/oshinavi/tmp/x1212/vid/readings.json')
o = io.open('C:/Users/user/oshinavi/tmp/x1212/vid/mk_rows1216.txt', 'w', encoding='utf-8')
for g in ('owarai', 'jpop', 'idol,seiyu,anime'):
    r = subprocess.run([sys.executable, p, g], capture_output=True, text=True, encoding='utf-8', errors='replace')
    o.write('%s %s %s %s\n' % (g, r.returncode, r.stdout[-300:], r.stderr[-500:]))
