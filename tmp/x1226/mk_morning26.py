# -*- coding: utf-8 -*-
# 朝の鎖の道具を tmp/x1225 → tmp/x1226 へ写す（12/25→12/26・12/24→12/25）＝mk_morning25.py の形
import io, os, re
os.chdir('C:/Users/user/oshinavi')
S, T = 'tmp/x1225/', 'tmp/x1226/'
F = ['morning_go25.py', 'morning_chain.py', 'morning_local.py', 'heal_y.py', 'parse_expired.py', 'agent_del/scan.py', 'del_apply.py',
     'del_run.py', 'apply25.py', 'heal_apply25.py', 'ep_started25.py', 'pool_fix25.py', 'push_am25.py', 'after_push25.py', 'assign25.py', 'am_seq25.py']
MAP = [('2026-12-25', '@D@'), ('2026-12-24', '2026-12-25'), ('@D@', '2026-12-26'),
       ('x1225', '@X@'), ('x1224', 'x1225'), ('@X@', 'x1226'),
       ('12/25', '@S@'), ('12/24', '12/25'), ('@S@', '12/26'),
       ('fany_1224n.json', 'fany_1225n.json'),
       ('night_fany24', 'night_fany25'), ('night_chain24', 'night_chain25'), ('night_onsale24', 'night_onsale25'),
       ('bak_1225_', 'bak_1226_'),
       ('dt.date(2026, 12, 25)', '@T@'), ('dt.date(2026, 12, 24)', 'dt.date(2026, 12, 25)'), ('@T@', 'dt.date(2026, 12, 26)')]
o = io.open(T + 'mk_morning26.txt', 'w', encoding='utf-8')
os.makedirs(T + 'agent_del', exist_ok=True)
for f in F:
    if not os.path.exists(S + f):
        o.write('%s 無い\n' % f); continue
    s = io.open(S + f, encoding='utf-8').read()
    for a, b in MAP:
        s = s.replace(a, b)
    s = re.sub(r'claude\.ai/code/session_\w+', 'claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi', s)
    s = re.sub(r'(apply|push_am|pool_fix|poolfix|ep_started|assign|after_push|heal_apply|am_seq|morning_go|q2_started_am_seq)25', r'\g<1>26', s)
    g = re.sub(r'25\.py$', '26.py', f)
    if os.path.exists(T + g):
        o.write('%s もうある＝写さない\n' % g); continue
    compile(s, g, 'exec')
    io.open(T + g, 'w', encoding='utf-8').write(s)
    left = sorted(set(re.findall(r'[^\s\'"]*(?:1225|1224|12-25|12-24|12/25|12/24|_25\b|24\.py|25\.py)[^\s\'"]*', s)))
    o.write('%s → %s 残り %s\n' % (f, g, left))
o.close()
print(io.open(T + 'mk_morning26.txt', encoding='utf-8').read())
