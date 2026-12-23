# -*- coding: utf-8 -*-
# 12/23 記事の候補の道具を 12/22 のものから写す（発売 12/24〜12/28・締切 1/12 以降）
import io
src = io.open('C:/Users/user/oshinavi/tmp/x1222/art22/cands.py', encoding='utf-8').read()
s = src.replace('tmp/x1222/art22/cands.txt', 'tmp/x1223/art23/cands.txt')
s = s.replace("'2026-12-23' <= ", "'2026-12-24' <= ").replace("<= '2026-12-27'", "<= '2026-12-28'")
s = s.replace("last < '2027-01-11'", "last < '2027-01-12'")
assert s.count('x1223') == 1 and "'2026-12-28'" in s and "'2027-01-12'" in s
io.open('C:/Users/user/oshinavi/tmp/x1223/art23/cands.py', 'w', encoding='utf-8').write(s)
print('ok')
