# -*- coding: utf-8 -*-
# 12/15 記事：12/14 の道具を写して日付を直す
import io, os
src = 'C:/Users/user/oshinavi/tmp/x1214/art14/'
dst = 'C:/Users/user/oshinavi/tmp/x1215/art15/'
os.makedirs(dst, exist_ok=True)
for f in ('cands.py', 'dump.py', 'check.py', 'mk_page.py', 'publish3.py'):
    s = io.open(src + f, encoding='utf-8').read()
    s = s.replace('tmp/x1214/art14', 'tmp/x1215/art15').replace('x1214\\art14', 'x1215\\art15')
    if f == 'cands.py':
        a = "'2026-12-15' <= (t.get('startDate') or '') <= '2026-12-18'"
        assert a in s
        s = s.replace(a, "'2026-12-16' <= (t.get('startDate') or '') <= '2026-12-19'")
        s = s.replace("last < '2027-01-01'", "last < '2027-01-02'")
    io.open(dst + f, 'w', encoding='utf-8', newline='').write(s)
print('ok')
