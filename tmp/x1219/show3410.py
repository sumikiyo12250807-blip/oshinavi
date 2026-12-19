# -*- coding: utf-8 -*-
import sys, io, json
sys.stdout.reconfigure(encoding='utf-8')
s = io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8').read()
i = s.index('const EVENTS = [') + len('const EVENTS = ')
E, _ = json.JSONDecoder().raw_decode(s[i:])
for e in E:
    if 'キボリノコンノ' in (e.get('name') or ''):
        d = dict(e); d['tickets'] = len(e.get('tickets') or [])
        print(json.dumps(d, ensure_ascii=False))
