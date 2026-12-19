# -*- coding: utf-8 -*-
import io, json, sys
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
E = C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())
by = {e['id']: e for e in E}
out = io.open(R + 'tmp/x1219/spot/peek2.txt', 'w', encoding='utf-8')
for i in (66192, 53771, 59377, 64757, 53441):
    e = by[i]
    out.write(json.dumps({k: e.get(k) for k in ('id', 'artist', 'name', 'prefecture', 'venue', 'date')}, ensure_ascii=False) + '\n')
    for j, t in enumerate(e.get('tickets') or []):
        out.write('  %d %s\n' % (j, json.dumps(t, ensure_ascii=False)))
out.close()
