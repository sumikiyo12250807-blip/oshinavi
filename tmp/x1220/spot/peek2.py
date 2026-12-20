# -*- coding: utf-8 -*-
# 12/20 抜き打ち 組2 の直す前後を見る
import io, sys, json
root = 'C:/Users/user/oshinavi/'
sys.path.insert(0, root + 'tools')
import compact_events as C
E = {e['id']: e for e in C.load(io.open(root + 'index.html', encoding='utf-8', newline='').read())}
out = []
for i in (31226, 55687, 64821, 52885):
    e = E.get(i)
    out.append(json.dumps({k: e.get(k) for k in ('id', 'artist', 'name', 'links', 'tickets')}, ensure_ascii=False))
io.open(root + 'tmp/x1220/spot/peek2.txt', 'w', encoding='utf-8').write('\n\n'.join(out))
print('ok')
