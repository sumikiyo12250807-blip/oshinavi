# -*- coding: utf-8 -*-
import io, os, sys, json
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
by = {e['id']: e for e in E}
o = io.open('tmp/x1204/peek5.txt', 'w', encoding='utf-8')
for i in (5400, 50369, 57516, 59138, 61423):
    o.write('## %d\n' % i)
    for t in by[i]['tickets']:
        if t.get('date', '') >= '2026-12-04':
            o.write(json.dumps(t, ensure_ascii=False) + '\n')
o.close()
