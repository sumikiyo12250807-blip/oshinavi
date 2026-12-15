# -*- coding: utf-8 -*-
import io, json
o = io.open('C:/Users/user/oshinavi/tmp/x1215/art15/show_t.txt', 'w', encoding='utf-8')
for ln in io.open('C:/Users/user/oshinavi/tmp/x1215/art15/dump.txt', encoding='utf-8'):
    if not ln.startswith('{'):
        continue
    e = json.loads(ln)
    if e['id'] in (39381, 55655, 67200):
        o.write('%s links=%s\n' % (e['id'], e.get('links')))
        for t in e['tickets']:
            if '12/19' in (t.get('type') or '') or t.get('startDate') == '2026-12-19':
                o.write('  %s\n' % json.dumps(t, ensure_ascii=False))
