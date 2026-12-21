# -*- coding: utf-8 -*-
# 表紙の絵を選ぶための一覧（12/25 の絵 12枚ずつ・番号つき）＝スクラッチに置く
from PIL import Image, ImageDraw, ImageFont
DL = 'C:/Users/user/Downloads/'
OUT = 'C:/Users/user/AppData/Local/Temp/claude/s/357093093519/scratchpad/'
f = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 36)
for k in ('owarai', 'jpop'):
    sh = Image.new('RGB', (6 * 300, 2 * 470), (20, 20, 30))
    for i in range(12):
        p = DL + 'xmas_%s_1225_s%02d.png' % (k, i + 1)
        im = Image.open(p).convert('RGB')
        im.thumbnail((300, 430))
        x, y = (i % 6) * 300, (i // 6) * 470
        sh.paste(im, (x, y + 40))
        ImageDraw.Draw(sh).text((x + 10, y + 2), 's%02d' % (i + 1), font=f, fill=(255, 255, 0))
    sh.save(OUT + 'pics_%s_1225.jpg' % k, quality=80)
print('ok')
