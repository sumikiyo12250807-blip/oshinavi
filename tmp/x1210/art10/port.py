# -*- coding: utf-8 -*-
# 12/10 記事：x1209/art09 の cands.py・check.py を写して日付と置き場を変える
import io, os
S = 'C:/Users/user/oshinavi/tmp/x1209/art09/'
D = 'C:/Users/user/oshinavi/tmp/x1210/art10/'
os.makedirs(D, exist_ok=True)
s = io.open(S + 'cands.py', encoding='utf-8').read()
s = s.replace('tmp/x1209/art09/', 'tmp/x1210/art10/')
s = s.replace("'2026-12-10' <= (t.get('startDate') or '') <= '2026-12-13'", "'2026-12-11' <= (t.get('startDate') or '') <= '2026-12-14'")
s = s.replace("if last < '2026-12-27':", "if last < '2026-12-28':")
assert "'2026-12-11' <=" in s and "'2026-12-28'" in s and 'x1210/art10' in s
io.open(D + 'cands.py', 'w', encoding='utf-8').write(s)
c = io.open(S + 'check.py', encoding='utf-8').read().replace(r'x1209\art09', r'x1210\art10').replace('x1209/art09', 'x1210/art10')
io.open(D + 'check.py', 'w', encoding='utf-8').write(c)
print('ok')
