# -*- coding: utf-8 -*-
# 12/20 の X 準備の下ごしらえの道具を 12/21 発売用に写す（日付は大きい方から1日ずらす・置き場 x1219→x1220）＝tmp/x1219/x/mk_x1220.py の形
import io, os
S = 'C:/Users/user/oshinavi/tmp/x1219/x/'
D = 'C:/Users/user/oshinavi/tmp/x1220/x/'
os.makedirs(D, exist_ok=True)
def shift(s):
    s = s.replace('2026-12-22', '2026-12-23').replace('2026-12-21', '2026-12-22').replace('2026-12-20', '2026-12-21')
    s = s.replace('12/22', '12/23').replace('12/21', '12/22').replace('12/20(日)', '12/21(月)')
    s = s.replace('1220', '1221')
    s = s.replace('x1219', 'x1220')
    return s
for a, b in (('pick.py', 'pick.py'), ('material_1220.py', 'material_1221.py'), ('count_rest.py', 'count_rest.py'),
             ('rank_1220.py', 'rank_1221.py'), ('run_prep.py', 'run_prep.py')):
    s = shift(io.open(S + a, encoding='utf-8').read())
    assert 'x1219' not in s and '1220' not in s.replace('x1220', '') and '2026-12-20' not in s and 'x1221' not in s, a
    io.open(D + b, 'w', encoding='utf-8').write(s)
    print(b)
