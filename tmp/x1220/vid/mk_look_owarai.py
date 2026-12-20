# -*- coding: utf-8 -*-
# 12/24 お笑い「サンタを待つ夜」12枚を確認ページに並べる（JPG に縮めて置く）
import os, io
from PIL import Image
D = 'C:/Users/user/oshinavi/tmp/x1220/vid/look_owarai/'
os.makedirs(D, exist_ok=True)
CAP = [
 'イブの夜、ちいさな姐さんとぶんちゃん・ララちゃんがサンタさんを待つ',
 '寝ない作戦。ほっぺをむにっ、ぶんちゃんは耳にふーっ',
 'クッキーと鈴のひもで、サンタさんをつかまえる仕掛け',
 'うとうと…みんなそろって寝ちゃった',
 '「チリン！」…鳴らしたのはララちゃんのしっぽ',
 '「どすん！」…落ちてきたのは雪のかたまり',
 '3度目は本物！でもお尻が暖炉につっかえた',
 'ひっぱって、こちょこちょ',
 'サンタさん大笑い、「すぽーん！」',
 'ツリーの電飾がぜんぶ点いて、トナカイも大笑い',
 '「笑わせてくれたお礼に」お笑いライブのチケット',
 'クリスマスの朝。暖炉にはお尻のあと',
]
rows = []
for i in range(1, 13):
    im = Image.open('C:/Users/user/Downloads/xmas_owarai_1224_s%02d.png' % i).convert('RGB')
    im.thumbnail((900, 600))
    im.save(D + 's%02d.jpg' % i, quality=82)
    rows.append('<figure><img src="s%02d.jpg" alt=""><figcaption>%d. %s</figcaption></figure>' % (i, i, CAP[i-1]))
html = '''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>12/24 お笑い サンタを待つ夜（12枚）</title><style>
body{margin:0;background:#1d1410;color:#fbeee0;font-family:sans-serif}
h1{font-size:18px;padding:14px 14px 0}
p.n{padding:0 14px;font-size:14px;opacity:.85}
figure{margin:14px}img{width:100%;border-radius:10px;display:block}
figcaption{font-size:16px;padding:6px 2px}
</style></head><body><h1>12/24 お笑い「サンタを待つ夜」12枚</h1>
<p class="n">ちいさな姐さんと、ぶんちゃん（キジ白）・ララちゃん（三毛）。絵の下の1行は、動画で絵の下に出す読み札の案です。</p>
''' + '\n'.join(rows) + '</body></html>'
io.open(D + 'index.html', 'w', encoding='utf-8').write(html)
print('ok')
