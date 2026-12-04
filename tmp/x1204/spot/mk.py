# -*- coding: utf-8 -*-
# 12/4 抜き打ち：12/3 の sample.py と brief.md を写して日付と seed だけ替える → 抽出まで回す
import io, os, subprocess, sys
R = 'C:/Users/user/oshinavi/tmp/'
os.makedirs(R + 'x1204/spot', exist_ok=True)
s = io.open(R + 'x1203/spot/sample.py', encoding='utf-8').read()
s = s.replace('12/3 抜き打ち', '12/4 抜き打ち').replace('seed 12032026', 'seed 12042026').replace("TODAY = '2026-12-03'", "TODAY = '2026-12-04'")
s = s.replace('random.seed(12032026)', 'random.seed(12042026)').replace('x1203/spot', 'x1204/spot')
assert 'x1203' not in s and '12032026' not in s
io.open(R + 'x1204/spot/sample.py', 'w', encoding='utf-8').write(s)
b = io.open(R + 'x1203/spot/brief.md', encoding='utf-8').read()
b = b.replace('12/3 抜き打ち', '12/4 抜き打ち').replace('x1203', 'x1204')
io.open(R + 'x1204/spot/brief.md', 'w', encoding='utf-8').write(b)
r = subprocess.run([sys.executable, R + 'x1204/spot/sample.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
io.open(R + 'x1204/spot/mk.txt', 'w', encoding='utf-8').write('%d\n%s\n%s' % (r.returncode, r.stdout, r.stderr[-1500:]))
print(r.returncode)
