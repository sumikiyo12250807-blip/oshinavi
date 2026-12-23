# -*- coding: utf-8 -*-
# 12/17 の tour_add17.py を 12/23 用に写す（e+ 公演の抜け 17件・夜中 0:30 から足す）
import io, re, shutil
s = io.open('C:/Users/user/oshinavi/tmp/x1217/tour_add17.py', encoding='utf-8').read()
s = s.replace("D = 'tmp/x1217/'", "D = 'tmp/x1223/day/'")
s = s.replace('tour_add17', 'tour_add23').replace('tour_report17', 'tour_report23').replace('msg_tour17', 'msg_tour23')
s = s.replace('datetime.datetime(2026, 12, 18, 0, 30)', 'datetime.datetime(2026, 12, 24, 0, 30)')
# 昼の鎖 noon23 は 17:00 で自分から止まった（「おわり」を書かない）＝その待ちは外す
s = re.sub(r"while 'おわり' not in io\.open\(D \+ 'noon17\.txt'.*?\n    time\.sleep\(60\)\n", '', s, flags=re.S)
s = s.replace('昼の鎖 noon17 のおわり', '（昼の鎖は 17:00 で止まった＝待たない）')
s = s.replace('12/18 夜中', '12/24 夜中').replace('12/18 昼', '12/24 昼').replace('12/17 夜中', '12/23 夜中')
s = s.replace('昼の番人 49件・247公演', '12/23 夕の番人 17件・26公演')
s = s.replace('session_01FQDm48dAXPgAGoNjRP5MVi', 'session_01FQDm4BYSMN7nd7NWgPZksK')
assert 'noon17' not in s and '2026, 12, 24, 0, 30' in s and 'x1217' not in s
io.open('C:/Users/user/oshinavi/tmp/x1223/day/tour_add23.py', 'w', encoding='utf-8').write(s)
shutil.copy('C:/Users/user/oshinavi/tmp/gate_eplus_tour_report.txt', 'C:/Users/user/oshinavi/tmp/x1223/day/tour_report23.txt')
print('ok')
