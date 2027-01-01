# 見本に使う本物のデータ：名前ごとの これから発売・販売中 の枠を 売り場つきで出す（読むだけ）
import sys, json, re, collections
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import build_artist_pages as B
from datetime import date
T = date(2027, 1, 1)
E = [e for e in B.A.extract_events_array('index.html') if e.get('verified') is True and e.get('genre') != 'new']
by = collections.defaultdict(list)
for e in E:
    rows = B.ticket_rows(e, T)
    if not rows or not B.cast_ok(e): continue
    for n in B.artist_names(e): by[n].append((e, rows))
reg = json.load(open('tools/artist_pages.json', encoding='utf-8'))
def pack(n):
    o = []
    for e, rows in by[n]:
        for k, st, t in rows:
            u = t.get('url') or B.A.buy_url(e)[0]
            o.append({'id': e['id'], 'name': e['name'], 'venue': e.get('venue') or '', 'pref': e.get('prefecture') or '', 'held': e.get('dateLabel') or e.get('date'), 'st': st, 'type': t.get('type') or '', 'sd': t.get('startDate'), 'd': t.get('date'), 'unk': bool(t.get('saleEndUnknown')), 'uso': bool(t.get('saleUntilSoldOut')), 'v': B.vendor_of(u), 'u': u})
    return sorted(o, key=lambda r: (r['sd'] if r['st'] == '発売前' else r['d']))
S = []
for n in by:
    p = pack(n); v = collections.Counter(r['v'] for r in p)
    if len([x for x in v if x != '売り場']) >= 3 and 8 <= len(p) <= 22 and any(r['st'] == '発売前' for r in p): S.append((len(v), len(p), n, dict(v)))
S.sort(key=lambda x: (-x[0], x[1])); print(len(S))
for s in S[:40]: print(s)
W = ['見取り図', 'COWCOW', 'きのホ。', 'sacra', 'サカナクション', '水谷豊', 'NMB48']
D = {n: {'num': reg.get(B.norm(n)), 'rows': pack(n)} for n in W}
for n in W: print(n, D[n]['num'], len(D[n]['rows']), [(r['st'], r['type'][:50], r['v']) for r in D[n]['rows'][:3]])
json.dump(D, open('tmp/x0101/council/mock_data.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
