# -*- coding: utf-8 -*-
# 12/18 抜き打ちの道具を 12/17 から写す（seed・日付・置き場だけ変える）
import io, os
R = 'C:/Users/user/oshinavi/tmp/'
os.makedirs(R + 'x1218/spot', exist_ok=True)
s = io.open(R + 'x1217/spot/sample.py', encoding='utf-8').read()
s = s.replace('x1217', 'x1218').replace("TODAY = '2026-12-17'", "TODAY = '2026-12-18'").replace('12172026', '12182026').replace('# 12/17', '# 12/18')
assert 'x1217' not in s and '12182026' in s
io.open(R + 'x1218/spot/sample.py', 'w', encoding='utf-8').write(s)
b = io.open(R + 'x1217/spot/brief.md', encoding='utf-8').read().replace('x1217', 'x1218').replace('# 12/17', '# 12/18')
assert 'x1217' not in b
io.open(R + 'x1218/spot/brief.md', 'w', encoding='utf-8').write(b)
print('ok')
