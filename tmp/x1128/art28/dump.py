# -*- coding: utf-8 -*-
# 11/28 記事3本の登録（同じ公演の別カードも含む）を dump.txt に（x1127/art27/dump.py の形）
import io, json, sys, re
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
KEYS = {'stardust': r'スターダスト☆レビュー', 'kotobuki': r'壽 初春歌舞伎', 'omanzai': r'おまんざい|銀シャリ×ミキ'}
out = io.open('C:/Users/user/oshinavi/tmp/x1128/art28/dump.txt', 'w', encoding='utf-8')
for k, pat in KEYS.items():
    hit = [e for e in E if re.search(pat, (e.get('name') or '') + ' ' + (e.get('artist') or ''))]
    out.write('##### %s %d枚\n' % (k, len(hit)))
    for e in hit:
        out.write(json.dumps({kk: e.get(kk) for kk in ('id', 'genre', 'name', 'artist', 'venue', 'prefecture', 'date', 'dateLabel', 'links', 'tickets', 'price')}, ensure_ascii=False) + '\n')
out.close()
print('ok')
