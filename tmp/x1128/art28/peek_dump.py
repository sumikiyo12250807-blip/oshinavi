# -*- coding: utf-8 -*-
# dump.txt を短く読む（歌舞伎は枚数が多いので3枚まで＋公演日の一覧）
import io, json
L = io.open('C:/Users/user/oshinavi/tmp/x1128/art28/dump.txt', encoding='utf-8').read().splitlines()
out = io.open('C:/Users/user/oshinavi/tmp/x1128/art28/peek_dump.txt', 'w', encoding='utf-8')
cur, n, dates = None, 0, []
for l in L:
    if l.startswith('#####'):
        if dates:
            out.write('  公演日 %s\n' % sorted(set(dates)))
        out.write(l + '\n'); cur = l; n = 0; dates = []; continue
    e = json.loads(l); n += 1; dates.append(e['date'])
    if 'kotobuki' in cur and n > 3:
        continue
    out.write('  %s %s %s | %s | %s | %s\n' % (e['id'], e['genre'], e['name'][:50], e['venue'], e['dateLabel'], json.dumps(e['links'], ensure_ascii=False)[:200]))
    for t in e['tickets'][:6]:
        out.write('    - %s %s\n' % (t.get('type'), (t.get('url') or '')[:80]))
if dates:
    out.write('  公演日 %s\n' % sorted(set(dates)))
out.close()
print('ok')
