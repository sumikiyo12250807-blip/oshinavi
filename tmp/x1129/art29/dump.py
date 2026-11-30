# -*- coding: utf-8 -*-
# 11/29 記事3本の登録（同じ公演の別カードも含む）を dump.txt に（x1128/art28/dump.py の形）
import io, json, sys, re
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
KEYS = {'thisislast': (r'This is LAST', None), 'ngk': (r'^本公演', 'なんばグランド花月'), 'musiclane': (r'Music Lane', None)}
out = io.open('C:/Users/user/oshinavi/tmp/x1129/art29/dump.txt', 'w', encoding='utf-8')
for k, (pat, venue) in KEYS.items():
    hit = [e for e in E if re.search(pat, (e.get('name') or '')) or (not venue and re.search(pat, e.get('artist') or ''))]
    if venue:
        hit = [e for e in hit if e.get('venue') == venue and (e.get('date') or '') >= '2027-02-01' and (e.get('date') or '') <= '2027-02-28']
    out.write('##### %s %d枚\n' % (k, len(hit)))
    for e in hit:
        out.write(json.dumps({kk: e.get(kk) for kk in ('id', 'genre', 'name', 'artist', 'venue', 'prefecture', 'date', 'dateLabel', 'links', 'tickets', 'price')}, ensure_ascii=False) + '\n')
out.close()
print('ok')
