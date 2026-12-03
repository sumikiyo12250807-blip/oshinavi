# -*- coding: utf-8 -*-
# 12/3 昼の便の道具を 12/2 の noon02.py から写す
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('tmp/x1202/noon02.py', encoding='utf-8').read()
s = s.replace('noon02', 'noon03').replace("'tmp/x1202/'", "'tmp/x1203/'").replace("'2026-12-02'", "'2026-12-03'") \
     .replace('datetime.date(2026, 12, 2)', 'datetime.date(2026, 12, 3)').replace('12/2 昼', '12/3 昼')
s = s.replace('session_01FQDm48dAXPgAGoNjRP5MVi', 'session_01FQDm4CY8WnxaZo79rz8ENW')
assert 'noon02' not in s and 'x1202' not in s and '2026-12-02' not in s, [l for l in s.splitlines() if 'x1202' in l or 'noon02' in l or '2026-12-02' in l]
compile(s, 'noon03.py', 'exec')
io.open('tmp/x1203/noon03.py', 'w', encoding='utf-8').write(s)
print('noon03.py を作った', s.count('x1203'))
