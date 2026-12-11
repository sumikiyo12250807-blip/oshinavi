# -*- coding: utf-8 -*-
# 12/11 記事：x1210/art10 の cands.py・check.py を写して日付と置き場を変える
import io, os
S = 'C:/Users/user/oshinavi/tmp/x1210/art10/'
D = 'C:/Users/user/oshinavi/tmp/x1211/art11/'
os.makedirs(D, exist_ok=True)
s = io.open(S + 'cands.py', encoding='utf-8').read()
s = s.replace('tmp/x1210/art10/', 'tmp/x1211/art11/')
s = s.replace("'2026-12-11' <= (t.get('startDate') or '') <= '2026-12-14'", "'2026-12-12' <= (t.get('startDate') or '') <= '2026-12-15'")
s = s.replace("if last < '2026-12-28':", "if last < '2026-12-29':")
assert "'2026-12-12' <=" in s and "'2026-12-29'" in s and 'x1211/art11' in s
io.open(D + 'cands.py', 'w', encoding='utf-8').write(s)
c = io.open(S + 'check.py', encoding='utf-8').read().replace(r'x1210\art10', r'x1211\art11').replace('x1210/art10', 'x1211/art11')
io.open(D + 'check.py', 'w', encoding='utf-8').write(c)
print('ok')
