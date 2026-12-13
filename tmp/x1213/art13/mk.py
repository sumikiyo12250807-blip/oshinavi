# -*- coding: utf-8 -*-
# 12/13 記事：12/12 の道具を写して日付を直す
import io, os, shutil
src = 'C:/Users/user/oshinavi/tmp/x1212/art12/'
dst = 'C:/Users/user/oshinavi/tmp/x1213/art13/'
os.makedirs(dst, exist_ok=True)
for f in ('cands.py', 'dump.py', 'check.py', 'mk_page.py', 'fix_fc.py', 'publish3.py'):
    s = io.open(src + f, encoding='utf-8').read()
    s = s.replace('tmp/x1212/art12', 'tmp/x1213/art13').replace('x1212\\art12', 'x1213\\art13')
    if f == 'cands.py':
        s = s.replace("'2026-12-13' <= (t.get('startDate') or '') <= '2026-12-16'", "'2026-12-14' <= (t.get('startDate') or '') <= '2026-12-17'")
        s = s.replace("last < '2026-12-30'", "last < '2026-12-31'")
    io.open(dst + f, 'w', encoding='utf-8', newline='').write(s)
print('ok')
