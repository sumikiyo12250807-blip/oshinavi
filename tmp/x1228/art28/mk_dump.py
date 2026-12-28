# -*- coding: utf-8 -*-
# 12/28 記事3本の登録を dump.txt・peek.txt に（12/27 の dump.py の写し）
import io
D = 'C:/Users/user/oshinavi/tmp/'
d = io.open(D + 'x1227/art27/dump.py', encoding='utf-8').read().replace('x1227/art27', 'x1228/art28').replace('12/27', '12/28')
a = d.index('KEYS = '); b = d.index('\n', a)
d = d[:a] + "KEYS = {'londonway': r'London Way', 'humbert': r'ハンバート', 'm1miyagi': r'M-1グランプリ2026', 'flowercompanyz': r'フラワーカンパニーズ', 'haruhata': r'春畑道哉'}" + d[b:]
io.open(D + 'x1228/art28/dump.py', 'w', encoding='utf-8').write(d)
exec(compile(d, 'dump', 'exec'))
print(io.open(D + 'x1228/art28/peek.txt', encoding='utf-8').read())
