# -*- coding: utf-8 -*-
import io, json, sys
sys.stdout.reconfigure(encoding='utf-8')
s = io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8').read()
i = s.index('const EVENTS = [') + len('const EVENTS = ')
E, _ = json.JSONDecoder().raw_decode(s[i:])
for e in E:
    b = json.dumps(e, ensure_ascii=False)
    if 'たい平' in b and '三三' in b:
        print(e['id'], e.get('name'), '|', e.get('venue'), '|', e.get('date'))
        for t in e.get('tickets') or []:
            print('   -', t.get('type'), t.get('startDate'), '→', t.get('date'), (t.get('url') or '')[:80])
