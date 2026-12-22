# -*- coding: utf-8 -*-
# 12/22 記事の候補の道具を 12/21 のものから写す（発売 12/23〜12/27・締切 1/11 以降）
import io
src = io.open('C:/Users/user/oshinavi/tmp/x1221/art21/cands.py', encoding='utf-8').read()
s = src.replace('tmp/x1221/art21/cands.txt', 'tmp/x1222/art22/cands.txt')
s = s.replace("'2026-12-22' <= ", "'2026-12-23' <= ").replace("<= '2026-12-26'", "<= '2026-12-27'")
s = s.replace("last < '2027-01-10'", "last < '2027-01-11'")
assert s.count('x1222') == 1 and "'2026-12-27'" in s and "'2027-01-11'" in s
io.open('C:/Users/user/oshinavi/tmp/x1222/art22/cands.py', 'w', encoding='utf-8').write(s)
print('ok')
