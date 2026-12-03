# -*- coding: utf-8 -*-
# 12/4 発売の X 準備の道具を 12/3 発売の分（tmp/x1202/x）から写す＝日付を1日ずらす
import io, os
os.makedirs('C:/Users/user/oshinavi/tmp/x1203/x', exist_ok=True)
S = 'C:/Users/user/oshinavi/tmp/x1202/x/'
T = 'C:/Users/user/oshinavi/tmp/x1203/x/'
REP = [('2026-12-05', '2026-12-06'), ('2026-12-04', '2026-12-05'), ('2026-12-03', '2026-12-04'),
       ('_1203', '_1204'), ('x1202', 'x1203'), ('12/3(木)', '12/4(金)'), ('12/3 発売', '12/4 発売'), ('12/2・12/3', '12/5・12/6')]
for src, dst in (('pick.py', 'pick.py'), ('material_1203.py', 'material_1204.py'), ('count_rest.py', 'count_rest.py'),
                 ('rank_1203.py', 'rank_1204.py'), ('shu.py', 'shu.py'), ('run_prep.py', 'run_prep.py'), ('fol_brief.md', 'fol_brief.md')):
    s = io.open(S + src, encoding='utf-8').read()
    for a, b in REP:
        s = s.replace(a, b)
    if dst.endswith('.py'):
        compile(s, dst, 'exec')
    io.open(T + dst, 'w', encoding='utf-8').write(s)
    print(dst, 'x1202' in s, '1203' in s.replace('x1203', ''))
