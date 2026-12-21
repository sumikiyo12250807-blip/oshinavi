# -*- coding: utf-8 -*-
# 12/21 の X 準備の下ごしらえの道具を 12/22 発売用に写す（日付は大きい方から1日ずらす・置き場 x1220→x1221）＝tmp/x1220/x/mk_x1221.py の形
import io, os
S = 'C:/Users/user/oshinavi/tmp/x1220/x/'
D = 'C:/Users/user/oshinavi/tmp/x1221/x/'
os.makedirs(D, exist_ok=True)
def shift(s):
    s = s.replace('2026-12-23', '2026-12-24').replace('2026-12-22', '2026-12-23').replace('2026-12-21', '2026-12-22')
    s = s.replace('12/23', '12/24').replace('12/22', '12/23').replace('12/21(月)', '12/22(火)')
    s = s.replace('1221', '1222')
    s = s.replace('x1220', 'x1221')
    return s
for a, b in (('pick.py', 'pick.py'), ('material_1221.py', 'material_1222.py'), ('count_rest.py', 'count_rest.py'),
             ('rank_1221.py', 'rank_1222.py'), ('run_prep.py', 'run_prep.py')):
    s = shift(io.open(S + a, encoding='utf-8').read())
    assert 'x1220' not in s and '1221' not in s.replace('x1221', '') and '2026-12-21' not in s and 'x1222' not in s, a
    io.open(D + b, 'w', encoding='utf-8').write(s)
    print(b)
