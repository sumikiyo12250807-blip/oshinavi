# -*- coding: utf-8 -*-
# All That Music2027（中川晃教ほか・R9年 2/2 東京）が 52921・56973・48006 の3枚に分かれている＝売り場と会場・日付を見る（見るだけ）
import io, json, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
by = {e['id']: e for e in E}
out = io.open('C:/Users/user/oshinavi/tmp/x1130/peek_nakagawa.txt', 'w', encoding='utf-8')
for i in (52921, 56973, 48006):
    e = by.get(i)
    if not e:
        out.write('%s 無い\n' % i); continue
    out.write('id%s %s｜%s｜%s｜%s｜genre %s\nlinks %s\n' % (i, e['name'], e.get('date'), e.get('dateLabel'), e.get('venue'), e.get('genre'),
              json.dumps({k: v for k, v in (e.get('links') or {}).items() if v and k in ('pia', 'eplus', 'rakuten', 'fany')}, ensure_ascii=False)))
    for t in e.get('tickets') or []:
        out.write('   %s ｜%s｜%s\n' % (t.get('type'), t.get('date'), t.get('url')))
out.close()
print('ok')
