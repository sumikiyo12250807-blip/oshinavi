# -*- coding: utf-8 -*-
# ファクトチェック用：読むだけ
import io, json, sys
R = 'C:/Users/user/oshinavi/'
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, R + 'tools')
import compact_events as c
ev = {e['id']: e for e in c.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())}
for k in 'op':
    print('#####', k)
    for r in json.load(io.open(R + 'tmp/video/matome1229%s/rows_pick.json' % k, encoding='utf-8'))['rows']:
        print('ROW', json.dumps(r, ensure_ascii=False))
        for i in r['ids']:
            e = ev.get(i)
            if not e:
                print('   なし', i); continue
            print('  E', i, {x: v for x, v in e.items() if x not in ('tickets', 'url', 'description', 'image')})
            for t in e.get('tickets', []):
                s = json.dumps(t, ensure_ascii=False)
                if '12/29' in s or '12-29' in s or len(e['tickets']) < 6:
                    print('     T', s[:420])
for i, l in enumerate(io.open(R + 'tmp/x1225/vid/sns_1229.txt', encoding='utf-8'), 1):
    if l.startswith('YouTube'):
        print(i, 'YTタイトル字数', len(l.strip().split('：', 1)[1]))
for f in ('matome1229o/render1229.txt', 'matome1229p/render1229.txt'):
    print(f, io.open(R + 'tmp/video/' + f, encoding='utf-8').read())
print(io.open(R + 'tmp/x1225/vid/show_rows1229.txt', encoding='utf-8').read())
