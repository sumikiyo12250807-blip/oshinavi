# -*- coding: utf-8 -*-
# 12/15 まとめ2本の表紙（tmp/x1209/vid/thumb.py の写し）＝背景はおっちゃんが描いた止め絵（bg_ochan_1216.png・1080×1920）をそのまま
#   件数＝rows_now の字幕の行（お笑い10・J-POP 20）・名前＝その字幕に出る名前だけ
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V = 'C:/Users/user/oshinavi/tmp/video/'
FB = 'C:/Windows/Fonts/BIZ-UDGothicB.ttc'
f = lambda s: ImageFont.truetype(FB, s)
W, H = 1080, 1920
BUB = '推しの発売、見逃さないで'
CFG = [
    dict(day='1216', k='owarai', D=V + 'matome1216o/', pose='poses/a3_1.png',
         l1='12/16(水) 発売', l2='お笑い・落語', l3='チケット20件', l4='夕暮れの路上でフォークよ！',
         names=['空気階段', 'オズワルド', 'もう中学生', 'ガクテンソク', 'ヨネダ2000'],
         STROKE=(90, 20, 20), GLOW=(255, 120, 80), HL=(255, 225, 60), CHIP=(150, 30, 30)),
    dict(day='1216', k='jpop', D=V + 'matome1216p/', pose='poses/a2_1.png',
         l1='12/16(水) 発売', l2='J-POP', l3='チケット16件', l4='昭和の校舎でセーラー服よ！',
         names=['麻倉もも', '南こうせつ', '堀内孝雄', '新しい学校のリーダーズ', '原田真二'],
         STROKE=(20, 25, 70), GLOW=(120, 200, 255), HL=(255, 225, 60), CHIP=(40, 50, 130)),
]
def gtext(img, xy, t, size, fill, c, sw=10, anchor='mm'):
    g = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).text(xy, t, font=f(size), fill=c['GLOW'] + (255,), anchor=anchor)
    g = g.filter(ImageFilter.GaussianBlur(14))
    img.alpha_composite(g); img.alpha_composite(g)
    ImageDraw.Draw(img).text(xy, t, font=f(size), fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=c['STROKE'] + (255,))
def fit(t, size, width):
    d = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    while d.textlength(t, font=f(size)) > width and size > 40:
        size -= 4
    return size
outs = []
for c in CFG:
    im = Image.open(c['D'] + 'bg_ochan_1216.png').convert('RGBA').resize((W, H))
    p = Image.open(c['D'] + c['pose']).convert('RGBA')
    p = p.crop(p.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())
    s = min(1040 / p.width, 690 / p.height)
    p = p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS)
    py = 1440 - p.height
    assert py - 120 >= 585, '吹き出しが見出しにかぶる'
    im.alpha_composite(p, ((W - p.width) // 2, py))
    gtext(im, (W // 2, 250), c['l1'], 96, (255, 255, 255, 255), c)
    gtext(im, (W // 2, 380), c['l2'], fit(c['l2'], 132, 1000), c['HL'] + (255,), c, sw=12)
    gtext(im, (W // 2, 515), c['l3'], 120, (255, 255, 255, 255), c, sw=12)
    d = ImageDraw.Draw(im)
    bw = int(d.textlength(BUB, font=f(56))) + 70
    bx, by = (W - bw) // 2, py - 120
    d.rounded_rectangle((bx, by, bx + bw, by + 96), radius=48, fill=(255, 255, 255, 240), outline=c['STROKE'] + (255,), width=6)
    d.polygon([(W // 2 - 26, by + 92), (W // 2 + 26, by + 92), (W // 2, by + 140)], fill=(255, 255, 255, 240))
    d.text((W // 2, by + 48), BUB, font=f(56), fill=c['STROKE'] + (255,), anchor='mm')
    gtext(im, (W // 2, 1500), c['l4'], fit(c['l4'], 84, 1020), c['HL'] + (255,), c)
    chips = c['names']
    y = 1600
    for row in [chips[:3], chips[3:]]:
        ws = [int(d.textlength(n, font=f(50))) + 56 for n in row]
        tot = sum(ws) + 20 * (len(row) - 1)
        assert tot <= 1060, '名前の札がはみ出す ' + ' '.join(row)
        x = (W - tot) // 2
        for n, w in zip(row, ws):
            d.rounded_rectangle((x, y, x + w, y + 80), radius=40, fill=c['CHIP'] + (235,), outline=(255, 255, 255, 255), width=4)
            d.text((x + w // 2, y + 40), n, font=f(50), fill=(255, 255, 255, 255), anchor='mm')
            x += w + 20
        y += 96
    gtext(im, (W // 2, 1840), 'oshinavi.jp', 64, (255, 255, 255, 255), c, sw=8)
    out = 'C:/Users/user/Downloads/oshinavi_%s_%s_thumb.jpg' % (c['day'], c['k'])
    im.convert('RGB').save(out, quality=92)
    outs.append(im.convert('RGB'))
sheet = Image.new('RGB', (540 * 2 + 20, 960), (20, 20, 30))
for i, o in enumerate(outs):
    sheet.paste(o.resize((540, 960)), (i * 560, 0))
sheet.save('C:/Users/user/oshinavi/tmp/x1212/vid/thumb_1216.jpg', quality=88)
print('ok')
