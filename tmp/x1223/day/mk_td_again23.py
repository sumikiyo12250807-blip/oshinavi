# -*- coding: utf-8 -*-
# td_day23 に「番人の集計の行を stderr でも拾う」直しを入れる（明日から写す元）＋ 集めからやり直す td_again23.py を作る
import io
D = 'C:/Users/user/oshinavi/tmp/x1223/day/'
s = io.open(D + 'td_day23.py', encoding='utf-8').read()
s = s.replace("re.search(r'ng=0 ', g.stdout)", "re.search(r'ng=0 ', g.stdout + g.stderr)")
s = s.replace("re.search(r'ng=(\\d+) fetcherr=(\\d+)', g.stdout)", "re.search(r'ng=(\\d+) fetcherr=(\\d+)', g.stdout + g.stderr)")
assert s.count('g.stdout + g.stderr)') == 2
io.open(D + 'td_day23.py', 'w', encoding='utf-8').write(s)
t = s.replace("D + 'td_inject.txt', 'w'", "D + 'td_inject_again23.txt', 'w'")
t = t.replace('12/23 昼の収集（commit だけ）：TicketDive', '12/23 夕（commit だけ）：昼の TicketDive が番人で止まった分を集めからやり直し＝TicketDive')
assert 'td_inject_again23' in t
io.open(D + 'td_again23.py', 'w', encoding='utf-8').write(t)
print('ok')
