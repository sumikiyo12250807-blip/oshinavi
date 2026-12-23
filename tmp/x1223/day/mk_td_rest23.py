# -*- coding: utf-8 -*-
# td_day23 が番人の1件（今日の公演・確かめるまでに締め切られた）で止まった＝集め直さず、組み上がり built.json から外す段だけやり直す td_rest23.py を作る
# 直し：外す段の判定を stdout だけでなく stderr も見る（番人の集計の行がどちらに出ても拾う）
import io
D = 'C:/Users/user/oshinavi/tmp/x1223/day/'
s = io.open(D + 'td_day23.py', encoding='utf-8').read()
a = "run(['tools/ticketdive_harvest.py'"
b = "g = run(['tools/gate_ticketdive_slots.py', '--built', D + 'built.json'])\n"
i = s.index(a); j = s.index(b)
s = s[:i] + s[j:]
s = s.replace("re.search(r'ng=0 ', g.stdout)", "re.search(r'ng=0 ', g.stdout + g.stderr)")
s = s.replace("re.search(r'ng=(\\d+) fetcherr=(\\d+)', g.stdout)", "re.search(r'ng=(\\d+) fetcherr=(\\d+)', g.stdout + g.stderr)")
s = s.replace("D + 'td_inject.txt', 'w'", "D + 'td_inject_rest23.txt', 'w'")
s = s.replace('12/23 昼の収集（commit だけ）：TicketDive', '12/23 夕（commit だけ）：昼の TicketDive の続き＝番人の1件（今日の公演・確かめるまでに締め切られた）を外して')
assert 'ticketdive_harvest' not in s and 'g.stdout + g.stderr)' in s and 'td_inject_rest23' in s
io.open(D + 'td_rest23.py', 'w', encoding='utf-8').write(s)
print('ok')
