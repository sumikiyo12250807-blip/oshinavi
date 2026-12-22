# -*- coding: utf-8 -*-
# 12/22 の X 準備の下ごしらえの道具を 12/23 発売用に写す（日付は大きい方から1日ずらす・置き場 x1221→x1222）＝tmp/x1221/x/mk_x1222.py の形
import io, os
S = 'C:/Users/user/oshinavi/tmp/x1221/x/'
D = 'C:/Users/user/oshinavi/tmp/x1222/x/'
os.makedirs(D, exist_ok=True)
def shift(s):
    s = s.replace('2026-12-24', '2026-12-25').replace('2026-12-23', '2026-12-24').replace('2026-12-22', '2026-12-23')
    s = s.replace('12/24', '12/25').replace('12/23', '12/24').replace('12/22(火)', '12/23(水)')
    s = s.replace('1222', '1223')
    s = s.replace('x1221', 'x1222')
    return s
for a, b in (('pick.py', 'pick.py'), ('material_1222.py', 'material_1223.py'), ('count_rest.py', 'count_rest.py'),
             ('rank_1222.py', 'rank_1223.py'), ('run_prep.py', 'run_prep.py')):
    s = shift(io.open(S + a, encoding='utf-8').read())
    assert 'x1221' not in s and '1222' not in s.replace('x1222', '') and '2026-12-22' not in s and 'x1223' not in s, a
    io.open(D + b, 'w', encoding='utf-8').write(s)
    print(b)
