# -*- coding: utf-8 -*-
# 11/30 記事3本の登録（同じ公演の別カードも含む）を dump.txt に（x1129/art29/dump.py の形）
import io, json, sys, re
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
KEYS = {'shimazuaya': r'島津亜矢', 'hanzakiyoshiko': r'半[崎﨑]美子', 'takechiyo': r'竹千代'}
out = io.open('C:/Users/user/oshinavi/tmp/x1130/art30/dump.txt', 'w', encoding='utf-8')
for k, pat in KEYS.items():
    hit = [e for e in E if re.search(pat, (e.get('name') or '') + ' ' + (e.get('artist') or ''))]
    out.write('##### %s %d枚\n' % (k, len(hit)))
    for e in hit:
        out.write(json.dumps({kk: e.get(kk) for kk in ('id', 'genre', 'name', 'artist', 'venue', 'prefecture', 'date', 'endDate', 'dateLabel', 'links', 'tickets', 'price')}, ensure_ascii=False) + '\n')
out.close()
print('ok')
