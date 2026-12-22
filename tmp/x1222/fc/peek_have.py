# -*- coding: utf-8 -*-
# 12/22 おっちゃんの FC 先行：同じ出演者のカードが OSHINAVI にあるか・そこに同じ受付の枠があるか
import io, os, sys, re
sys.stdout.reconfigure(encoding='utf-8')
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
E = C.locate(io.open('index.html', encoding='utf-8', newline='').read())[2]
keys = ['BE:FIRST', 'PG LIVE', '7m!n', 'Aぇ! group', 'ENJOYN', '亀梨', '赤西', 'NiziU', 'FRUITS ZIPPER', 'お正月ZIPPER', 'REJECT', 'UVERworld', 'ヤンマースタジアム長居']
out = []
for e in E:
    hay = (e.get('name') or '') + '｜' + (e.get('artist') or '')
    if not any(k in hay for k in keys):
        continue
    out.append('## %s %s｜%s｜%s｜%s' % (e['id'], e.get('name'), (e.get('artist') or '')[:40], e.get('genre'), (e.get('venue') or '')[:80]))
    for t in e.get('tickets', []):
        out.append('   - %s | %s | %s' % (t.get('type'), t.get('date'), (t.get('url') or '')[:60]))
io.open('tmp/x1222/fc/peek_have.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
