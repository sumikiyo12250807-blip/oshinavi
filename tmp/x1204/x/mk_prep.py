# -*- coding: utf-8 -*-
# 12/5 発売の X 準備の道具を 12/4 発売の分（tmp/x1203/x）から写す＝日付を1日ずらす
import io, os
os.makedirs('C:/Users/user/oshinavi/tmp/x1204/x', exist_ok=True)
S = 'C:/Users/user/oshinavi/tmp/x1203/x/'
T = 'C:/Users/user/oshinavi/tmp/x1204/x/'
REP = [('2026-12-06', '2026-12-07'), ('2026-12-05', '2026-12-06'), ('2026-12-04', '2026-12-05'),
       ('_1204', '_1205'), ('_1203_A', '_1204_A'), ('x1203', 'x1204'), ('x1202', 'x1203'),
       ('12/4(金)', '12/5(土)'), ('12/4 発売', '12/5 発売'), ('12/5・12/6', '12/6・12/7'), ('（12/4）', '（12/5）'),
       ("'12/4' in l or '12月4日' in l", "'12/5' in l or '12月5日' in l")]
for src, dst in (('pick.py', 'pick.py'), ('material_1204.py', 'material_1205.py'), ('count_rest.py', 'count_rest.py'),
                 ('rank_1204.py', 'rank_1205.py'), ('shu.py', 'shu.py'), ('run_prep.py', 'run_prep.py'), ('fol_brief.md', 'fol_brief.md'),
                 ('trend.py', 'trend.py'), ('kw_sweep.py', 'kw_sweep.py'), ('kw_miss.py', 'kw_miss.py'),
                 ('mk_page_1204.py', 'mk_page_1205.py'), ('mk_sched.py', 'mk_sched.py'), ('mkjs.py', 'mkjs.py'),
                 ('brief_1204.md', 'brief_1205.md'), ('fc_brief_1204.md', 'fc_brief_1205.md')):
    s = io.open(S + src, encoding='utf-8').read()
    for a, b in REP:
        s = s.replace(a, b)
    if dst.endswith('.py'):
        compile(s, dst, 'exec')
    io.open(T + dst, 'w', encoding='utf-8').write(s)
    left = [l.strip()[:80] for l in s.splitlines() if ('12/4' in l or '12-04' in l or '1204' in l) and 'x1204' not in l]
    print(dst, len(left), left[:4])
