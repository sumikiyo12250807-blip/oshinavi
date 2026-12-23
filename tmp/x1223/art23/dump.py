# -*- coding: utf-8 -*-
# 12/23 記事3本の登録を dump.txt（1行1カード）と peek.txt（読みやすい形）に（x1222/art22/dump.py の写し）
import io, json, sys, re
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
D = 'C:/Users/user/oshinavi/tmp/x1223/art23/'
KEYS = {'fukuyamaaoi': r'福山蒼井|福山潤.*蒼井翔太', 'kanpei': r'新喜劇出前ツアー', 'doublehigashi': r'ダブルヒガシ'}
out = io.open(D + 'dump.txt', 'w', encoding='utf-8')
pk = io.open(D + 'peek.txt', 'w', encoding='utf-8')
cnt = []
for k, pat in KEYS.items():
    hit = [e for e in E if e.get('genre') != 'new' and re.search(pat, (e.get('name') or '') + ' ' + (e.get('artist') or ''))]
    cnt.append('%s %d' % (k, len(hit)))
    out.write('##### %s %d枚\n' % (k, len(hit)))
    pk.write('##### %s %d枚\n' % (k, len(hit)))
    for e in hit:
        out.write(json.dumps({kk: e.get(kk) for kk in ('id', 'genre', 'name', 'artist', 'venue', 'prefecture', 'date', 'endDate', 'dateLabel', 'links', 'tickets', 'price')}, ensure_ascii=False) + '\n')
        pk.write('%s | %s | %s | %s | %s %s | %s〜%s\n' % (e['id'], e.get('genre'), e.get('name'), (e.get('artist') or '')[:200], e.get('prefecture'), e.get('venue'), e.get('date'), e.get('endDate') or ''))
        for t in e.get('tickets') or []:
            pk.write('    %s〜%s %s %s %s\n' % (t.get('startDate'), t.get('date'), t.get('type'), t.get('note') or '', t.get('url')))
out.close(); pk.close()
print(' / '.join(cnt))
