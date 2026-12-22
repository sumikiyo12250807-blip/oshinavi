# -*- coding: utf-8 -*-
# 12/26(土)発売のまとめの行＝tmp/x1221/vid/rows1225.py を写す（日付・置き場所だけ替える）＋行を一覧に
import io, os, shutil, subprocess, sys, json, glob
D = 'C:/Users/user/oshinavi/tmp/x1222/vid/'
os.makedirs(D, exist_ok=True)
s = io.open('C:/Users/user/oshinavi/tmp/x1221/vid/rows1225.py', encoding='utf-8').read()
for x, y in (("'2026-12-25'", "'2026-12-26'"), ("tmp/x1221/vid/", "tmp/x1222/vid/"), ("'rows1225_%s", "'rows1226_%s")):
    assert x in s, x
    s = s.replace(x, y)
s = s.replace('12/25(金)', '12/26(土)')
p = D + 'rows1226.py'
io.open(p, 'w', encoding='utf-8').write(s)
shutil.copy('C:/Users/user/oshinavi/tmp/x1221/vid/readings.json', D + 'readings.json')
o = io.open(D + 'mk_rows1226.txt', 'w', encoding='utf-8')
for g in ('owarai', 'jpop', 'idol,seiyu,anime'):
    r = subprocess.run([sys.executable, p, g], capture_output=True, text=True, encoding='utf-8', errors='replace', cwd='C:/Users/user/oshinavi')
    o.write('%s %s\n%s\n%s\n' % (g, r.returncode, r.stdout[-3000:], r.stderr[-500:]))
o.close()
o = io.open(D + 'show_rows1226.txt', 'w', encoding='utf-8')
R = json.load(io.open(D + 'readings.json', encoding='utf-8'))
for f in sorted(glob.glob(D + 'rows1226_*.json')):
    rows = json.load(io.open(f, encoding='utf-8'))
    o.write('== %s %d\n' % (f.replace('\\', '/').rsplit('/', 1)[-1], len(rows)))
    for r in rows:
        a = r.get('artist', '')
        o.write('%s %s %s〔読み:%s〕 ｜%s%s ｜%s ｜%s\n' % (r['time'], r['ids'], a, R.get(a, '？'), r['pref'], r['pre'], r['event'][:40], (r.get('types') or [''])[0][:60]))
print('ok')
