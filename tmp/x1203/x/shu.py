# -*- coding: utf-8 -*-
# 12/4 発売の主役候補のカードの中身（フォロワーの結果で1組に決める）
import io, json, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
X = 'C:/Users/user/oshinavi/tmp/x1203/x/'
E = {e['id']: e for e in C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())}
KEEP = ('id', 'name', 'artist', 'genre', 'extraGenres', 'prefecture', 'venue', 'date', 'dateLabel', 'links', 'tickets')
ids = [int(a) for a in sys.argv[1:]] or [20260, 59106, 60596, 59543]
out = io.open(X + 'shu_1204.txt', 'w', encoding='utf-8')
for i in ids:
    out.write('##### id%d\n' % i)
    out.write(json.dumps({kk: E[i].get(kk) for kk in KEEP}, ensure_ascii=False, indent=1) + '\n')
out.close()
