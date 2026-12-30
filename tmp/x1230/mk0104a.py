# -*- coding: utf-8 -*-
# 1/4 発売の行を出す＋道具を 1/4 用に写す（読むだけ・書く先は tmp/x1231/vid）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
P, D = 'tmp/x1230/vid/', 'tmp/x1231/vid/'
os.makedirs(D, exist_ok=True)
s = io.open(P + 'rows0103.py', encoding='utf-8').read().replace('1/3(?', '1/4(?').replace('2027-01-03', '2027-01-04').replace('1/3 発売', '1/4 発売')
io.open(D + 'rows0104.py', 'w', encoding='utf-8').write(s)
r = io.open(P + 'rows0103_g.py', encoding='utf-8').read().replace('2027-01-03', '2027-01-04').replace('1/3(日)', '1/4(月)').replace('rows0103', 'rows0104').replace(P, D)
io.open(D + 'rows0104_g.py', 'w', encoding='utf-8').write(r)
p = subprocess.run([sys.executable, '-X', 'utf8', D + 'rows0104.py'], capture_output=True, text=True, encoding='utf-8')
print(p.stdout[:400], p.stderr[-500:]); io.open(D + 'rows0104_all.txt', 'w', encoding='utf-8').write(p.stdout)
for g in ('owarai', 'jpop,rock,utaite', 'idol', 'seiyu,anime,vtuber,kpop,hiphop,jazz', 'event'):
    p = subprocess.run([sys.executable, '-X', 'utf8', D + 'rows0104_g.py', g], capture_output=True, text=True, encoding='utf-8')
    print('#####', g, p.returncode, p.stderr[-300:]); print(io.open(D + 'rows0104_%s.txt' % g.replace(',', '_'), encoding='utf-8').read())
