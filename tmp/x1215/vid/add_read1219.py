# -*- coding: utf-8 -*-
# 12/19 発売の歌に入れる名前の読み（よく知られた名前だけ・無い分を足す）＋どれが足されたかを書く
import io, json
P = 'C:/Users/user/oshinavi/tmp/x1215/vid/readings.json'
R = json.load(io.open(P, encoding='utf-8'))
ADD = {'博多華丸・大吉': 'はかた はなまる だいきち', '桂文枝': 'かつら ぶんし', '立川志の輔': 'たてかわ しのすけ', '兵動大樹': 'ひょうどう だいき',
       'かが屋': 'かがや', '神田伯山': 'かんだ はくざん',
       'UVERworld': 'うーばーわーるど', 'ORANGE RANGE': 'おれんじれんじ', 'ウルフルズ': 'うるふるず', 'スキマスイッチ': 'すきますいっち',
       '東京スカパラダイスオーケストラ': 'とうきょう すかぱらだいす おーけすとら', '徳永英明': 'とくなが ひであき'}
o = io.open('C:/Users/user/oshinavi/tmp/x1215/vid/add_read1219.txt', 'w', encoding='utf-8')
for k, v in ADD.items():
    if R.get(k):
        o.write('%s\tもとから %s%s\n' % (k, R[k], '' if R[k] == v else '  ⚠️ 今回の案 ' + v))
    else:
        R[k] = v
        o.write('%s\t足した %s\n' % (k, v))
io.open(P, 'w', encoding='utf-8').write(json.dumps(R, ensure_ascii=False, indent=1))
print('ok')
