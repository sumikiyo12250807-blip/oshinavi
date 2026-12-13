# -*- coding: utf-8 -*-
# 12/18 発売の歌に入れる名前の読み（よく知られた名前だけ・無い分を足す）＋どれが足されたかを書く
import io, json
P = 'C:/Users/user/oshinavi/tmp/x1214/vid/readings.json'
R = json.load(io.open(P, encoding='utf-8'))
ADD = {'三遊亭好楽': 'さんゆうてい こうらく', '三遊亭小遊三': 'さんゆうてい こゆうざ', '春風亭一之輔': 'しゅんぷうてい いちのすけ',
       '林家たい平': 'はやしや たいへい', '柳家三三': 'やなぎや さんざ', '柳家喬太郎': 'やなぎや きょうたろう', '柳家花緑': 'やなぎや かろく',
       'NON STYLE': 'のんすたいる', '石田明': 'いしだ あきら',
       'ギャロ': 'ぎゃろ', 'ザ・ワイルドワンズ': 'ざ わいるどわんず', '半崎美子': 'はんざき よしこ', 'イモ欽トリオ': 'いもきん とりお',
       '氷川きよし': 'ひかわ きよし', '沢田研二': 'さわだ けんじ', '黒夢': 'くろゆめ'}
o = io.open('C:/Users/user/oshinavi/tmp/x1214/vid/add_read1218.txt', 'w', encoding='utf-8')
for k, v in ADD.items():
    if R.get(k):
        o.write('%s\tもとから %s%s\n' % (k, R[k], '' if R[k] == v else '  ⚠️ 今回の案 ' + v))
    else:
        R[k] = v
        o.write('%s\t足した %s\n' % (k, v))
io.open(P, 'w', encoding='utf-8').write(json.dumps(R, ensure_ascii=False, indent=1))
print('ok')
