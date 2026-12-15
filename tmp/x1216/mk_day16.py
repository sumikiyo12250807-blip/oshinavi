# -*- coding: utf-8 -*-
# 12/16 平日の昼の収集の鎖を作る（tmp/x1214/day/ の段と day_chain14.py を写す・置き場は tmp/x1216/day/）
#  ・夜通しの鎖（tmp/x1215/night_chain15.txt）が「おわり」になってから始める（重い作業は同時2本まで＝動画の書き出しと並ぶ）
#  ・17:00 で止める・土日は回さない（day_chain14 の gate_time のまま）・commit だけ
import io, os
os.chdir('C:/Users/user/oshinavi')
S, D = 'tmp/x1214/day/', 'tmp/x1216/day/'
os.makedirs(D, exist_ok=True)
REP = [('tmp/x1214/day/', D), ('fany_1214d', 'fany_1216d'), ('day14', 'day16'), ('12/14 昼の収集', '12/16 昼の収集')]


def cp(src, dst):
    s = io.open(src, encoding='utf-8').read()
    for a, b in REP:
        s = s.replace(a, b)
    io.open(dst, 'w', encoding='utf-8').write(s)
    print('ok', dst)


for f in ('corich_day14.py', 'extra_day14.py', 'ov_day14.py', 'fany_day14.py', 'td_day14.py'):
    cp(S + f, D + f.replace('day14', 'day16'))
s = io.open('tmp/x1214/day_chain14.py', encoding='utf-8').read()
old_wait = "while not os.path.exists('tmp/x1213/ov_n/bleague.done'):\n    time.sleep(30)\nW('B.LEAGUE の回し直しが終わった＝昼の鎖を始める')"
assert old_wait in s
s = s.replace(old_wait, "while 'おわり' not in io.open('tmp/x1215/night_chain15.txt', encoding='utf-8').read():\n    time.sleep(60)\nW('夜通しの鎖が終わった＝昼の鎖を始める')")
for a, b in REP:
    s = s.replace(a, b)
s = s.replace("D = 'tmp/x1214/day/'", "D = '%s'" % D)
assert 'x1214' not in s
io.open('tmp/x1216/day_chain16.py', 'w', encoding='utf-8').write(s)
print('ok day_chain16.py')
