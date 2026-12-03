# -*- coding: utf-8 -*-
import io, json
out = io.open('C:/Users/user/oshinavi/tmp/x1203/art03/peek.txt', 'w', encoding='utf-8')
sec = ''
for line in io.open('C:/Users/user/oshinavi/tmp/x1203/art03/dump.txt', encoding='utf-8'):
    if line.startswith('#####'):
        sec = line.split()[1]
        out.write(line)
        continue
    e = json.loads(line)
    if sec == 'shizuru' and not ((e.get('artist') or '').startswith('しずる') or '六本木コント' in (e.get('name') or '')):
        continue
    T = e.get('tickets') or []
    out.write('%s | %s | %s | %s | %s %s | %s\n' % (e['id'], e.get('genre'), e.get('name'), (e.get('artist') or '')[:60], e.get('prefecture'), e.get('venue'), e.get('date')))
    for t in T:
        out.write('    %s〜%s %s %s %s\n' % (t.get('startDate'), t.get('date'), t.get('type'), t.get('note') or '', t.get('url')))
out.close()
print('ok')
