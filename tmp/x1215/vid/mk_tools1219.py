# -*- coding: utf-8 -*-
# 12/18 のインスタ・ページ・公開の道具を 12/19 用に写す
import io
S = 'C:/Users/user/oshinavi/tmp/x1214/vid/'
D = 'C:/Users/user/oshinavi/tmp/x1215/vid/'
for a, b in (('insta1218.py', 'insta1219.py'), ('sns_page1218.py', 'sns_page1219.py'), ('pub_sns1218.py', 'pub_sns1219.py')):
    s = io.open(S + a, encoding='utf-8').read()
    s = s.replace("'12/17' not in s", "'12/18' not in s")
    s = s.replace('x1214', 'x1215').replace('1218', '1219').replace('12/18', '12/19').replace('12月18日', '12月19日')
    s = s.replace("], 17):", "], 19):").replace('J-POP・アイドル', 'J-POP')
    assert '1218' not in s and '12月18日' not in s
    io.open(D + b, 'w', encoding='utf-8').write(s)
io.open(D + 'sns_note1219.txt', 'w', encoding='utf-8').write(
    '12/19(土) 発売の2本＝お笑い・落語（1分23秒・38件）と J-POP（1分15秒・60件以上）。動画は大きい版（Downloads の oshinavi_1219_owarai_matome.mp4・oshinavi_1219_jpop_matome.mp4）。表紙は Downloads/oshinavi_1219_owarai_thumb.jpg・oshinavi_1219_jpop_thumb.jpg。インスタは Downloads/インスタ用/ の 19・20 番（X 用の小さい版・表紙は一覧のまんなかに入る形）\n')
print('ok')
