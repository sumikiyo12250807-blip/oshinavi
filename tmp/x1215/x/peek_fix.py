# -*- coding: utf-8 -*-
import io, sys
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
E = C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())
for e in E:
    if e.get('id') in (65942, 67251):
        print(e['id'], e.get('name'))
        for t in e.get('tickets') or []:
            print('  ', t.get('type'), t.get('startDate'))
