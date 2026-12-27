# -*- coding: utf-8 -*-
# 今のカードを全文で見る（読むだけ）。使い方: cards.py id,id ... / 語 語
import io, json, os, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
t = io.open('index.html', encoding='utf-8', newline='').read(); s, e_, E = C.locate(t)
ids = set(); words = []
for a in sys.argv[1:]:
    if a.replace(',', '').isdigit(): ids |= set(map(int, a.split(',')))
    else: words.append(a)
for e in E:
    j = json.dumps(e, ensure_ascii=False)
    if e['id'] in ids or any(w in j for w in words):
        L = {k: v for k, v in e['links'].items() if v and k != 'amazon'}
        print('\n#', e['id'], '|', e['name'], '|', e['artist'][:400], '|', e['date'], '|', e['dateLabel'], '|', e['venue'], '|', e['prefecture'], '|', e['genre'], '|', L)
        print('  他:', {k: v for k, v in e.items() if k not in ('id', 'name', 'artist', 'date', 'dateLabel', 'venue', 'prefecture', 'genre', 'links', 'tickets', 'price', 'verified', 'verifiedAt')})
        for k in e['tickets']: print('  -', k)
