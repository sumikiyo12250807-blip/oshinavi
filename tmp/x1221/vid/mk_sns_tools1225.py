# -*- coding: utf-8 -*-
# 12/25 の SNS ページの道具を 12/24 から写す（sns_page1225.py・pub_sns1225.py）
#  12/25 は名前が5つずつ＝YouTube タイトルのタグは名前5つ＋#oshinavi（12/24 で広げた assert のままで通る）
import io
S = 'C:/Users/user/oshinavi/tmp/x1220/vid/'
X = 'C:/Users/user/oshinavi/tmp/x1221/vid/'
s = io.open(S + 'sns_page1224.py', encoding='utf-8').read()
s = s.replace('tmp/x1220/vid/', 'tmp/x1221/vid/').replace('sns_1224', 'sns_1225').replace('sns_note1224', 'sns_note1225').replace('12/24', '12/25')
io.open(X + 'sns_page1225.py', 'w', encoding='utf-8').write(s)
p = io.open(S + 'pub_sns1224.py', encoding='utf-8').read()
p = p.replace('tmp/x1220/vid/', 'tmp/x1221/vid/').replace('sns_1224', 'sns_1225').replace('sns1224pub', 'sns1225pub')
p = p.replace('12月24日発売', '12月25日発売').replace("'12/24' in s", "'12/25' in s").replace("'12/23' not in s", "'12/24' not in s")
io.open(X + 'pub_sns1225.py', 'w', encoding='utf-8').write(p)
io.open(X + 'sns_note1225.txt', 'w', encoding='utf-8').write(
    '動画はまだできていない（曲の取り込みの OK 待ち）＝文だけ先に。名前・時刻は発売の一覧（rows1225）と歌詞の行だけ。曲：お笑い＝クリスマスのロカビリー（1分21秒）・J-POP＝60年代ふうのクリスマスポップ（1分51秒）。ねこはすちこの家のぶんちゃん（キジ白）とララちゃん（三毛）。表紙は絵ができてから。')
for f in (X + 'sns_page1225.py', X + 'pub_sns1225.py'):
    t = io.open(f, encoding='utf-8').read()
    assert 'x1220' not in t and '1224' not in t, (f, [l for l in t.splitlines() if 'x1220' in l or '1224' in l][:5])
print('ok')
