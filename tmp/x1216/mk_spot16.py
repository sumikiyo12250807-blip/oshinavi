# -*- coding: utf-8 -*-
# 12/16 抜き打ち：12/15 の sample.py と brief.md を写して日付と seed を直す
import io, os
S = 'C:/Users/user/oshinavi/tmp/x1215/spot/'
D = 'C:/Users/user/oshinavi/tmp/x1216/spot/'
os.makedirs(D, exist_ok=True)
s = io.open(S + 'sample.py', encoding='utf-8').read()
s = s.replace('x1215', 'x1216').replace("TODAY = '2026-12-15'", "TODAY = '2026-12-16'").replace('12152026', '12162026').replace('12/15 抜き打ち', '12/16 抜き打ち')
assert '2026-12-15' not in s and 'x1215' not in s
io.open(D + 'sample.py', 'w', encoding='utf-8', newline='').write(s)
b = io.open(S + 'brief.md', encoding='utf-8').read()
b = b.replace('x1215', 'x1216').replace('12/15 抜き打ち', '12/16 抜き打ち').replace('2026-12-15', '2026-12-16')
io.open(D + 'brief.md', 'w', encoding='utf-8', newline='').write(b)
print(b.count('x1216'), b.count('12/15'))
