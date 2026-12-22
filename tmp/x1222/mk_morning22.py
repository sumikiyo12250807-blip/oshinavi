# -*- coding: utf-8 -*-
# 朝の鎖の道具を tmp/x1221 → tmp/x1222 へ写す（今日 12/21→12/22・昨日（夜通しの日）12/20→12/21）
import io, os, re
os.chdir('C:/Users/user/oshinavi')
S, T = 'tmp/x1221/', 'tmp/x1222/'
F = ['morning_go21.py', 'morning_chain.py', 'morning_local.py', 'heal_y.py', 'parse_expired.py', 'agent_del/scan.py', 'del_apply.py',
     'del_run.py', 'apply21.py', 'heal_apply21.py', 'ep_started21.py', 'pool_fix21.py', 'push_am21.py', 'after_push21.py', 'assign21.py', 'am_seq21.py']
MAP = [('2026-12-21', '@D@'), ('2026-12-20', '2026-12-21'), ('@D@', '2026-12-22'),
       ('x1221', '@X@'), ('x1220', 'x1221'), ('@X@', 'x1222'),
       ('12/21', '@S@'), ('12/20', '12/21'), ('@S@', '12/22'),
       ('fany_1220n.json', 'fany_1221n.json'),
       ('night_fany20', 'night_fany21'), ('night_chain20', 'night_chain21'), ('night_onsale20', 'night_onsale21'),
       ('bak_1221_', 'bak_1222_'),
       ('dt.date(2026, 12, 21)', '@T@'), ('dt.date(2026, 12, 20)', 'dt.date(2026, 12, 21)'), ('@T@', 'dt.date(2026, 12, 22)')]
o = io.open(T + 'mk_morning22.txt', 'w', encoding='utf-8')
os.makedirs(T + 'agent_del', exist_ok=True)
for f in F:
    if not os.path.exists(S + f):
        o.write('%s 無い\n' % f); continue
    s = io.open(S + f, encoding='utf-8').read()
    for a, b in MAP:
        s = s.replace(a, b)
    s = re.sub(r'(apply|push_am|pool_fix|poolfix|ep_started|assign|after_push|heal_apply|am_seq|morning_go|q2_started_am_seq)21', r'\g<1>22', s)
    g = re.sub(r'21\.py$', '22.py', f)
    io.open(T + g, 'w', encoding='utf-8').write(s)
    left = sorted(set(re.findall(r'[^\s\'"]*(?:1221|1220|1219|12-21|12-20|12/21|12/20|_21\b|20\.py|21\.py)[^\s\'"]*', s)))
    o.write('%s → %s 残り %s\n' % (f, g, left))
o.close()
print(io.open(T + 'mk_morning22.txt', encoding='utf-8').read())
