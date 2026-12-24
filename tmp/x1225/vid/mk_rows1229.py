# -*- coding: utf-8 -*-
# 12/29(火)発売のまとめの行＝tmp/x1223/vid/rows1228.py を写す＋読みの表も写す＋行を一覧に＋新着に残っている 12/29 発売を数える
import io, os, shutil, subprocess, sys, json, glob, collections
os.chdir('C:/Users/user/oshinavi')
S, D = 'tmp/x1223/vid/', 'tmp/x1225/vid/'
s = io.open(S + 'rows1228.py', encoding='utf-8').read()
for x, y in (("'2026-12-28'", "'2026-12-29'"), ("'rows1228_%s", "'rows1229_%s"), ('12/28(月)', '12/29(火)'), ('tmp/x1223/vid/', D)):
    assert x in s, x
    s = s.replace(x, y)
io.open(D + 'rows1229.py', 'w', encoding='utf-8').write(s)
if not os.path.exists(D + 'readings.json'):
    shutil.copy(S + 'readings.json', D + 'readings.json')
for g in ('owarai', 'jpop', 'idol,seiyu,anime'):
    r = subprocess.run([sys.executable, D + 'rows1229.py', g], capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        print(g, r.stderr[-500:])
R = json.load(io.open(D + 'readings.json', encoding='utf-8'))
o = []
for f in sorted(glob.glob(D + 'rows1229_*.json')):
    rows = json.load(io.open(f, encoding='utf-8'))
    o.append('== %s %d' % (os.path.basename(f), len(rows)))
    for r in rows:
        a = r.get('artist', '')
        o.append('%s %s %s〔読み:%s〕 ｜%s%s ｜%s ｜%s' % (r['time'], r['ids'], a[:70], R.get(r['name'], '？'), r['pref'], r['pre'], r['event'][:40], (r.get('types') or [''])[0][:60]))
sys.path.insert(0, 'tools')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
o.append('== 新着に残っている 12/29 発売')
for e in E:
    if e.get('genre') == 'new' and any(t.get('startDate') == '2026-12-29' and '発売' in (t.get('type') or '') and not t.get('soldout') for t in e.get('tickets') or []):
        o.append('%s %s ｜%s ｜%s ｜%s' % (e['id'], (e.get('artist') or '')[:40], (e.get('name') or '')[:40], e.get('_genre') or e.get('_srcgenre'), e.get('prefecture')))
io.open(D + 'show_rows1229.txt', 'w', encoding='utf-8').write('\n'.join(o))
print('\n'.join(o))
