# -*- coding: utf-8 -*-
# 12/27 記事の候補＝12/26 の道具を写す（発売 12/28〜1/9・締切 1/16 以降）
import io
D = 'C:/Users/user/oshinavi/tmp/'
s = io.open(D + 'x1226/art26/cands.py', encoding='utf-8').read()
s = s.replace('tmp/x1226/art26/cands.txt', 'tmp/x1227/art27/cands.txt')
s = s.replace("'2026-12-27' <= ", "'2026-12-28' <= ").replace("<= '2027-01-08'", "<= '2027-01-09'").replace("last < '2027-01-15'", "last < '2027-01-16'")
s = s.replace("done_names += [", "done_names += ['GRAND PRINCESS', '東京女子プロレス', 'あやめ十八番', 'FEST VAINQUEUR', ")
assert "'2027-01-09'" in s and "'2027-01-16'" in s and 'x1227/art27/cands.txt' in s and "'あやめ十八番'" in s
io.open(D + 'x1227/art27/cands.py', 'w', encoding='utf-8').write(s)
exec(compile(s, 'cands', 'exec'))
t = io.open(D + 'x1226/art26/short.py', encoding='utf-8').read().replace('x1226/art26', 'x1227/art27')
io.open(D + 'x1227/art27/short.py', 'w', encoding='utf-8').write(t)
exec(compile(t, 'short', 'exec'))
