# -*- coding: utf-8 -*-
# 半角カナ（ｱ〜ﾝ・ﾞﾟ）が残っている受付名・公演名・出演者を数える（見るだけ）＝12/4 の動画の字幕で 57155 千原ジュニアの「ｽｰﾊﾟｰVIP席●FANY IDﾌﾟﾚﾐｱﾑﾒﾝﾊﾞｰ」を見つけた
import io, re, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
HW = re.compile('[\uff61-\uff9f]')
out = io.open('C:/Users/user/oshinavi/tmp/x1130/hwkana_scan.txt', 'w', encoding='utf-8')
n = 0
for e in E:
    hits = []
    for k in ('name', 'artist', 'venue', 'dateLabel'):
        if HW.search(e.get(k) or ''):
            hits.append('%s=%s' % (k, (e.get(k) or '')[:60]))
    for t in e.get('tickets') or []:
        if HW.search(t.get('type') or ''):
            hits.append('枠=%s' % (t.get('type') or '')[:70])
    if hits:
        n += 1
        out.write('id%s %s｜%s｜%s\n' % (e['id'], (e.get('name') or '')[:30], (e.get('links') or {}).get('fany') and 'fany' or '', ' / '.join(hits[:4])))
out.write('合計 %d 件\n' % n)
out.close()
print(n)
