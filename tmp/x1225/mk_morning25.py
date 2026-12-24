# -*- coding: utf-8 -*-
# 朝の鎖の道具を tmp/x1224 → tmp/x1225 へ写す（今日 12/24→12/25・昨日 12/23→12/24）＝mk_morning24.py の形
import io, os, re
os.chdir('C:/Users/user/oshinavi')
S, T = 'tmp/x1224/', 'tmp/x1225/'
F = ['morning_go24.py', 'morning_chain.py', 'morning_local.py', 'heal_y.py', 'parse_expired.py', 'agent_del/scan.py', 'del_apply.py',
     'del_run.py', 'apply24.py', 'heal_apply24.py', 'ep_started24.py', 'pool_fix24.py', 'push_am24.py', 'after_push24.py', 'assign24.py', 'am_seq24.py']
MAP = [('2026-12-24', '@D@'), ('2026-12-23', '2026-12-24'), ('@D@', '2026-12-25'),
       ('x1224', '@X@'), ('x1223', 'x1224'), ('@X@', 'x1225'),
       ('12/24', '@S@'), ('12/23', '12/24'), ('@S@', '12/25'),
       ('fany_1223n.json', 'fany_1224n.json'),
       ('night_fany23', 'night_fany24'), ('night_chain23', 'night_chain24'), ('night_onsale23', 'night_onsale24'),
       ('bak_1224_', 'bak_1225_'),
       ('dt.date(2026, 12, 24)', '@T@'), ('dt.date(2026, 12, 23)', 'dt.date(2026, 12, 24)'), ('@T@', 'dt.date(2026, 12, 25)'),
       ('Claude Opus 5.5 <', 'Claude Opus 5.6 <')]
o = io.open(T + 'mk_morning25.txt', 'w', encoding='utf-8')
os.makedirs(T + 'agent_del', exist_ok=True)
for f in F:
    if not os.path.exists(S + f):
        o.write('%s 無い\n' % f); continue
    s = io.open(S + f, encoding='utf-8').read()
    for a, b in MAP:
        s = s.replace(a, b)
    s = re.sub(r'claude\.ai/code/session_\w+', 'claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg', s)
    s = re.sub(r'(apply|push_am|pool_fix|poolfix|ep_started|assign|after_push|heal_apply|am_seq|morning_go|q2_started_am_seq)24', r'\g<1>25', s)
    g = re.sub(r'24\.py$', '25.py', f)
    io.open(T + g, 'w', encoding='utf-8').write(s)
    compile(s, g, 'exec')
    left = sorted(set(re.findall(r'[^\s\'"]*(?:1224|1223|1222|12-24|12-23|12/24|12/23|_24\b|23\.py|24\.py)[^\s\'"]*', s)))
    o.write('%s → %s 残り %s\n' % (f, g, left))
o.close()
print(io.open(T + 'mk_morning25.txt', encoding='utf-8').read())
