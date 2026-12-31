# 12/31 記事の候補＝12/30 の道具を写す（発売 1/1〜R9年 1/13・締切 1/20 以降）
import io
D = 'C:/Users/user/oshinavi/tmp/'
R = lambda s: s.replace('x1230/art30', 'x1231/art31').replace("'2026-12-31' <= ", "'2027-01-01' <= ").replace("<= '2027-01-12'", "<= '2027-01-13'").replace("last < '2027-01-19'", "last < '2027-01-20'")
s = R(io.open(D + 'x1230/art30/cands.py', encoding='utf-8').read())
s = s.replace("done_names += ['フラワー", "done_names += ['イキヅライブ', 'いきづらい部', '春畑道哉', '爆生', 'フラワー")
assert "'2027-01-13'" in s and "'2027-01-20'" in s and "'春畑道哉'" in s and 'x1230' not in s
io.open(D + 'x1231/art31/cands.py', 'w', encoding='utf-8').write(s); exec(compile(s, 'cands', 'exec'))
t = R(io.open(D + 'x1230/art30/short2.py', encoding='utf-8').read()); assert 'x1230' not in t
io.open(D + 'x1231/art31/short2.py', 'w', encoding='utf-8').write(t); exec(compile(t, 'short2', 'exec'))
print(io.open(D + 'x1231/art31/cands.txt', encoding='utf-8').read()[:5000])
