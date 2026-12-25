# -*- coding: utf-8 -*-
# 12/25 記事の候補の道具を 12/24 から写す（発売 12/26〜1/5・締切 1/14 以降）
import io
src = io.open('C:/Users/user/oshinavi/tmp/x1224/art24/cands.py', encoding='utf-8').read()
s = src.replace('tmp/x1224/art24/cands.txt', 'tmp/x1225/art25/cands.txt')
s = s.replace("'2026-12-25' <= ", "'2026-12-26' <= ").replace("<= '2026-12-29'", "<= '2027-01-05'").replace("last < '2027-01-13'", "last < '2027-01-14'")
assert "'2027-01-05'" in s and "'2027-01-14'" in s and 'x1225/art25/cands.txt' in s
io.open('C:/Users/user/oshinavi/tmp/x1225/art25/cands.py', 'w', encoding='utf-8').write(s)
exec(compile(s, 'cands', 'exec'))
