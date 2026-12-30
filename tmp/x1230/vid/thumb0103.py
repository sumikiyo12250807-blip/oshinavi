# -*- coding: utf-8 -*-
# 12/29 まとめ2本の表紙（お笑い＝s12 器の底のチケット／J-POP＝s05 手のひらの光る切符）
#   背景＝その絵をぼかして暗くしたもの（動画の背景はまだ書き出していない）・絵は写真の枠で
#   お笑い＝s10（電飾がぜんぶ点いてトナカイも大笑い）／J-POP＝s10（ぶんちゃんを抱いて ララちゃんも）
#   件数・名前＝rows1224_*.txt の行にあるものだけ
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FB = 'C:/Windows/Fonts/BIZ-UDGothicB.ttc'
f = lambda s: ImageFont.truetype(FB, s)
W, H = 1080, 1920
BUB = '推しの発売、見逃さないで'
DL = 'C:/Users/user/Downloads/'
OP = sys.argv[1] if len(sys.argv) > 1 else 'mihon1'
JP = sys.argv[2] if len(sys.argv) > 2 else 'mihon1'
CFG = [
    dict(k='owarai', pic='C:/Users/user/oshinavi/tmp/x1230/vid/pics/o_s04_q2.png', l1='1/3(日) 発売', l2='お笑い', l3='夜中0時・朝10時', l4='月まで のびた 門松',
         names=['桂惣兵衛', '桂吉弥', 'ミライビト', '島田珠代', 'キンタロー。'],
         STROKE=(14, 24, 70), GLOW=(70, 150, 80), HL=(255, 226, 96), CHIP=(40, 120, 60)),
    dict(k='jpop', pic='C:/Users/user/oshinavi/tmp/x1230/vid/pics/p_s04_q2.png', l1='1/3(日) 発売', l2='J-POP・アイドル', l3='朝10時・夕方6時・夜7時', l4='春の国へ 飛んだ 羽根',
         names=['NMB48', 'SUPER☆GiRLS', 'ワタナベフラワー', '浅倉大介', 'けいたろう'],
         STROKE=(20, 60, 40), GLOW=(210, 170, 30), HL=(255, 230, 80), CHIP=(40, 130, 110)),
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
    pn = Image.open(c['pic']).convert('RGBA')
    s = max(W / pn.width, H / pn.height)
    bg = pn.resize((int(pn.width * s) + 1, int(pn.height * s) + 1), Image.LANCZOS)
    l = (bg.width - W) // 2
    bg = bg.crop((l, 0, l + W, H)).filter(ImageFilter.GaussianBlur(28))
    im = ImageEnhance.Brightness(bg).enhance(0.45).convert('RGBA')
    pw = 1000; ph = int(pn.height * pw / pn.width)
    pn = pn.resize((pw, ph), Image.LANCZOS)
    fr = Image.new('RGBA', (pw + 16, ph + 16), (255, 255, 255, 255))
    fr.alpha_composite(pn, (8, 8))
    fr = fr.rotate(-2, expand=True, resample=Image.BICUBIC)
    top = 1440 - fr.height
    im.alpha_composite(fr, ((W - fr.width) // 2, top))
    by = max(585, top - 130)
    gtext(im, (W // 2, 250), c['l1'], 96, (255, 255, 255, 255), c)
    gtext(im, (W // 2, 380), c['l2'], fit(c['l2'], 132, 1000), c['HL'] + (255,), c, sw=12)
    gtext(im, (W // 2, 515), c['l3'], fit(c['l3'], 120, 1000), (255, 255, 255, 255), c, sw=12)
    d = ImageDraw.Draw(im)
    bw = int(d.textlength(BUB, font=f(56))) + 70
    bx = (W - bw) // 2
    d.rounded_rectangle((bx, by, bx + bw, by + 96), radius=48, fill=(255, 255, 255, 240), outline=c['STROKE'] + (255,), width=6)
    d.polygon([(W // 2 - 26, by + 92), (W // 2 + 26, by + 92), (W // 2, by + 140)], fill=(255, 255, 255, 240))
    d.text((W // 2, by + 48), BUB, font=f(56), fill=c['STROKE'] + (255,), anchor='mm')
    gtext(im, (W // 2, 1500), c['l4'], fit(c['l4'], 84, 1020), c['HL'] + (255,), c)
    chips = c['names']
    y = 1600
    for row in ([chips[:len(chips) // 2], chips[len(chips) // 2:]] if len(chips) > 3 else [chips]):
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
    out = DL + 'oshinavi_0103_%s_thumb.jpg' % c['k']
    im.convert('RGB').save(out, quality=92)
    outs.append(im.convert('RGB'))
sheet = Image.new('RGB', (540 * 2 + 20, 960), (20, 20, 30))
for i, o in enumerate(outs):
    sheet.paste(o.resize((540, 960)), (i * 560, 0))
sheet.save('C:/Users/user/oshinavi/tmp/x1230/vid/thumb_0103.jpg', quality=88)
print('ok')
