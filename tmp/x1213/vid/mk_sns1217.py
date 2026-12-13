# -*- coding: utf-8 -*-
# 12/16 の SNS ページ・公開・インスタの道具を 12/17 用に写す
import io
X12 = 'C:/Users/user/oshinavi/tmp/x1212/vid/'
X13 = 'C:/Users/user/oshinavi/tmp/x1213/vid/'
def port(src, dst, pairs):
    s = io.open(X12 + src, encoding='utf-8').read()
    for a, b in pairs:
        assert a in s, (src, a)
        s = s.replace(a, b)
    io.open(X13 + dst, 'w', encoding='utf-8').write(s)
port('sns_page1216.py', 'sns_page1217.py', [('tmp/x1212/vid/', 'tmp/x1213/vid/'), ('sns_1216', 'sns_1217'), ('sns_note1216', 'sns_note1217'),
     ('<title>12/15 SNS の文</title>', '<title>12/17 SNS の文</title>'), ('<h1>12/15 発売', '<h1>12/17 発売')])
port('pub_sns1216.py', 'pub_sns1217.py', [('tmp/x1212/vid/', 'tmp/x1213/vid/'), ('sns_1216', 'sns_1217'), ('sns1216pub', 'sns1217pub'),
     ('12月15日発売', '12月17日発売'), ("'12/15' in s", "'12/17' in s"), ("'12/14' not in s", "'12/16' not in s")])
port('insta1216.py', 'insta1217.py', [('tmp/x1212/vid/', 'tmp/x1213/vid/'), ('sns_1216', 'sns_1217'), ("'J-POP'), ('owarai', 'お笑い')], 13)", "'J-POP'), ('owarai', 'お笑い')], 15)"),
     ('12月16日', '12月17日'), ('oshinavi_1216_', 'oshinavi_1217_')])
io.open(X13 + 'sns_note1217.txt', 'w', encoding='utf-8').write(
    '12/17(木) 発売の2本＝お笑い・落語（1分6秒・15件）と J-POP・アイドル（1分45秒・18件）。動画は大きい版（Downloads の oshinavi_1217_owarai_matome.mp4・oshinavi_1217_jpop_matome.mp4）。'
    '表紙は Downloads/oshinavi_1217_owarai_thumb.jpg・oshinavi_1217_jpop_thumb.jpg。インスタは Downloads/インスタ用/ の 15・16 番（X 用の小さい版・表紙は一覧のまんなかに入る形）\n')
print('ok')
