# -*- coding: utf-8 -*-
# 1/5 発売の行を短く並べる（読むだけ）
import glob, io, json, os, sys
os.chdir('C:/Users/user/oshinavi/tmp/x0101/vid'); sys.stdout.reconfigure(encoding='utf-8')
import subprocess
for g in ('owarai', 'jpop,rock,utaite', 'idol', 'seiyu,anime,vtuber,kpop,hiphop,jazz', 'event'):
    f = 'rows0105_%s.json' % g.replace(',', '_')
    if not os.path.exists(f):
        r = subprocess.run([sys.executable, '-X', 'utf8', 'rows0105_g.py', g], capture_output=True)
        print(g, 'rc', r.returncode, r.stderr.decode('utf-8', 'replace')[-300:])
    R = json.load(io.open(f, encoding='utf-8'))
    print('=====', g, len(R))
    if g == 'owarai':
        print('10:00 …', '／'.join('%s(%s)' % (r['name'], r['pref'].replace('・', ',')) for r in R if r['time'] == '10:00' and not r['pre'] and ' ' not in r['name']))
        R = [r for r in R if r['time'] != '10:00' or r['pre']]
    for r in R:
        print(r['time'], r['name'][:40], '／', r['pref'], r['pre'], '｜', r['genre'], r['ids'][:4], r['event'][:40], '｜', r['types'][0][:60])
