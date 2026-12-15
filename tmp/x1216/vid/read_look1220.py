# -*- coding: utf-8 -*-
# 12/20 の歌に入れたい名前の読みが readings.json にあるか
import io, json
R = json.load(io.open('C:/Users/user/oshinavi/tmp/x1216/vid/readings.json', encoding='utf-8'))
NAMES = ['COWCOW', '中田カウス', '銀シャリ', '笑い飯', 'ガクテンソク', '神田伯山', '三遊亭兼好', 'あなたとネ', 'ドンデコルテ', 'ビスケットブラザーズ',
         'トータルテンボス', 'テンダラー', 'もりやすバンバンビガロ',
         'クレイジーケンバンド', '林部智史', '武部聡志', '斉藤由貴', 'MEME', 'ビードローズ', 'NMB48', 'BABY BLOOM', '黎', 'MiMi']
o = io.open('C:/Users/user/oshinavi/tmp/x1216/vid/read_look1220.txt', 'w', encoding='utf-8')
for n in NAMES:
    o.write('%s ｜%s\n' % (n, R.get(n, '❌ 無い')))
o.write('全部 %d\n' % len(R))
