# -*- coding: utf-8 -*-
# 朝の鎖の道具を tmp/x1213 → tmp/x1214 へ写す（日付・置き場・昨夜の印だけ替える）
import io, os, re
os.chdir('C:/Users/user/oshinavi')
S, T = 'tmp/x1213/', 'tmp/x1214/'
F = ['morning_go13.py', 'morning_chain.py', 'morning_local.py', 'heal_y.py', 'parse_expired.py', 'agent_del/scan.py', 'del_apply.py',
     'del_run.py', 'apply13.py', 'heal_apply13.py', 'ep_started13.py', 'pool_fix13.py', 'push_am13.py', 'after_push13.py', 'assign13.py', 'am_seq13.py']
MAP = [('2026-12-13', '@D14@'), ('2026-12-12', '2026-12-13'), ('@D14@', '2026-12-14'),
       ('x1213', '@X14@'), ('x1212', 'x1213'), ('@X14@', 'x1214'),
       ('12/13', '@S14@'), ('12/12', '12/13'), ('@S14@', '12/14'),
       ('fany_1211n.json', 'fany_1213n.json'), ('fany_1212n.json', 'fany_1213n.json'),
       ('night_fany12', 'night_fany13'), ('night_chain12', 'night_chain13'),
       ('bak_1213_', 'bak_1214_'),
       # 🆕12/14 agent_del/scan.py の dt.date(2026, 12, 13) が写らず、独立の点検が昨日の日付で回った（一致0＝何も消えず）
       ('dt.date(2026, 12, 13)', '@T14@'), ('dt.date(2026, 12, 12)', 'dt.date(2026, 12, 13)'), ('@T14@', 'dt.date(2026, 12, 14)')]
# 🚨次の朝に写す時は、この MAP の日付を全部1日ずつ進めてから（日付の書き方が違う行は写し残しの点検 left にも出ない）
o = io.open(T + 'mk_morning14.txt', 'w', encoding='utf-8')
os.makedirs(T + 'agent_del', exist_ok=True)
for f in F:
    s = io.open(S + f, encoding='utf-8').read()
    for a, b in MAP:
        s = s.replace(a, b)
    s = re.sub(r'(apply|push_am|pool_fix|poolfix|ep_started|assign|after_push|heal_apply|am_seq|morning_go)13', r'\g<1>14', s)
    g = re.sub(r'13\.py$', '14.py', f)
    io.open(T + g, 'w', encoding='utf-8').write(s)
    left = sorted(set(re.findall(r'[^\s\'"]*(?:1212|1211|12-12|12/12)[^\s\'"]*', s)))
    o.write('%s → %s 残り %s\n' % (f, g, left))
print('ok')
