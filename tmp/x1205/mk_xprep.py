# -*- coding: utf-8 -*-
# 12/6 発売の X 準備の道具を 12/5 発売の分（tmp/x1204/x）から写す＝日付を1日ずらす
import io, os
os.makedirs('C:/Users/user/oshinavi/tmp/x1205/x', exist_ok=True)
S = 'C:/Users/user/oshinavi/tmp/x1204/x/'
T = 'C:/Users/user/oshinavi/tmp/x1205/x/'
REP = [('2026-12-07', '2026-12-08'), ('2026-12-06', '2026-12-07'), ('2026-12-05', '2026-12-06'),
       ('_1205', '_1206'), ('_1204_A', '_1205_A'), ('x1204', 'x1205'), ('x1203', 'x1204'),
       ('12/5(土)', '12/6(日)'), ('12/5 発売', '12/6 発売'), ('12/6・12/7', '12/7・12/8'), ('（12/5）', '（12/6）'),
       ("'12/5' in l or '12月5日' in l", "'12/6' in l or '12月6日' in l")]
out = io.open(T + 'mk_xprep.txt', 'w', encoding='utf-8')
for src, dst in (('pick.py', 'pick.py'), ('material_1205.py', 'material_1206.py'), ('count_rest.py', 'count_rest.py'),
                 ('rank_1205.py', 'rank_1206.py'), ('shu.py', 'shu.py'), ('run_prep.py', 'run_prep.py'), ('fol_brief.md', 'fol_brief.md'),
                 ('trend.py', 'trend.py'), ('kw_sweep.py', 'kw_sweep.py'), ('kw_miss.py', 'kw_miss.py'),
                 ('mk_page_1205.py', 'mk_page_1206.py'), ('mk_sched.py', 'mk_sched.py'), ('mkjs.py', 'mkjs.py'),
                 ('brief_1205.md', 'brief_1206.md'), ('fc_brief_1205.md', 'fc_brief_1206.md')):
    s = io.open(S + src, encoding='utf-8').read()
    for a, b in REP:
        s = s.replace(a, b)
    if dst.endswith('.py'):
        compile(s, dst, 'exec')
    io.open(T + dst, 'w', encoding='utf-8').write(s)
    left = [l.strip()[:90] for l in s.splitlines() if ('12/5' in l or '12-05' in l or '1205' in l or '12月5日' in l) and 'x1205' not in l]
    out.write('%s %d %r\n' % (dst, len(left), left[:5]))
out.close()
print('ok')
