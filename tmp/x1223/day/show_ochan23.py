# -*- coding: utf-8 -*-
import io, json, sys
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
by = {e['id']: e for e in E}
for i in [69070, 63197, 63936, 58930, 64932, 53749, 53926, 62170, 63467, 68529, 68910, 68530, 68911, 63164]:
    e = by.get(i)
    if not e:
        print(i, 'なし'); continue
    print(json.dumps({k: e.get(k) for k in ('id', 'name', 'artist', 'date', 'dateLabel', 'venue', 'prefecture', 'genre', 'links', 'tickets')}, ensure_ascii=False))
    print()
