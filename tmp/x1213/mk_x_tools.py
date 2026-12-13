# -*- coding: utf-8 -*-
# 12/14 発売の X 準備：x1212/x の道具を x1213/x へ日付を1日ずらして写す
import io, os
R = 'C:/Users/user/oshinavi/'
S, D = R + 'tmp/x1212/x/', R + 'tmp/x1213/x/'
os.makedirs(D, exist_ok=True)
names = {'pick.py': 'pick.py', 'material_1213.py': 'material_1214.py', 'count_rest.py': 'count_rest.py',
         'rank_1213.py': 'rank_1214.py', 'run_prep.py': 'run_prep.py', 'peek_mat.py': 'peek_mat.py'}
def shift(s):
    s = s.replace('2026-12-15', '@D15@').replace('2026-12-14', '@D14@').replace('2026-12-13', '@D13@')
    s = s.replace('@D15@', '2026-12-16').replace('@D14@', '2026-12-15').replace('@D13@', '2026-12-14')
    s = s.replace('_1213', '_1214').replace('x1212', 'x1213')
    s = s.replace('12/13(日)発売', '12/14(月)発売').replace('12/14・12/15', '12/15・12/16')
    return s
for a, b in names.items():
    t = io.open(S + a, encoding='utf-8').read()
    io.open(D + b, 'w', encoding='utf-8').write(shift(t))
print('ok')
