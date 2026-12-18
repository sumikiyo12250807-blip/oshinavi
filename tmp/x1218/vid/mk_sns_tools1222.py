# -*- coding: utf-8 -*-
# 12/21 の SNS の道具（事実・表紙・インスタ・ページ・公開）を 12/22 用に写す（日付と置き場だけ置き換え）
import io
S = 'C:/Users/user/oshinavi/tmp/x1217/vid/'
D = 'C:/Users/user/oshinavi/tmp/x1218/vid/'
for a, b in (('sns_facts1221.py', 'sns_facts1222.py'), ('thumb1221.py', 'thumb1222.py'), ('insta1221.py', 'insta1222.py'),
             ('sns_page1221.py', 'sns_page1222.py'), ('pub_sns1221.py', 'pub_sns1222.py')):
    s = io.open(S + a, encoding='utf-8').read()
    s = s.replace("'12/20' not in s", "'12/21' not in s")
    s = s.replace('tmp/x1217/vid/', 'tmp/x1218/vid/').replace('1221', '1222').replace('12/21', '12/22').replace('12月21日', '12月22日')
    s = s.replace("enumerate([('jpop', 'J-POP'), ('owarai', 'お笑い')], 23)", "enumerate([('jpop', 'J-POP'), ('owarai', 'お笑い')], 25)")
    s = s.replace('(月)', '(火)').replace('（月）', '（火）')
    assert '1221' not in s, a
    io.open(D + b, 'w', encoding='utf-8').write(s)
    print(b, '残り x1217:', s.count('x1217'))
io.open(D + 'sns_note1222.txt', 'w', encoding='utf-8').write(
    '12/22(火) 発売の2本＝お笑い（59秒・9件・お正月の話）と J-POP・アイドル（1分・6件・赤いリボンの話）。'
    '動画は大きい版（Downloads の oshinavi_1222_owarai_matome.mp4・oshinavi_1222_jpop_matome.mp4）。'
    '表紙は Downloads/oshinavi_1222_owarai_thumb.jpg・oshinavi_1222_jpop_thumb.jpg。'
    'インスタは Downloads/インスタ用/ の 25・26 番（X 用の小さい版・表紙は一覧のまんなかに入る形）\n')
print('ok')
