# -*- coding: utf-8 -*-
# 昼のぴあの見直しで STALE の残ったカードの枠と飛び先を書き出す
import io, os, sys, json
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
ids = {int(x) for x in sys.argv[1:]}
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
o = io.open('tmp/x1129/stale_peek.txt', 'w', encoding='utf-8')
for e in E:
    if e['id'] in ids:
        o.write('== id%s %s ｜ links %s\n' % (e['id'], e.get('name'), json.dumps(e.get('links'), ensure_ascii=False)))
        for t in e.get('tickets') or []:
            o.write('  %s ｜ date %s start %s soldout %s ｜ %s\n' % (t.get('type'), t.get('date'), t.get('startDate'), t.get('soldout'), t.get('url')))
o.close()
print('ok')
