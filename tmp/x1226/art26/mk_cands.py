# -*- coding: utf-8 -*-
# 12/26 記事の候補＝12/25 の道具を写す（発売 12/27〜1/8・締切 1/15 以降）
import io
D = 'C:/Users/user/oshinavi/tmp/'
s = io.open(D + 'x1225/art25/cands.py', encoding='utf-8').read()
s = s.replace('tmp/x1225/art25/cands.txt', 'tmp/x1226/art26/cands.txt')
s = s.replace("'2026-12-26' <= ", "'2026-12-27' <= ").replace("<= '2027-01-05'", "<= '2027-01-08'").replace("last < '2027-01-14'", "last < '2027-01-15'")
s = s.replace("done_names += [", "done_names += ['麻倉もも', 'ドンデコルテ', '四月は君の嘘', ")
assert "'2027-01-08'" in s and "'2027-01-15'" in s and 'x1226/art26/cands.txt' in s and "'麻倉もも'" in s
io.open(D + 'x1226/art26/cands.py', 'w', encoding='utf-8').write(s)
exec(compile(s, 'cands', 'exec'))
t = io.open(D + 'x1225/art25/short.py', encoding='utf-8').read().replace('x1225/art25', 'x1226/art26')
io.open(D + 'x1226/art26/short.py', 'w', encoding='utf-8').write(t)
exec(compile(t, 'short', 'exec'))
