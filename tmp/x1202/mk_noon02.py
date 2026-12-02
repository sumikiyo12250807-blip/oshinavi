# -*- coding: utf-8 -*-
# 12/2 昼の便の道具を 12/1 の写しから作る＋e+ の公演の抜けの番人（gate_eplus_tour_shows --third）を足す
#   （12/2 抜き打ち 38925 舟木一夫 長野 4/9＝手順書 day には 11/13 から書いてあるのに、毎日写す昼の道具に入っていなかった）
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('tmp/x1201/noon01.py', encoding='utf-8').read()
s = s.replace('noon01', 'noon02').replace("'tmp/x1201/'", "'tmp/x1202/'").replace("'2026-12-01'", "'2026-12-02'") \
     .replace('datetime.date(2026, 12, 1)', 'datetime.date(2026, 12, 2)').replace('12/1 昼', '12/2 昼')
old = "# 4) ぴあの見直し 今日の組"
add = '''# 3b) 🆕12/2 e+ の公演の抜け（reconcile_eplus は登録済みのページしか開かない＝同じ催しに足された公演は見えない）
#   e+ を同時に叩かないので reconcile_eplus のあと。鳴った分は報告だけ（足すのはあたしが売り場の受付を見てから）
tt = run(['tools/gate_eplus_tour_shows.py', '--third'], 'noon02_tour.txt')
W('e+ 公演の抜け %s' % ' '.join(tt.strip().splitlines()[1:2]))

'''
assert old in s
s = s.replace(old, add + old, 1)
assert 'noon01' not in s and 'x1201' not in s
io.open('tmp/x1202/noon02.py', 'w', encoding='utf-8').write(s)
print('noon02.py を作った')
