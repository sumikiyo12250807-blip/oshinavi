# -*- coding: utf-8 -*-
# 12/25 の候補の読みが readings.json にあるか・稲葉浩志の行の全文
import io, json
D = 'C:/Users/user/oshinavi/tmp/x1221/vid/'
R = json.load(io.open(D + 'readings.json', encoding='utf-8'))
for n in ['古今亭菊志ん', '柳亭市馬', '林家つる子', '桂吉の丞', '桂米團治', '三遊亭兼好', '隅田川馬石', '沢田研二', '海援隊', '稲葉浩志', 'ゴダイゴ', 'Godiego', 'チキン ガーリック ステーキ', 'RED-i', 'アイドルカレッジ']:
    print(n, '→', R.get(n))
for f in ('rows1225_jpop.json', 'rows1225_owarai.json'):
    for r in json.load(io.open(D + f, encoding='utf-8')):
        if r['ids'][0] in (59222, 68455, 66972, 65427, 55306):
            print(json.dumps(r, ensure_ascii=False)[:600])
