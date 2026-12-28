# -*- coding: utf-8 -*-
# 12/28 記事の候補＝12/27 の道具を写す（発売 12/29〜1/10・締切 1/17 以降）
import io
D = 'C:/Users/user/oshinavi/tmp/'
s = io.open(D + 'x1227/art27/cands.py', encoding='utf-8').read()
s = s.replace('tmp/x1227/art27/cands.txt', 'tmp/x1228/art28/cands.txt')
s = s.replace("'2026-12-28' <= ", "'2026-12-29' <= ").replace("<= '2027-01-09'", "<= '2027-01-10'").replace("last < '2027-01-16'", "last < '2027-01-17'")
s = s.replace("done_names += [", "done_names += ['榊原郁恵', '小林旭', '西山宏太朗', ")
assert "'2027-01-10'" in s and "'2027-01-17'" in s and 'x1228/art28/cands.txt' in s and "'小林旭'" in s
io.open(D + 'x1228/art28/cands.py', 'w', encoding='utf-8').write(s)
exec(compile(s, 'cands', 'exec'))
t = io.open(D + 'x1227/art27/short2.py', encoding='utf-8').read().replace('x1227/art27', 'x1228/art28').replace("'2026-12-28' <= ", "'2026-12-29' <= ").replace("<= '2027-01-09'", "<= '2027-01-10'")
assert "'2027-01-10'" in t and 'x1228/art28' in t
io.open(D + 'x1228/art28/short2.py', 'w', encoding='utf-8').write(t)
exec(compile(t, 'short2', 'exec'))
