# -*- coding: utf-8 -*-
# 12/16 14:00 発売の枠（締切がまだ無い分）を出す
import io, json, os, re
os.chdir('C:/Users/user/oshinavi')
s = io.open('index.html', encoding='utf-8').read()
i = s.index('const EVENTS = [') + len('const EVENTS = ')
E, _ = json.JSONDecoder().raw_decode(s[i:])
for e in E:
    for t in e.get('tickets') or []:
        if t.get('startDate') == '2026-12-16' and re.search(r'(1[4-9]|2\d):\d{2}発売$', t.get('type') or ''):
            print(e['id'], e['name'][:30], '|', t.get('type'), '|', (t.get('url') or '')[:70])
