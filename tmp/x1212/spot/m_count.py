# -*- coding: utf-8 -*-
# 振り分け済みで出演者が公演名のまま（M の型）を売り場ごとに数える（読むだけ）
import io, sys, collections, json
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
try:
    nocast = set(json.load(io.open('C:/Users/user/oshinavi/tools/artist_nocast.json', encoding='utf-8')))
except Exception:
    nocast = set()
c = collections.Counter(); ids = collections.defaultdict(list)
for e in E:
    if e.get('genre') == 'new' or (e.get('date') or '') < '2026-12-12':
        continue
    if (e.get('artist') or '').strip() == (e.get('name') or '').strip() and e['id'] not in nocast and str(e['id']) not in nocast:
        u = ' '.join(str(v) for v in (e.get('links') or {}).values() if v)
        v = 'pia' if 'pia.jp' in u else 'eplus' if 'eplus.jp' in u else 'tiget' if 'tiget' in u else 'other'
        c[v] += 1; ids[v].append(e['id'])
o = io.open('C:/Users/user/oshinavi/tmp/x1212/spot/m_count.txt', 'w', encoding='utf-8')
o.write('nocast %d\n%s\n' % (len(nocast), dict(c)))
for k, v in ids.items():
    o.write('%s %s\n' % (k, ','.join(map(str, v))))
o.close()
print('ok')
