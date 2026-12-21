# -*- coding: utf-8 -*-
# 12/21 動画の J-POP の行：65427（出演欄がバンドの方の名前＝「古田たかし」で出る）は 55306 と同じ公演（沢田研二・愛知 2/2）
#  ＝動画では 沢田研二 の1行にまとめる（ids と券種を足すだけ・公開ページのカードは触らない）
import json, io
P = 'C:/Users/user/oshinavi/tmp/x1221/vid/rows1225_jpop.json'
r = json.load(io.open(P, encoding='utf-8'))
a = [x for x in r if x['ids'] == [65427]]
b = [x for x in r if x['ids'] == [55306]]
assert len(a) == 1 and len(b) == 1 and a[0]['event'] == b[0]['event'] == '沢田研二' and a[0]['pref'] == b[0]['pref'] == '愛知'
b[0]['ids'] = [55306, 65427]
b[0]['types'] = b[0]['types'] + a[0]['types']
r = [x for x in r if x is not a[0]]
io.open(P, 'w', encoding='utf-8').write(json.dumps(r, ensure_ascii=False, indent=1))
print('ok', len(r), [x['name'] for x in r])
