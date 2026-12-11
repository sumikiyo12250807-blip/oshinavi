# -*- coding: utf-8 -*-
# 12/11 抜き打ち：x1209 の sample.py と brief.md を今日の日付に写して回す
import io, os, subprocess, sys
R = 'C:/Users/user/oshinavi/tmp/'
os.makedirs(R + 'x1211/spot', exist_ok=True)
s = io.open(R + 'x1209/spot/sample.py', encoding='utf-8').read()
s = s.replace('12/9 抜き打ち', '12/11 抜き打ち').replace("TODAY = '2026-12-09'", "TODAY = '2026-12-11'").replace('x1209', 'x1211').replace('12092026', '12112026')
assert 'x1209' not in s and '12092026' not in s
io.open(R + 'x1211/spot/sample.py', 'w', encoding='utf-8').write(s)
b = io.open(R + 'x1209/spot/brief.md', encoding='utf-8').read().replace('12/9 抜き打ち', '12/11 抜き打ち').replace('x1209', 'x1211')
io.open(R + 'x1211/spot/brief.md', 'w', encoding='utf-8').write(b)
r = subprocess.run([sys.executable, R + 'x1211/spot/sample.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-200:], r.stderr[-500:])
