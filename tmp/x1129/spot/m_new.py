# -*- coding: utf-8 -*-
# 番人 M に今日足した型（フェス・ショー＝名前＝公演名／末尾の括弧）で新しく鳴る振り分け済みのカード
import io, re, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
import gate_fields as GF
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
ok = GF._artist_ok()
ids = []
for e in E:
    if e.get('genre') == 'new' or not GF.artist_looks_like_title(e, ok):
        continue
    a = (e.get('artist') or '').strip()
    if GF.ARTIST_TITLE.search(a):
        continue
    nm = (e.get('name') or '').strip()
    if a == nm and len(a) >= 15 and re.search(r'[\s/]', a):
        continue
    ids.append(e['id'])
io.open('C:/Users/user/oshinavi/tmp/x1129/spot/m_new.txt', 'w', encoding='utf-8').write(','.join(map(str, ids)) + '\n')
print(len(ids))
