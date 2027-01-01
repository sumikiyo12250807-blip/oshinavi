# -*- coding: utf-8 -*-
# 1/6 発売の行を出す道具を写して回す（読むだけ）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
P, D = 'tmp/x0101/vid/', 'tmp/x0102/vid/'
for a, b in (('rows0105_g.py', 'rows0106_g.py'),):
    s = io.open(P + a, encoding='utf-8').read()
    s = s.replace('2027-01-05', '2027-01-06').replace('1/5', '1/6').replace('0105', '0106').replace(P, D)
    io.open(D + b, 'w', encoding='utf-8').write(s)
for g in ('owarai', 'jpop,rock,utaite', 'idol', 'seiyu,anime,vtuber,kpop,hiphop,jazz'):
    r = subprocess.run([sys.executable, '-X', 'utf8', D + 'rows0106_g.py', g], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('=====', g, r.returncode, r.stderr[-400:])
    for l in io.open(D + 'rows0106_%s.txt' % g.replace(',', '_'), encoding='utf-8').read().split('\n'):
        print(l[:210])
