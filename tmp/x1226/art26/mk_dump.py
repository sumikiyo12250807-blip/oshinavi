# -*- coding: utf-8 -*-
# 12/26 記事3本の登録を dump.txt と peek.txt に
import io
R = 'C:/Users/user/oshinavi/tmp/'
s = io.open(R + 'x1225/art25/dump.py', encoding='utf-8').read().replace('x1225/art25', 'x1226/art26').replace('12/25', '12/26')
a = s.index('KEYS = '); b = s.index('\n', a)
s = s[:a] + "KEYS = {'sf9': r'SF9', 'grandprincess': r'GRAND PRINCESS', 'ayame18': r'あやめ十八番'}" + s[b:]
io.open(R + 'x1226/art26/dump.py', 'w', encoding='utf-8').write(s)
exec(compile(s, 'dump', 'exec'))
print(io.open(R + 'x1226/art26/peek.txt', encoding='utf-8').read())
