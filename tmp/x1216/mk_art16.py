# -*- coding: utf-8 -*-
# 12/16 記事：12/15 の道具を写して日付を直す
import io, os
src = 'C:/Users/user/oshinavi/tmp/x1215/art15/'
dst = 'C:/Users/user/oshinavi/tmp/x1216/art16/'
os.makedirs(dst, exist_ok=True)
for f in ('cands.py', 'dump.py', 'check.py', 'mk_page.py', 'publish3.py', 'brief.md', 'fc_brief.md'):
    s = io.open(src + f, encoding='utf-8').read()
    s = s.replace('tmp/x1215/art15', 'tmp/x1216/art16').replace('x1215\\art15', 'x1216\\art16')
    if f == 'cands.py':
        a = "'2026-12-16' <= (t.get('startDate') or '') <= '2026-12-19'"
        assert a in s
        s = s.replace(a, "'2026-12-17' <= (t.get('startDate') or '') <= '2026-12-20'")
        s = s.replace("last < '2027-01-02'", "last < '2027-01-03'")
    io.open(dst + f, 'w', encoding='utf-8', newline='').write(s)
print('ok')
