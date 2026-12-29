# -*- coding: utf-8 -*-
# 12/29 記事の候補＝12/28 の道具を写す（発売 12/30〜1/11・締切 1/18 以降）
import io
D = 'C:/Users/user/oshinavi/tmp/'
s = io.open(D + 'x1228/art28/cands.py', encoding='utf-8').read()
s = s.replace('x1228/art28', 'x1229/art29').replace("'2026-12-29' <= ", "'2026-12-30' <= ").replace("<= '2027-01-10'", "<= '2027-01-11'").replace("last < '2027-01-17'", "last < '2027-01-18'")
s = s.replace("done_names += [", "done_names += ['The London Way', 'ハンバート', 'M-1グランプリ', ")
assert "'2027-01-11'" in s and "'2027-01-18'" in s and 'x1229/art29/cands.txt' in s and "'ハンバート'" in s
io.open(D + 'x1229/art29/cands.py', 'w', encoding='utf-8').write(s)
exec(compile(s, 'cands', 'exec'))
t = io.open(D + 'x1228/art28/short2.py', encoding='utf-8').read().replace('x1228/art28', 'x1229/art29').replace("'2026-12-29' <= ", "'2026-12-30' <= ").replace("<= '2027-01-10'", "<= '2027-01-11'")
assert "'2027-01-11'" in t and 'x1229/art29' in t
io.open(D + 'x1229/art29/short2.py', 'w', encoding='utf-8').write(t)
exec(compile(t, 'short2', 'exec'))
