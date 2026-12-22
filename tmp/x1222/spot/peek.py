# -*- coding: utf-8 -*-
import io, json, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
IDS = [31194, 33122, 38739, 49235, 39896, 55886, 60819]
out = io.open('C:/Users/user/oshinavi/tmp/x1222/spot/peek.txt', 'w', encoding='utf-8')
for e in E:
    if e['id'] in IDS:
        out.write('%s | %s | %s | %s %s | %s\n' % (e['id'], e.get('name'), e.get('artist'), e.get('prefecture'), e.get('venue'), e.get('date')))
        for t in e.get('tickets') or []:
            out.write('    %s〜%s %s soldout=%s %s\n' % (t.get('startDate'), t.get('date'), t.get('type'), t.get('soldout'), t.get('url')))
out.close()
print('ok')
