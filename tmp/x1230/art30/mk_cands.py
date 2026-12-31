# -*- coding: utf-8 -*-
# 12/30 記事の候補＝12/29 の道具を写す（発売 12/31〜R9年 1/12・締切 1/19 以降）
import io
D = 'C:/Users/user/oshinavi/tmp/'
s = io.open(D + 'x1229/art29/cands.py', encoding='utf-8').read()
s = s.replace('x1229/art29', 'x1230/art30').replace("'2026-12-30' <= ", "'2026-12-31' <= ").replace("<= '2027-01-11'", "<= '2027-01-12'").replace("last < '2027-01-18'", "last < '2027-01-19'")
s = s.replace("done_names += [", "done_names += ['フラワーカンパニーズ', 'LISANI', 'リスアニ', '有村竜太朗', ")
assert "'2027-01-12'" in s and "'2027-01-19'" in s and 'x1230/art30/cands.txt' in s and "'有村竜太朗'" in s and 'x1229' not in s
io.open(D + 'x1230/art30/cands.py', 'w', encoding='utf-8').write(s)
exec(compile(s, 'cands', 'exec'))
t = io.open(D + 'x1229/art29/short2.py', encoding='utf-8').read().replace('x1229/art29', 'x1230/art30').replace("'2026-12-30' <= ", "'2026-12-31' <= ").replace("<= '2027-01-11'", "<= '2027-01-12'")
assert "'2027-01-12'" in t and 'x1230/art30' in t and 'x1229' not in t
io.open(D + 'x1230/art30/short2.py', 'w', encoding='utf-8').write(t)
exec(compile(t, 'short2', 'exec'))
