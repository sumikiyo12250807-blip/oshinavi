# -*- coding: utf-8 -*-
# コピーのボタンのページの道具を 12/15 から 12/16 に写す（sns_page1216.py・pub_sns1216.py）
import io
for a, b in (('sns_page1215.py', 'sns_page1216.py'), ('pub_sns1215.py', 'pub_sns1216.py')):
    s = io.open('C:/Users/user/oshinavi/tmp/x1211/vid/' + a, encoding='utf-8').read()
    s = s.replace('x1211/vid', 'x1212/vid').replace('1215', '1216')
    io.open('C:/Users/user/oshinavi/tmp/x1212/vid/' + b, 'w', encoding='utf-8').write(s)
io.open('C:/Users/user/oshinavi/tmp/x1212/vid/sns_note1216.txt', 'w', encoding='utf-8').write(
    '12/16(水) 発売の2本＝お笑い・落語（1分30秒・20件）と J-POP（1分16秒・16件）。表紙は Downloads/oshinavi_1216_owarai_thumb.jpg・oshinavi_1216_jpop_thumb.jpg。インスタは Downloads/インスタ用/ の 13・14 番（X 用の小さい版・表紙は一覧のまんなかに入る形）\n')
print('ok')
