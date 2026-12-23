# -*- coding: utf-8 -*-
# 12/24 05:3x 照合で「同日複数公演だがバッジに時刻なし」の 6枠（39383 t36,t37・48689 t2〜t5）を読むだけ
import io, json, os, sys
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
t = io.open('index.html', encoding='utf-8', newline='').read()
s, e, E = C.locate(t)
o = io.open('tmp/x1223/day/peek_h23.txt', 'w', encoding='utf-8')
for i, ks in ((39383, (36, 37)), (48689, (2, 3, 4, 5))):
    x = [z for z in E if z['id'] == i][0]
    o.write('%d %s / %s\n' % (i, x['artist'], x['name']))
    for k, tk in enumerate(x['tickets']):
        mark = '◀' if k in ks else ' '
        o.write(' %s t%d %s\n' % (mark, k, json.dumps(tk, ensure_ascii=False)))
o.close()
print('ok')
