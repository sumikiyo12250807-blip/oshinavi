# -*- coding: utf-8 -*-
import io, json, sys
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8').read())
by = {e['id']: e for e in E}
for i in (52418, 55879, 2990, 47133, 33458, 51863):
    e = by[i]
    print('==', i, json.dumps({k: v for k, v in e.items() if k != 'tickets'}, ensure_ascii=False)[:600])
    for t in e['tickets']:
        if i in (2990, 47133) and not any(k in t.get('type', '') for k in ('香川', '岡山')):
            continue
        print('   ', json.dumps(t, ensure_ascii=False))
print('max id', max(e['id'] for e in E))
