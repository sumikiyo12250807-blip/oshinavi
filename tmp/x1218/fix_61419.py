# -*- coding: utf-8 -*-
# 12/18 昼：61419 の重なり＝足し算で入った枠と手で直した枠が同じ受付 → 手で直した方を外す
import io, sys
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
p = R + 'index.html'
text = io.open(p, encoding='utf-8', newline='').read()
s, end, E = C.locate(text)
e = [x for x in E if x['id'] == 61419][0]
T = e['tickets']
assert len(T) == 2 and T[1]['type'] == '一般発売（チケットぴあ）【自由席】（兵庫 R9年 1/16公演）〜1/16 14:00' and T[0]['date'] == '2027-01-16'
e['tickets'] = [T[0]]
nl = '\r\n' if '\r\n' in text[:s] else '\n'
io.open(p, 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:])
print('残した', e['tickets'])
