# -*- coding: utf-8 -*-
import io, json
D = 'C:/Users/user/oshinavi/tmp/x1222/vid/'
R = json.load(io.open(D + 'readings.json', encoding='utf-8'))
for n in ['かが屋', 'エバース', '中田カウス', 'タカアンドトシ', 'ダブルヒガシ', 'ナイツ', '銀シャリ', '見取り図', '島田珠代', 'あぁ～しらき', 'キンタロー。', '三四郎',
          'Chage', 'KANA-BOON', '三浦大知', '林部智史', 'モーニング娘。’26', 'モーニング娘。', 'きゃりーぱみゅぱみゅ', '加藤登紀子', 'SPECIAL OTHERS', 'lynch.', 'No Buses', 'THE COLLECTORS']:
    print(n, '→', R.get(n))
