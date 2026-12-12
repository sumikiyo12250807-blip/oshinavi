# -*- coding: utf-8 -*-
import io, json
R = json.load(io.open('C:/Users/user/oshinavi/tmp/x1212/vid/readings.json', encoding='utf-8'))
N = ['もりやすバンバンビガロ', '三遊亭円丈', '古今亭菊之丞', '空気階段', '見取り図リリー', '豪快キャプテン', 'ザ・ニュースペーパー', '小林ゆう',
     'NMB48', 'IKENOBOYS',
     '松平健', '森友嵐士', '麻倉もも', 'THE COLLECTORS', '南こうせつ', '堀内孝雄', '辛島美登里', '新しい学校のリーダーズ',
     '原田真二', 'THEカルテット', '由紀さおり・安田祥子', 'Gakushi', 'ブルボンズ']
o = io.open('C:/Users/user/oshinavi/tmp/x1212/vid/have_read.txt', 'w', encoding='utf-8')
for n in N:
    o.write('%s\t%s\n' % (n, R.get(n, '（ない）')))
