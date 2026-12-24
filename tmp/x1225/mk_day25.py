# -*- coding: utf-8 -*-
# 12/25(金) 平日の昼の集めの鎖を作る＝tmp/x1224/day/ の段と day_chain24.py を写す（mk_day24.py の形）
#  ・始めるのは、夜通しの鎖（night_chain24）が終わってから・朝の便（morning_go25・am_seq25）が回っていれば待つ
import io, os, re
os.chdir('C:/Users/user/oshinavi')
S, D = 'tmp/x1224/day/', 'tmp/x1225/day/'
os.makedirs(D, exist_ok=True)
def sig(s):
    s = s.replace('Claude Opus 5.5 <', 'Claude Opus 5.6 <')
    return re.sub(r'claude\.ai/code/session_\w+', 'claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg', s)
REP = [('tmp/x1224/day/', D), ('fany_1224d', 'fany_1225d'), ('day24', 'day25'), ('12/24 昼の収集', '12/25 昼の収集')]
for f in ('corich_day24.py', 'extra_day24.py', 'fany_day24.py', 'ov_day24.py', 'td_day24.py'):
    s = io.open(S + f, encoding='utf-8').read()
    for a, b in REP:
        s = s.replace(a, b)
    s = sig(s); compile(s, f, 'exec')
    io.open(D + f.replace('day24', 'day25'), 'w', encoding='utf-8').write(s)
    print('ok', f, '残り', sorted(set(re.findall(r'[\w/]*(?:x1224|1224d|12/24)[\w/]*', s))))
s = io.open('tmp/x1224/day_chain24.py', encoding='utf-8').read()
for a, b in (('12/24(木)', '12/25(金)'), ('tmp/x1224/day/', D), ('day24', 'day25'), ('day_chain24', 'day_chain25'),
             ('tmp/x1223/night_chain23.done', 'tmp/x1224/night_chain24.done'),
             ("'night_chain23.py', 'morning_go24.py', 'am_seq24.py'", "'night_chain24.py', 'morning_go25.py', 'am_seq25.py'"),
             ('night_chain23.done）と朝の便（am_seq24）', 'night_chain24.done）と朝の便（am_seq25）')):
    assert a in s, a
    s = s.replace(a, b)
compile(s, 'c', 'exec')
io.open('tmp/x1225/day_chain25.py', 'w', encoding='utf-8').write(s)
print('ok day_chain25.py 残り', re.findall(r'[\w/.]*2[34][\w/.]*', s))
