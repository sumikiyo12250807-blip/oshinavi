# -*- coding: utf-8 -*-
# 12/24 朝 e+ のページが無くなった 7枠（40001 t0,t1,t5,t6・40703 t0,t2・44639 t0）のカードを読むだけ
import io, json, os, sys
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
t = io.open('index.html', encoding='utf-8', newline='').read()
s, e, E = C.locate(t)
o = io.open('tmp/x1224/peek404.txt', 'w', encoding='utf-8')
for i, ks in ((40001, (0, 1, 5, 6)), (40703, (0, 2)), (44639, (0,))):
    x = [z for z in E if z['id'] == i][0]
    o.write('%d %s / %s / %s / %s / genre=%s\n' % (i, x['artist'], x['name'], x.get('dateLabel'), x.get('venue'), x.get('genre')))
    o.write('  links=%s\n' % json.dumps(x.get('links'), ensure_ascii=False)[:400])
    for k, tk in enumerate(x['tickets']):
        o.write(' %s t%d %s\n' % ('◀' if k in ks else ' ', k, json.dumps(tk, ensure_ascii=False)))
o.close()
print('ok')
