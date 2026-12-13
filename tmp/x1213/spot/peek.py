# -*- coding: utf-8 -*-
import io, sys, json
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
ids = [int(x) for x in sys.argv[1:]]
E = C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())
for e in E:
    if e['id'] in ids:
        print(json.dumps({k: e.get(k) for k in ('id', 'artist', 'name', 'genre', 'extraGenres', '_extraGenres', 'dateText', 'dateLabel', 'date')}, ensure_ascii=False))
