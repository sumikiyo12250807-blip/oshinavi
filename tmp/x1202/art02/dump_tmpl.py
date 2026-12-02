# -*- coding: utf-8 -*-
# 12/1 記事3本の登録（同じ公演の別カードも含む）を dump.txt に（x1130/art30/dump.py の形）
import io, json, sys, re
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
KEYS = {'sanomotoharu': r'佐野元春', 'ginkougoutou': r'銀行強盗', 'inagakijunichi': r'稲垣潤一'}
out = io.open('C:/Users/user/oshinavi/tmp/x1201/art01/dump.txt', 'w', encoding='utf-8')
for k, pat in KEYS.items():
    hit = [e for e in E if e.get('genre') != 'new' and re.search(pat, (e.get('name') or '') + ' ' + (e.get('artist') or ''))]
    out.write('##### %s %d枚\n' % (k, len(hit)))
    for e in hit:
        out.write(json.dumps({kk: e.get(kk) for kk in ('id', 'genre', 'name', 'artist', 'venue', 'prefecture', 'date', 'endDate', 'dateLabel', 'links', 'tickets', 'price')}, ensure_ascii=False) + '\n')
out.close()
print('ok')
