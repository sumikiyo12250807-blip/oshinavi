# -*- coding: utf-8 -*-
# 12/19(土)発売のまとめの行＝tmp/x1214/vid/rows1218.py を写す（日付・置き場所だけ替える）
import io, os, shutil, subprocess, sys
os.makedirs('C:/Users/user/oshinavi/tmp/x1215/vid', exist_ok=True)
s = io.open('C:/Users/user/oshinavi/tmp/x1214/vid/rows1218.py', encoding='utf-8').read()
for x, y in (("'2026-12-18'", "'2026-12-19'"), ("tmp/x1214/vid/", "tmp/x1215/vid/"), ("'rows1218_%s", "'rows1219_%s"), ('12/18(金)', '12/19(土)')):
    assert x in s, x
    s = s.replace(x, y)
p = 'C:/Users/user/oshinavi/tmp/x1215/vid/rows1219.py'
io.open(p, 'w', encoding='utf-8').write(s)
shutil.copy('C:/Users/user/oshinavi/tmp/x1214/vid/readings.json', 'C:/Users/user/oshinavi/tmp/x1215/vid/readings.json')
o = io.open('C:/Users/user/oshinavi/tmp/x1215/vid/mk_rows1219.txt', 'w', encoding='utf-8')
for g in ('owarai', 'jpop', 'idol,seiyu,anime'):
    r = subprocess.run([sys.executable, p, g], capture_output=True, text=True, encoding='utf-8', errors='replace')
    o.write('%s %s %s %s\n' % (g, r.returncode, r.stdout[-300:], r.stderr[-500:]))
print('ok')
