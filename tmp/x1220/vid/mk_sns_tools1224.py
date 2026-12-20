# -*- coding: utf-8 -*-
# 12/24 の SNS ページの道具を 12/23 から写す（sns_page1224.py・pub_sns1224.py）
#  🆕 12/24 は名前が少ない（お笑い4・J-POP 3）＝YouTube タイトルのタグは「名前＋#oshinavi」で6つ以下
#  sns_1224.txt の # 行の最後に書いた #oshinavi は外して、道具が頭に足す形にそろえる
import io, re
S = 'C:/Users/user/oshinavi/tmp/x1219/vid/'
X = 'C:/Users/user/oshinavi/tmp/x1220/vid/'
t = io.open(X + 'sns_1224.txt', encoding='utf-8').read()
t = '\n'.join((l.replace(' #oshinavi', '') if l.startswith('#') else l) for l in t.split('\n'))
io.open(X + 'sns_1224.txt', 'w', encoding='utf-8').write(t)
s = io.open(S + 'sns_page1223.py', encoding='utf-8').read()
s = s.replace('tmp/x1219/vid/', 'tmp/x1220/vid/').replace('sns_1223', 'sns_1224').replace('sns_note1223', 'sns_note1224').replace('12/23', '12/24')
a = "    assert ytt.count('#') == 6, ('タグが名前5つ＋#oshinavi でない', ytt)"
assert s.count(a) == 1
s = s.replace(a, "    assert 2 <= ytt.count('#') <= 6 and ytt.endswith('#oshinavi'), ('タグが名前＋#oshinavi でない', ytt)")
io.open(X + 'sns_page1224.py', 'w', encoding='utf-8').write(s)
p = io.open(S + 'pub_sns1223.py', encoding='utf-8').read()
p = p.replace('tmp/x1219/vid/', 'tmp/x1220/vid/').replace('sns_1223', 'sns_1224').replace('sns1223pub', 'sns1224pub')
p = p.replace('12月23日発売', '12月24日発売').replace("'12/23' in s", "'12/24' in s").replace("'12/22' not in s", "'12/23' not in s")
io.open(X + 'pub_sns1224.py', 'w', encoding='utf-8').write(p)
io.open(X + 'sns_note1224.txt', 'w', encoding='utf-8').write(
    '動画はまだ試しの段階（OK のあと書き出し）。名前・時刻・件数は発売の一覧（rows1224）の行だけ。曲：お笑い＝クリスマスのラグタイム（1分40秒）・J-POP＝アコースティックの冬の歌（1分26秒）。ねこはすちこの家のぶんちゃん（キジ白）とララちゃん（三毛）。')
print('ok')
