# -*- coding: utf-8 -*-
# 読みの裏取り（readings_check1226.md）を readings.json に足し、あぁ～しらき（未確認）を外し、モーニング娘。は「’26」を読まない形にする
import io, json
D = 'C:/Users/user/oshinavi/tmp/x1222/vid/'
R = json.load(io.open(D + 'readings.json', encoding='utf-8'))
R.update({'エバース': 'えばーす', 'ダブルヒガシ': 'だぶるひがし', 'ナイツ': 'ないつ', '島田珠代': 'しまだ たまよ',
          'キンタロー。': 'きんたろー', 'Chage': 'ちゃげ', 'KANA-BOON': 'かなぶーん', '三浦大知': 'みうら だいち',
          'モーニング娘。': 'もーにんぐむすめ', 'きゃりーぱみゅぱみゅ': 'きゃりーぱみゅぱみゅ', '加藤登紀子': 'かとう ときこ'})
io.open(D + 'readings.json', 'w', encoding='utf-8').write(json.dumps(R, ensure_ascii=False, indent=1))
p = D + 'lyrics1226.py'
s = io.open(p, encoding='utf-8').read()
for x, y in (("'@@島田珠代@@と @@あぁ～しらき@@と @@キンタロー。@@'", "'@@島田珠代@@と @@キンタロー。@@'"),
             ("'@@モーニング娘。’26@@'", "'@@モーニング娘。@@'")):
    assert x in s, x
    s = s.replace(x, y)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
