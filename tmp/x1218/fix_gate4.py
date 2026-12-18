# -*- coding: utf-8 -*-
# 12/18 昼：今日発売の番人の4枠をぴあのページどおりに（gate4.txt・gate2.txt）
#  64185 東京 12/25 一般・64750 国立名人会・68160 1月国立演芸場寄席＝予定枚数終了 → 売り切れの印（締切は公演日の前日にしない＝分からない）
#  61419 ラグビー 自由席＝本日発売初日〜R9年 1/16 14:00
import io, sys
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
p = R + 'index.html'
text = io.open(p, encoding='utf-8', newline='').read()
s, end, E = C.locate(text)
by = {e['id']: e for e in E}
T = '2026-12-18'
done = []
for i, head in ((64185, '一般発売（東京 12/25公演）12/18 10:00発売'), (64750, '一般発売（東京 R9年 1/2公演）12/18 10:00発売'), (68160, '一般発売（東京 R9年 1/25〜1/29公演）12/18 10:00発売')):
    ts = [t for t in by[i]['tickets'] if t.get('type') == head]
    assert len(ts) == 1, (i, [t.get('type') for t in by[i]['tickets']])
    ts[0]['soldout'] = True; ts[0]['soldoutSince'] = T
    done.append(i)
ts = [t for t in by[61419]['tickets'] if t.get('type') == '一般発売（チケットぴあ）（兵庫 R9年 1/16公演）12/18 12:00発売']
assert len(ts) == 1, [t.get('type') for t in by[61419]['tickets']]
ts[0]['type'] = '一般発売（チケットぴあ）【自由席】（兵庫 R9年 1/16公演）〜1/16 14:00'
ts[0]['date'] = '2027-01-16'
ts[0].setdefault('startDate', T)
done.append(61419)
nl = '\r\n' if '\r\n' in text[:s] else '\n'
io.open(p, 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:])
print('直した', done)
print([t.get('type') for t in by[61419]['tickets']])
