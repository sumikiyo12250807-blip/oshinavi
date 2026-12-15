# -*- coding: utf-8 -*-
import io, json, sys
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
E = C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())
want = {65737, 65738, 65739, 65740, 65744, 65745, 65746, 65747, 65752, 61754, 65043}
out = io.open(R + 'tmp/x1215/x/peek_shu.txt', 'w', encoding='utf-8')
for e in E:
    if e.get('id') in want:
        d = {k: e.get(k) for k in ('id', 'name', 'artist', 'venue', 'prefecture', 'date', 'endDate', 'url', 'genre')}
        d['tickets'] = [{k: t.get(k) for k in ('type', 'startDate', 'date', 'url', 'soldout')} for t in e.get('tickets') or []]
        out.write(json.dumps(d, ensure_ascii=False) + '\n')
out.close()
print('ok')
