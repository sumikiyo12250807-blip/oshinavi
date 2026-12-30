# CoRich のカードと、同じ売り場番号を持つ別カードを並べて見る（見るだけ）
import io, json, sys
R = 'C:/Users/user/oshinavi/'; sys.path.insert(0, R + 'tools')
import compact_events as C
E = {e['id']: e for e in C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())}
P = [(64755, 4244), (64775, 53900), (64775, 54098), (64841, 59119), (64852, 30902), (64865, 52408), (64893, 41858), (65399, 55430), (65399, 58993), (65405, 59198), (65408, 65168), (67958, 67211), (69582, 69208), (70350, 68487), (72984, 44159), (72995, 45469), (73807, 57032), (73809, 23568)]
w = set()
for a in json.load(io.open(R + 'tools/pickup_articles.json', encoding='utf-8'))['articles']: w.update(a.get('watch') or [])
seen = set()
for a, b in P:
    print('=' * 60)
    for i in (a, b):
        e = E[i]
        if i in seen: print(i, '（前に出た）'); continue
        seen.add(i)
        print(i, e['name'], '｜', e['dateLabel'], '｜', e['venue'], '｜', e['prefecture'], '｜', e['genre'], e.get('extraGenres'), '記事' if i in w else '')
        print('   出演', (e.get('artist') or '')[:140], '／ 副題', e.get('_subtitle'))
        print('   links', {k: v for k, v in e['links'].items() if v and 'amazon' not in k}, 'other', [o['url'] for o in e.get('_otherVendors') or []])
        ts = e['tickets']
        for t in ts[:7]: print('   -', t['type'], t.get('startDate') or '', t['date'], '売切' if t.get('soldout') else '', (t.get('url') or '')[-45:])
        if len(ts) > 7: print('   … 全', len(ts))
