# -*- coding: utf-8 -*-
# 12/3 抜き打ちの道具と頼み書きを 12/2 から写す（seed 12032026）
import io, os
X = 'C:/Users/user/oshinavi/tmp/'
os.makedirs(X + 'x1203/spot', exist_ok=True)
s = io.open(X + 'x1202/spot/sample.py', encoding='utf-8').read()
for a, b in [('12/2 抜き打ち', '12/3 抜き打ち'), ('seed 12022026', 'seed 12032026'), ("TODAY = '2026-12-02'", "TODAY = '2026-12-03'"),
             ('random.seed(12022026)', 'random.seed(12032026)')]:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
s = s.replace('x1202/spot', 'x1203/spot')
io.open(X + 'x1203/spot/sample.py', 'w', encoding='utf-8').write(s)
b = io.open(X + 'x1202/spot/brief.md', encoding='utf-8').read()
b = b.replace('# 12/2 抜き打ち', '# 12/3 抜き打ち').replace('x1202\\spot', 'x1203\\spot')
io.open(X + 'x1203/spot/brief.md', 'w', encoding='utf-8').write(b)
print('ok', s.count('x1203'), b.count('x1203'))
