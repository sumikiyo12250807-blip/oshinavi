# -*- coding: utf-8 -*-
import io, json, os, time
os.chdir('C:/Users/user/oshinavi')
print('now', time.strftime('%H:%M:%S'), 'lock', os.path.exists('tmp/x1112/index.lock'))
s = io.open('index.html', encoding='utf-8').read()
i = s.index('const EVENTS = [') + len('const EVENTS = ')
E, _ = json.JSONDecoder().raw_decode(s[i:])
for e in E:
    if e['id'] in (40686, 43201, 59346, 60313, 54152, 44937):
        d = {k: e.get(k) for k in ('id', 'name', 'artist', 'venue', 'pref', 'genre')}
        print(json.dumps(d, ensure_ascii=False))
        for t in e.get('tickets') or []:
            print('   ', json.dumps(t, ensure_ascii=False)[:260])
