# -*- coding: utf-8 -*-
import io, sys, json
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
ids = [int(x) for x in sys.argv[1:]]
E = C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())
for e in E:
    if e['id'] in ids:
        print(e['id'], e.get('artist'), '|', e.get('venue'), '|', e.get('dateLabel'))
        for t in e.get('tickets') or []:
            print('  ', json.dumps(t, ensure_ascii=False))
