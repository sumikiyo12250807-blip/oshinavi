# -*- coding: utf-8 -*-
# 読むだけ：12/30 発売の枠を全部（新着も）ジャンルつきで並べる
import io, os, re, sys, json
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
R = json.load(io.open('tmp/x1225/vid/readings.json', encoding='utf-8'))
print('読み', len(R)); L = []
for e in E:
    g = [e['genre'], e.get('_genre')] + list(e.get('extraGenres') or [])
    for t in e['tickets']:
        if t.get('startDate') != '2026-12-30' or t.get('soldout') or t.get('saleEnded'):
            continue
        if any(x in ('owarai', 'jpop', 'rock', 'idol', 'anime', 'seiyuu', 'enka', 'hiphop', 'vtuber', 'youtuber', 'kpop', 'rakugo') or str(x).startswith('ticketdive') for x in g):
            m = re.search(r'(\d{1,2}:\d{2})\s*発売', t['type'])
            L.append((m.group(1).zfill(5) if m else '?', e['id'], '/'.join(str(x) for x in g if x), e['artist'][:60], e['name'][:45], e['prefecture'], t['type']))
for x in sorted(L):
    print(' ｜'.join(map(str, x)))
names = {p.strip() for x in L for p in re.split('[／、]', x[3])}
print('読みのある名前', {n: R[n] for n in names if n in R})
