# -*- coding: utf-8 -*-
# 12/17 の SNS ページ・公開・インスタの道具を 12/18 用に写す
import io
X13 = 'C:/Users/user/oshinavi/tmp/x1213/vid/'
X14 = 'C:/Users/user/oshinavi/tmp/x1214/vid/'
def port(src, dst, pairs):
    s = io.open(X13 + src, encoding='utf-8').read()
    for a, b in pairs:
        assert a in s, (src, a)
        s = s.replace(a, b)
    io.open(X14 + dst, 'w', encoding='utf-8').write(s)
port('sns_page1217.py', 'sns_page1218.py', [('tmp/x1213/vid/', 'tmp/x1214/vid/'), ('sns_1217', 'sns_1218'), ('sns_note1217', 'sns_note1218'),
     ('<title>12/17 SNS の文</title>', '<title>12/18 SNS の文</title>'), ('<h1>12/17 発売', '<h1>12/18 発売')])
port('pub_sns1217.py', 'pub_sns1218.py', [('tmp/x1213/vid/', 'tmp/x1214/vid/'), ('sns_1217', 'sns_1218'), ('sns1217pub', 'sns1218pub'),
     ('12月17日発売', '12月18日発売'), ("'12/17' in s", "'12/18' in s"), ("'12/16' not in s", "'12/17' not in s")])
port('insta1217.py', 'insta1218.py', [('tmp/x1213/vid/', 'tmp/x1214/vid/'), ('sns_1217', 'sns_1218'), ("'J-POP'), ('owarai', 'お笑い')], 15)", "'J-POP'), ('owarai', 'お笑い')], 17)"),
     ('12月17日', '12月18日'), ('oshinavi_1217_', 'oshinavi_1218_')])
io.open(X14 + 'sns_note1218.txt', 'w', encoding='utf-8').write(
    '12/18(金) 発売の2本＝お笑い・落語（2分0秒・15件）と J-POP・アイドル（1分14秒・20件以上）。動画は大きい版（Downloads の oshinavi_1218_owarai_matome.mp4・oshinavi_1218_jpop_matome.mp4）。'
    '表紙は Downloads/oshinavi_1218_owarai_thumb.jpg・oshinavi_1218_jpop_thumb.jpg。インスタは Downloads/インスタ用/ の 17・18 番（X 用の小さい版・表紙は一覧のまんなかに入る形）\n')
print('ok')
