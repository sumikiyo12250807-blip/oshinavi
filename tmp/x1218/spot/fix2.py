# -*- coding: utf-8 -*-
# 12/18 13:1x 抜き打ち 組2 の 🔴 を直す（売り場で確かめた事実＝result_2.md）
#  5223 大阪 1/7 一般＝ぴあ「予定枚数終了」→ 売り切れの印（車いす席は販売中のまま）
#  29602 埼玉 12/19 一般＝e+ の締切は 12/18 23:59（カードは 18:00）
#  52418 繁昌亭 2/18〜2/21＝ぴあの締切は各公演日の前日 23:59（カードは発売日で締めていた）
#  67459 すてねこキャッツ撮影会＝犬乃かりんの枠は販売終了（売り切れの印）・県＝東京（売り場の住所 東京都豊島区）
import io, sys
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
p = R + 'index.html'
text = io.open(p, encoding='utf-8', newline='').read()
s, end, E = C.locate(text)
by = {e['id']: e for e in E}
T = '2026-12-18'
n = 0
t = by[5223]['tickets'][2]
assert t['type'].startswith('一般発売（大阪 R9年 1/7公演）') and not t.get('soldout')
t['soldout'] = True; t['soldoutSince'] = T; n += 1
t = by[29602]['tickets'][5]
assert t['type'] == '先着一般発売（埼玉 12/19公演）〜12/18 18:00'
t['type'] = '先着一般発売（埼玉 12/19公演）〜12/18 23:59'; n += 1
for i, (d, end_d, md) in enumerate([('2/18', '2027-02-17', '2/17'), ('2/19', '2027-02-18', '2/18'), ('2/20', '2027-02-19', '2/19'), ('2/21', '2027-02-20', '2/20')]):
    t = by[52418]['tickets'][i]
    assert t['type'].startswith('一般発売（大阪 R9年 %s公演）' % d) and t['type'].endswith('発売'), t['type']
    t['type'] = t['type'] + '〜R9年 %s 23:59' % md
    t['date'] = end_d; n += 1
e = by[67459]
t = e['tickets'][5]
assert t['type'].startswith('犬乃かりん') and not t.get('soldout')
t['soldout'] = True; t['soldoutSince'] = T; n += 1
assert not e.get('prefecture')
e['prefecture'] = '東京'; n += 1
nl = '\r\n' if '\r\n' in text[:s] else '\n'
new = text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:]
io.open(p, 'w', encoding='utf-8', newline='').write(new)
print('直した', n)
