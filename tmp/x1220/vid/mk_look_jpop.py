# -*- coding: utf-8 -*-
# 12/24 J-POP「片方の手袋」12枚を確認ページに並べる（JPG に縮めて置く）
import os, io
from PIL import Image
D = 'C:/Users/user/oshinavi/tmp/x1220/vid/look_jpop/'
os.makedirs(D, exist_ok=True)
CAP = [
 '北海道の雪の駅。赤い手袋が片方、風にさらわれた',
 '手袋は夕焼けの空へ、高く高く',
 '夜空を走る雪の結晶の列車に乗って、南へ',
 '姐さんも夜行列車で追いかける',
 '北海道から東京まで、赤い点線の旅',
 'イブの東京、光の海へ舞い降りる',
 '大きなツリーの根もとに、ふわり',
 '「あった！」',
 '手袋の中に子ねこのぶんちゃん。そばにはララちゃん',
 'ぶんちゃんを抱っこ。ララちゃんもすりすり',
 'イブの夜、みんなで oshinavi.jp',
 '手袋は2つそろって、ぶんちゃんとララちゃんのベッドに',
]
rows = []
for i in range(1, 13):
    im = Image.open('C:/Users/user/Downloads/xmas_jpop_1224_s%02d.png' % i).convert('RGB')
    im.thumbnail((900, 600))
    im.save(D + 's%02d.jpg' % i, quality=82)
    rows.append('<figure><img src="s%02d.jpg" alt=""><figcaption>%d. %s</figcaption></figure>' % (i, i, CAP[i-1]))
html = '''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>12/24 J-POP 片方の手袋（12枚）</title><style>
body{margin:0;background:#101a2c;color:#eef2fb;font-family:sans-serif}
h1{font-size:18px;padding:14px 14px 0}
p.n{padding:0 14px;font-size:14px;opacity:.85}
figure{margin:14px}img{width:100%;border-radius:10px;display:block}
figcaption{font-size:16px;padding:6px 2px}
</style></head><body><h1>12/24 J-POP「片方の手袋」12枚</h1>
<p class="n">色鉛筆の絵本。9枚目から、ぶんちゃん（キジ白）とララちゃん（三毛）が出てきます。絵の下の1行は、動画で絵の下に出す読み札の案です。</p>
''' + '\n'.join(rows) + '</body></html>'
io.open(D + 'index.html', 'w', encoding='utf-8').write(html)
print('ok')
