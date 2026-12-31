# -*- coding: utf-8 -*-
# 1/5 発売の行を出す道具を写して回す（読むだけ）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
P, D = 'tmp/x1231/vid/', 'tmp/x0101/vid/'
for a, b in (('rows0104.py', 'rows0105.py'), ('rows0104_g.py', 'rows0105_g.py')):
    s = io.open(P + a, encoding='utf-8').read()
    s = s.replace('2027-01-04', '2027-01-05').replace('1/4', '1/5').replace('0104', '0105').replace('tmp/x1231/vid/', D)
    io.open(D + b, 'w', encoding='utf-8').write(s)
def run(a):
    r = subprocess.run([sys.executable, '-X', 'utf8'] + a, capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.stdout + r.stderr[-800:]
io.open(D + 'rows0105_all.txt', 'w', encoding='utf-8').write(run([D + 'rows0105.py']))
for g in ('owarai', 'jpop,rock,utaite', 'idol', 'seiyu,anime,vtuber,kpop,hiphop,jazz', 'event'):
    print(run([D + 'rows0105_g.py', g]))
    print('=====', g); print(io.open(D + 'rows0105_%s.txt' % g.replace(',', '_'), encoding='utf-8').read())
print(io.open(D + 'rows0105_all.txt', encoding='utf-8').read()[:300])
