# -*- coding: utf-8 -*-
# 1/3 発売の行を出す＋道具を 1/3 用に写す（読むだけ）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
D = 'tmp/x1230/vid/'
s = io.open('tmp/x1229/vid/rows0102.py', encoding='utf-8').read()
s = s.replace('1/2(?', '1/3(?').replace('2027-01-02', '2027-01-03').replace('1/2 発売', '1/3 発売')
io.open(D + 'rows0103.py', 'w', encoding='utf-8').write(s)
r = io.open('tmp/x1229/vid/rows0102_g.py', encoding='utf-8').read()
r = r.replace('2027-01-02', '2027-01-03').replace('1/2(土)', '1/3(日)').replace('rows0102', 'rows0103').replace('tmp/x1229/vid/', D)
io.open(D + 'rows0103_g.py', 'w', encoding='utf-8').write(r)
p = subprocess.run([sys.executable, '-X', 'utf8', D + 'rows0103.py'], capture_output=True, text=True, encoding='utf-8'); print(p.stdout, p.stderr[-500:])
for g in ('owarai', 'jpop,rock,utaite', 'idol', 'seiyu,anime,vtuber'):
    p = subprocess.run([sys.executable, '-X', 'utf8', D + 'rows0103_g.py', g], capture_output=True, text=True, encoding='utf-8')
    print('#####', g, p.returncode, p.stderr[-300:]); print(io.open(D + 'rows0103_%s.txt' % g.replace(',', '_'), encoding='utf-8').read())
