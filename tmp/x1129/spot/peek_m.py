# -*- coding: utf-8 -*-
import io, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
out = io.open('C:/Users/user/oshinavi/tmp/x1129/spot/peek_m.txt', 'w', encoding='utf-8')
for e in E:
    if e['id'] in (43976, 54060, 55913, 51581, 51582, 42983, 44790):
        out.write('%s\tartist=%s\tname=%s\n' % (e['id'], e.get('artist'), e.get('name')))
out.close()
