# -*- coding: utf-8 -*-
# 12/7 記事：x1206/art06 の cands.py・dump.py・check.py を写して日付と置き場を変える
import io, os
S = 'C:/Users/user/oshinavi/tmp/x1206/art06/'
D = 'C:/Users/user/oshinavi/tmp/x1207/art07/'
os.makedirs(D, exist_ok=True)
s = io.open(S + 'cands.py', encoding='utf-8').read()
s = s.replace('tmp/x1206/art06/', 'tmp/x1207/art07/')
s = s.replace("'2026-12-07' <= (t.get('startDate') or '') <= '2026-12-10'", "'2026-12-08' <= (t.get('startDate') or '') <= '2026-12-11'")
s = s.replace("if last < '2026-12-24':", "if last < '2026-12-25':")
assert "'2026-12-08' <=" in s and "'2026-12-25'" in s and 'x1207/art07' in s
io.open(D + 'cands.py', 'w', encoding='utf-8').write(s)
c = io.open(S + 'check.py', encoding='utf-8').read().replace(r'x1206\art06', r'x1207\art07')
io.open(D + 'check.py', 'w', encoding='utf-8').write(c)
print('ok')
