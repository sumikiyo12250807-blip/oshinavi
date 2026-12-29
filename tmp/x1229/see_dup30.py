# -*- coding: utf-8 -*-
import io, os, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
by = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
for g in ((74036, 61364), (74037, 43233), (74042, 73504), (74035, 64941, 73816), (74041, 38688, 25268, 39366), (74044, 38721, 43607), (74043, 51604)):
    print('━━━━')
    for i in g:
        e = by[i]; print('■', i, e['genre'], e['name'][:40], '｜', e['dateLabel'], '｜', e['venue'][:150], '｜', {k: v for k, v in e['links'].items() if v and k in ('pia', 'eplus', 'rakuten', 'official')})
        for t in e['tickets']: print('    ', t['type'], t['date'], t.get('startDate', ''), '売切' if t.get('soldout') else '', (t.get('url') or '').replace('https://', '')[-60:])
