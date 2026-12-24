# -*- coding: utf-8 -*-
# 12/24 記事の候補の道具を 12/23 のものから写す（発売 12/25〜12/29・締切 1/13 以降）
import io, os
os.makedirs('C:/Users/user/oshinavi/tmp/x1224/art24', exist_ok=True)
src = io.open('C:/Users/user/oshinavi/tmp/x1223/art23/cands.py', encoding='utf-8').read()
s = src.replace('tmp/x1223/art23/cands.txt', 'tmp/x1224/art24/cands.txt')
s = s.replace("'2026-12-24' <= ", "'2026-12-25' <= ").replace("<= '2026-12-28'", "<= '2026-12-29'")
s = s.replace("last < '2027-01-12'", "last < '2027-01-13'")
assert s.count('x1224') == 1 and "'2026-12-29'" in s and "'2027-01-13'" in s
io.open('C:/Users/user/oshinavi/tmp/x1224/art24/cands.py', 'w', encoding='utf-8').write(s)
print('ok')
