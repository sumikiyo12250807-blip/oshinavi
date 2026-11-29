# -*- coding: utf-8 -*-
import io, json, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
out = io.open('C:/Users/user/oshinavi/tmp/x1129/spot/peek2336.txt', 'w', encoding='utf-8')
for e in E:
    if e['id'] in (2336, 17045):
        out.write(json.dumps({k: e.get(k) for k in ('id', 'genre', 'extraGenres', 'name', 'artist', 'date', 'dateLabel', 'venue', 'prefecture', 'links', 'tickets')}, ensure_ascii=False, indent=0) + '\n\n')
out.close()
