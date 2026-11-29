# -*- coding: utf-8 -*-
# 名前・会場・ジャンル・ぴあのリンク・枠（種類と締切）が全部同じカードの組を数える（見るだけ）
import io, os, sys, json
from collections import defaultdict
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
g = defaultdict(list)
for e in E:
    if not e.get('tickets'):
        continue
    k = json.dumps([e.get('name'), e.get('venue'), e.get('genre'), e.get('links') or {},
                    sorted([t.get('type') or '', t.get('date') or '', t.get('url') or ''] for t in e['tickets'])], ensure_ascii=False, sort_keys=True)
    g[k].append(e['id'])
o = io.open('tmp/x1129/dup_scan.txt', 'w', encoding='utf-8')
n = 0
for k, v in g.items():
    if len(v) > 1:
        n += 1
        o.write('%s ｜ %s\n' % (v, json.loads(k)[0]))
o.write('組 %d\n' % n)
o.close()
print(n)
