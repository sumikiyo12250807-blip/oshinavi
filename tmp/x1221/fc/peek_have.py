# -*- coding: utf-8 -*-
# 12/21 見回りで一致した7件：同じ公演のカードがもうあるか（公演日と出演者で探す）
import io, json, sys, re
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
D = 'C:/Users/user/oshinavi/tmp/x1221/fc/'
ok = json.load(io.open(D + 'ok_F.json', encoding='utf-8'))
out = io.open(D + 'peek_have.txt', 'w', encoding='utf-8')
for t in ok:
    out.write('##### %s｜%s\n' % (t['artist'], t['name']))
    days = {s['date'] for s in t['shows']}
    for e in E:
        if t['artist'].lower() not in ((e.get('artist') or '') + (e.get('name') or '')).lower():
            continue
        tx = json.dumps(e.get('tickets') or [], ensure_ascii=False)
        dl = e.get('date') or ''
        hitday = [d for d in days if d == dl or ('%d/%d' % (int(d[5:7]), int(d[8:10]))) in tx]
        if not hitday:
            continue
        out.write('  id%s %s｜%s｜%s %s｜%s\n' % (e['id'], e.get('genre'), e.get('name'), e.get('prefecture'), e.get('venue'), dl))
        for x in e.get('tickets') or []:
            out.write('      %s〜%s %s\n' % (x.get('startDate'), x.get('date'), x.get('type')))
out.close()
print('ok')
