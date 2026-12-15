# -*- coding: utf-8 -*-
import io, json
R = json.load(io.open('C:/Users/user/oshinavi/tmp/x1215/vid/readings.json', encoding='utf-8'))
N = ['中川家', '博多華丸・大吉', '桂文枝', '空気階段', '立川志の輔', '兵動大樹', 'かが屋', '神田伯山', '西川きよし', 'オール阪神・巨人', 'COWCOW', 'ナイツ',
     'UVERworld', 'ORANGE RANGE', 'ウルフルズ', 'スキマスイッチ', '東京スカパラダイスオーケストラ', '相川七瀬', '徳永英明', 'Plastic Tree', 'スターダスト☆レビュー', '布施明', '加藤登紀子', '真心ブラザーズ']
o = io.open('C:/Users/user/oshinavi/tmp/x1215/vid/read_check1219.txt', 'w', encoding='utf-8')
for n in N:
    o.write('%s\t%s\n' % (n, R.get(n, '――無い')))
o.close()
