# -*- coding: utf-8 -*-
# 12/18 お笑い（演歌・落語家が多い）の新しい見せ方の試作：寄席の「めくり」（高座の脇の名前の紙）を
#  歌っている名前で1枚ずつめくる＋縦書きの歌詞（演歌のカラオケの形）。まず静止画で形を見る
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.stdout.reconfigure(encoding='utf-8')
W, H = 720, 1280
OUT = 'C:/Users/user/oshinavi/tmp/x1214/vid/'
F_MEKURI = ImageFont.truetype('C:/Windows/Fonts/HGSeikaishotaiPRO_CP932(90).ttf', 92)
F_SMALL = ImageFont.truetype('C:/Windows/Fonts/HGSeikaishotaiPRO_CP932(90).ttf', 40)
F_LYR = ImageFont.truetype('C:/Windows/Fonts/HGMinchoE_X0213(04).ttc', 56)


def vtext(d, x, y, s, font, fill, stroke=0, sfill=None, gap=4):
    # 縦書き：1字ずつ下へ（ー・〜は縦向きに回すかわりに｜で）
    for ch in s:
        c = {'ー': '｜', '〜': '≀'}.get(ch, ch)
        bb = d.textbbox((0, 0), c, font=font)
        w, h = bb[2] - bb[0], bb[3] - bb[1]
        d.text((x - w / 2 - bb[0], y - bb[1]), c, font=font, fill=fill, stroke_width=stroke, stroke_fill=sfill)
        y += font.size + gap
    return y


def mekuri(name, pref, flip=0.0):
    # めくりの台（木の枠）と紙。flip 0＝正面・0〜1＝上へめくれていく（縦に縮める）
    card = Image.new('RGBA', (230, 620), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rectangle((0, 0, 229, 619), fill=(250, 246, 232, 255), outline=(60, 40, 20, 255), width=6)
    vtext(d, 115, 40, name, F_MEKURI, (20, 20, 20, 255), gap=0)
    vtext(d, 200, 470, pref, F_SMALL, (170, 20, 20, 255), gap=0)
    if flip > 0:
        h = max(4, int(620 * (1 - flip)))
        card = card.resize((230, h))
    return card


bg = Image.new('RGB', (W, H), (40, 18, 12))
d = ImageDraw.Draw(bg)
# 高座：金屏風っぽい帯・赤い毛氈・座布団
for i in range(8):
    x = i * 90
    d.rectangle((x, 160, x + 88, 720), fill=(196 + (i % 2) * 18, 160 + (i % 2) * 14, 70))
d.rectangle((0, 720, W, 860), fill=(170, 20, 30))
d.ellipse((250, 700, 470, 780), fill=(120, 30, 90))
img = bg.convert('RGBA')
# めくり台（右）
d2 = ImageDraw.Draw(img)
d2.rectangle((452, 150, 708, 800), fill=(90, 55, 25, 255))
img.alpha_composite(mekuri('柳家喬太郎', '東京'), (465, 165))
# めくれかけの前の紙（上に半分）
img.alpha_composite(mekuri('春風亭一之輔', '京都', 0.75), (465, 165))
# 縦書きの歌詞（左・2行）
d2 = ImageDraw.Draw(img)
vtext(d2, 110, 190, 'やなぎや きょうたろう', F_LYR, (255, 228, 0, 255), 6, (20, 10, 40, 255), gap=-2)
vtext(d2, 190, 190, 'とうきょう', F_LYR, (255, 255, 255, 255), 6, (20, 10, 40, 255), gap=-2)
img.convert('RGB').save(OUT + 'mekuri_proto.png')
print('ok')
