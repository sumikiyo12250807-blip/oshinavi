# -*- coding: utf-8 -*-
# 朝の鎖の道具を tmp/x1217 → tmp/x1221 へ写す（12/18〜20 は土日を含み朝の一式を回していない＝最後の平日の形）
#   今日 12/17→12/21・昨日（夜通しの日）12/16→12/20
import io, os, re
os.chdir('C:/Users/user/oshinavi')
S, T = 'tmp/x1217/', 'tmp/x1221/'
F = ['morning_go17.py', 'morning_chain.py', 'morning_local.py', 'heal_y.py', 'parse_expired.py', 'agent_del/scan.py', 'del_apply.py',
     'del_run.py', 'apply17.py', 'heal_apply17.py', 'ep_started17.py', 'pool_fix17.py', 'push_am17.py', 'after_push17.py', 'assign17.py', 'am_seq17.py']
MAP = [('2026-12-17', '@D@'), ('2026-12-16', '2026-12-20'), ('@D@', '2026-12-21'),
       ('x1217', '@X@'), ('x1216', 'x1220'), ('@X@', 'x1221'),
       ('12/17', '@S@'), ('12/16', '12/20'), ('@S@', '12/21'),
       ('fany_1216n.json', 'fany_1220n.json'),
       ('night_fany16', 'night_fany20'), ('night_chain16', 'night_chain20'),
       ('bak_1217_', 'bak_1221_'),
       ('dt.date(2026, 12, 17)', '@T@'), ('dt.date(2026, 12, 16)', 'dt.date(2026, 12, 20)'), ('@T@', 'dt.date(2026, 12, 21)')]
o = io.open(T + 'mk_morning21.txt', 'w', encoding='utf-8')
os.makedirs(T + 'agent_del', exist_ok=True)
for f in F:
    if not os.path.exists(S + f):
        o.write('%s 無い\n' % f); continue
    s = io.open(S + f, encoding='utf-8').read()
    for a, b in MAP:
        s = s.replace(a, b)
    s = re.sub(r'(apply|push_am|pool_fix|poolfix|ep_started|assign|after_push|heal_apply|am_seq|morning_go|q2_started_am_seq)17', r'\g<1>21', s)
    g = re.sub(r'17\.py$', '21.py', f)
    io.open(T + g, 'w', encoding='utf-8').write(s)
    left = sorted(set(re.findall(r'[^\s\'"]*(?:1217|1216|1215|12-17|12-16|12/17|12/16|_17\b|16\.py|17\.py)[^\s\'"]*', s)))
    o.write('%s → %s 残り %s\n' % (f, g, left))
o.close()
print(io.open(T + 'mk_morning21.txt', encoding='utf-8').read())
