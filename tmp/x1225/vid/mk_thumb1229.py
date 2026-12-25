# -*- coding: utf-8 -*-
# 12/29 の表紙の道具を 12/28（thumb1228b.py）から写す。名前＝rows1229_*.json にあるものだけ
import io
X = 'C:/Users/user/oshinavi/tmp/x1225/vid/'
s = io.open(X + 'thumb1228b.py', encoding='utf-8').read()
a, b = s.index('CFG = ['), s.index('def gtext')
s = s[:a] + '''CFG = [
    dict(k='owarai', pic=DL + 'kotatsu_owarai_1229_%s.png' % OP, l1='12/29(火) 発売', l2='お笑い', l3='朝10時・夜7時の発売', l4='こたつの中が まるごと海！',
         names=['金属バット', '三遊亭兼好', 'ミカボ', 'ミックストマトジュース'],
         STROKE=(54, 12, 36), GLOW=(230, 120, 60), HL=(255, 206, 110), CHIP=(190, 60, 40)),
    dict(k='jpop', pic=DL + 'tori_jpop_1229_%s.png' % JP, l1='12/29(火) 発売', l2='J-POP・アイドル', l3='朝11時・昼12時の先行、夜の発売', l4='忘れもの駅の 歌う小鳥',
         names=['ザ・クロマニヨンズ', 'NMB48', 'スプスラッシュ', "Darli'a"],
         STROKE=(12, 18, 50), GLOW=(90, 110, 210), HL=(255, 222, 120), CHIP=(40, 60, 140)),
]
''' + s[b:]
s = s.replace("'s12_q3'", "'s06_c'").replace("'s05_q'", "'s02_r3'").replace('1228', '1229').replace('12/28', '12/29')
s = s.replace("sys.argv[3] + '/thumb_1229.jpg'", "'%sthumb_1229.jpg'" % X)
compile(s, 't', 'exec')
io.open(X + 'thumb1229.py', 'w', encoding='utf-8').write(s)
