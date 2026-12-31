# -*- coding: utf-8 -*-
import io, re, sys, json
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
R = 'C:/Users/user/oshinavi/'
E = {e['id']: e for e in C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())}
G = {}
for l in io.open(R + 'tmp/x1229/art29/cands.txt', encoding='utf-8').read().splitlines()[1:]:
    c = l.split('\t')
    e = E[int(c[1])]
    if re.search(r'fany|tiget|ticketpay|ticketdive', c[9]) or e['genre'] in ('sports', 'baseball', 'soccer', 'basketball'):
        continue
    st = sorted({t.get('startDate') for t in e['tickets'] if '2026-12-30' <= (t.get('startDate') or '') <= '2027-01-11'})
    n = sum(1 for t in e['tickets'] if t.get('startDate') in st)
    pref = len((e.get('prefecture') or '').split('・'))
    G.setdefault(e['genre'], []).append((-n, '%s %s｜%s｜%s｜%s｜発売%s ×%d' % (e['id'], (e.get('artist') or '')[:24], (e.get('name') or '')[:44], e.get('dateLabel', '')[:46], (e.get('venue') or '')[:18], ','.join(s[5:] for s in st), n)))
for g, v in sorted(G.items(), key=lambda x: -len(x[1])):
    print('##', g, len(v))
    for _, l in sorted(v)[:28]:
        print(l)
