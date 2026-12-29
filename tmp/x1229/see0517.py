# -*- coding: utf-8 -*-
import collections, io, json, os, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
print('カード', len(E), '新着', sum(e['genre'] == 'new' for e in E))
print(io.open('tmp/x1229/ov_n/other_vendors.txt', encoding='utf-8').read())
p = 'tmp/x1229/ov_n/bleague.json.partial'
if os.path.exists(p):
    x = json.load(io.open(p, encoding='utf-8'))
    print('Bリーグ', {k: (len(v) if hasattr(v, '__len__') else v) for k, v in x.items()} if isinstance(x, dict) else len(x))
for f in ('tmp/x1228/ov_n/other_vendors.txt',):
    if os.path.exists(f): print('昨夜', [l for l in io.open(f, encoding='utf-8').read().splitlines() if 'bleague' in l][:6])
for s in json.load(io.open('tmp/x1229/extra_n/kk_built.json', encoding='utf-8'))['skipped']: print('・', s['name'][:70], '｜', s['why'][4:30], '｜', s['url'])
