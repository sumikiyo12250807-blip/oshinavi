# -*- coding: utf-8 -*-
# 12/17 まとめ2本の表紙（tmp/x1212/vid/thumb1216.py の形）
#   お笑い＝動画の背景 bgt.png の上に、劇画の最後のコマ（6人で指さし s10.png）を大きく
#   J-POP＝動画の背景 bgt.png の上に、夢の姐さん3人（三日月 d2 をまん中に大きく・シャボン玉 d3・羽 d5）
#   件数・名前＝字幕の行 rows_pick.json にあるものだけ（sns_facts1217.txt）
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V = 'C:/Users/user/oshinavi/tmp/video/'
FB = 'C:/Windows/Fonts/BIZ-UDGothicB.ttc'
f = lambda s: ImageFont.truetype(FB, s)
W, H = 1080, 1920
BUB = '推しの発売、見逃さないで'
CFG = [
    dict(k='owarai', D=V + 'matome1217o/', l1='12/17(木) 発売', l2='お笑い・落語', l3='チケット15件', l4='劇画のデスメタルよ！',
         names=['空気階段', '見取り図', 'COWCOW', '春風亭一蔵', '桂米團治'],
         STROKE=(110, 0, 0), GLOW=(255, 40, 40), HL=(255, 225, 60), CHIP=(150, 0, 0)),
    dict(k='jpop', D=V + 'matome1217p/', l1='12/17(木) 発売', l2='J-POP・アイドル', l3='チケット16件', l4='夢の中をふわふわ漂うわ！',
         names=['小林旭', 'フォレスタ', 'LOVE 9 LOVE', 'カミサマパレード', 'かすみ草とステラ'],
         STROKE=(50, 30, 110), GLOW=(190, 150, 255), HL=(255, 230, 120), CHIP=(80, 50, 150)),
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
def cut(path):
    p = Image.open(path).convert('RGBA')
    return p.crop(p.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())
def put(im, p, cx, bottom, maxw, maxh):
    s = min(maxw / p.width, maxh / p.height)
    p = p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS)
    im.alpha_composite(p, (int(cx - p.width / 2), int(bottom - p.height)))
    return bottom - p.height
outs = []
for c in CFG:
    im = Image.open(c['D'] + 'bgt.png').convert('RGBA').resize((W, H))
    if c['k'] == 'owarai':
        pn = Image.open(c['D'] + 'poses/s10.png').convert('RGBA')
        pw = 1050; ph = int(pn.height * pw / pn.width)
        pn = pn.resize((pw, ph), Image.LANCZOS)
        fr = Image.new('RGBA', (pw + 16, ph + 16), (255, 255, 255, 255))
        fr.alpha_composite(pn, (8, 8))
        fr = fr.rotate(-2, expand=True, resample=Image.BICUBIC)
        top = 1440 - fr.height
        im.alpha_composite(fr, ((W - fr.width) // 2, top))
    else:
        put(im, cut(c['D'] + 'poses/d3.png'), 210, 1060, 380, 380)
        put(im, cut(c['D'] + 'poses/d5.png'), 880, 1020, 380, 420)
        top = put(im, cut(c['D'] + 'poses/d2.png'), W // 2, 1440, 760, 760)
    by = max(585, top - 130)
    gtext(im, (W // 2, 250), c['l1'], 96, (255, 255, 255, 255), c)
    gtext(im, (W // 2, 380), c['l2'], fit(c['l2'], 132, 1000), c['HL'] + (255,), c, sw=12)
    gtext(im, (W // 2, 515), c['l3'], 120, (255, 255, 255, 255), c, sw=12)
    d = ImageDraw.Draw(im)
    bw = int(d.textlength(BUB, font=f(56))) + 70
    bx = (W - bw) // 2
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
    out = 'C:/Users/user/Downloads/oshinavi_1217_%s_thumb.jpg' % c['k']
    im.convert('RGB').save(out, quality=92)
    outs.append(im.convert('RGB'))
sheet = Image.new('RGB', (540 * 2 + 20, 960), (20, 20, 30))
for i, o in enumerate(outs):
    sheet.paste(o.resize((540, 960)), (i * 560, 0))
sheet.save('C:/Users/user/oshinavi/tmp/x1213/vid/thumb_1217.jpg', quality=88)
print('ok')
