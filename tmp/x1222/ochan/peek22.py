# -*- coding: utf-8 -*-
import io, os, sys
sys.stdout.reconfigure(encoding='utf-8')
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
s, e, E = C.locate(io.open('index.html', encoding='utf-8', newline='').read())
by = {x['id']: x for x in E}
want = {63156: None, 632: None, 53573: None, 70522: None, 70610: None, 62168: None, 55306: None, 38657: None, 45909: None, 32137: None}
for i in want:
    x = by.get(i)
    if not x:
        print(i, 'なし'); continue
    print('##', i, x.get('name'), '｜', x.get('genre'))
    print('  artist:', x.get('artist'))
    print('  venue :', (x.get('venue') or '')[:120])
    if i in (632, 55306, 32137):
        continue
    for t in x.get('tickets', []):
        print('   -', t.get('type'), '|', t.get('date'), '|', (t.get('url') or '')[:70])
