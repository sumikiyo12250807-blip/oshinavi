# -*- coding: utf-8 -*-
# 12/22(火) 平日の昼の集めの鎖を作る＝tmp/x1221/day/ の段と day_chain21.py を写す
#  ・始めるのは、夜通しの鎖（night_chain21：いま e+ の overnight_1221）が終わってから・朝の便（morning_go22・am_seq22）が回っていれば待つ
import io, os
os.chdir('C:/Users/user/oshinavi')
S, D = 'tmp/x1221/day/', 'tmp/x1222/day/'
os.makedirs(D, exist_ok=True)
REP = [('tmp/x1221/day/', D), ('fany_1221d', 'fany_1222d'), ('day21', 'day22'), ('12/21 昼の収集', '12/22 昼の収集')]
for f in ('corich_day21.py', 'extra_day21.py', 'fany_day21.py', 'ov_day21.py', 'td_day21.py'):
    s = io.open(S + f, encoding='utf-8').read()
    for a, b in REP:
        s = s.replace(a, b)
    io.open(D + f.replace('day21', 'day22'), 'w', encoding='utf-8').write(s)
    print('ok', f, '残り x1221/day:', s.count('x1221/day'), '12/21 昼:', s.count('12/21 昼'))
s = io.open('tmp/x1221/day_chain21.py', encoding='utf-8').read()
for a, b in (('12/21(月)', '12/22(火)'), ('tmp/x1221/day/', D), ('day21', 'day22'),
             ("tmp/x1220/night_chain20.done", "tmp/x1221/night_chain21.done"),
             ("'night_chain20.py', 'morning_go21.py', 'am_seq21.py'", "'night_chain21.py', 'morning_go22.py', 'am_seq22.py'"),
             ('night_chain20.done）と朝の便（am_seq21）', 'night_chain21.done）と朝の便（am_seq22）')):
    assert a in s, a
    s = s.replace(a, b)
io.open('tmp/x1222/day_chain22.py', 'w', encoding='utf-8').write(s)
print('ok day_chain22.py 残り 21:', s.count('21'))
