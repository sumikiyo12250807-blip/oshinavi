# -*- coding: utf-8 -*-
# 記事3本の組の id を index.html から探す（名前・公演名・会場・ジャンル・いちばん遅い締切）
import io, sys, re
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
KEY = [('スターダスト', 'stardustrevue'), ('壽 初春歌舞伎', 'kotobuki'), ('おまんざい', 'omanzai')]
out = io.open('C:/Users/user/oshinavi/tmp/x1128/art28/ids.txt', 'w', encoding='utf-8')
for k, tag in KEY:
    for e in E:
        nm = e.get('name', '') + ' ' + e.get('artist', '')
        if k in nm:
            last = max([t.get('date', '') for t in e.get('tickets', [])] or [''])
            out.write('%s id%s %s ｜ %s ｜ %s ｜ %s ｜ 締切 %s\n' % (tag, e.get('id'), e.get('artist', ''), e.get('name', '')[:50], e.get('venue', '')[:30], e.get('genre'), last))
out.close()
print('ok')
