# -*- coding: utf-8 -*-
# おっちゃんの 12/21 の報告の「先に直す5件」と追記の分のカードを探す
import io, json, sys
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
s = io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8').read()
_, _, E = C.locate(s)
Q = ['城田優', '空席禁止', 'おまえらにメリークリスマス', 'なんばグランド花月', 'ルミネ年末特別公演', 'ヨハンナ', 'miao']
out = io.open('C:/Users/user/oshinavi/tmp/x1221/ochan/find_1221.txt', 'w', encoding='utf-8')
for q in Q:
    hit = [e for e in E if q in (e.get('name') or '') + (e.get('artist') or '') and e.get('genre') != 'new']
    out.write('## %s %d\n' % (q, len(hit)))
    for e in hit[:6]:
        if q in ('なんばグランド花月', 'ルミネ年末特別公演') and not any('12/21' in (t.get('type') or '') or t.get('date', '').startswith('2026-12-21') for t in e.get('tickets') or []) and e.get('date') != '2026-12-21':
            continue
        out.write('id %s | %s | artist=%s | venue=%s | date=%s %s\n' % (e['id'], e.get('name'), (e.get('artist') or '')[:120], e.get('venue'), e.get('startDate'), e.get('date')))
        for t in (e.get('tickets') or [])[:12]:
            out.write('   - %s | %s | so=%s | %s\n' % (t.get('type'), t.get('date'), t.get('soldout'), (t.get('url') or '')[:90]))
out.close()
print('ok')
