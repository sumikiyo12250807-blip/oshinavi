# -*- coding: utf-8 -*-
# 12/3 記事3本の登録（同じ公演の別カードも含む）を dump.txt に（x1202/art02/dump.py の形）
import io, json, sys, re
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
KEYS = {'shizuru': r'しずる', 'kimurake': r'木村家|鳥羽一郎|山川豊|木村徹二|木村竜蔵', 'sollima': r'ソッリマ|Sollima'}
out = io.open('C:/Users/user/oshinavi/tmp/x1203/art03/dump.txt', 'w', encoding='utf-8')
cnt = []
for k, pat in KEYS.items():
    hit = [e for e in E if e.get('genre') != 'new' and re.search(pat, (e.get('name') or '') + ' ' + (e.get('artist') or ''))]
    cnt.append('%s %d' % (k, len(hit)))
    out.write('##### %s %d枚\n' % (k, len(hit)))
    for e in hit:
        out.write(json.dumps({kk: e.get(kk) for kk in ('id', 'genre', 'name', 'artist', 'venue', 'prefecture', 'date', 'endDate', 'dateLabel', 'links', 'tickets', 'price')}, ensure_ascii=False) + '\n')
out.close()
print(' / '.join(cnt))
