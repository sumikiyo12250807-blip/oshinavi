# -*- coding: utf-8 -*-
# 12/22 まとめ2本の表紙（thumb1219.py の形）
#   お笑い＝動画の背景 bgt.png の上に、絵本のページ（poses/s12.png）を写真の枠で
#   J-POP＝動画の背景 bgt.png の上に、聖歌隊の姐さん5人（poses/j1.png）を写真の枠で
#   件数・名前＝字幕の行 rows_pick.json にあるものだけ（sns_facts1222.txt）
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V = 'C:/Users/user/oshinavi/tmp/video/'
FB = 'C:/Windows/Fonts/BIZ-UDGothicB.ttc'
f = lambda s: ImageFont.truetype(FB, s)
W, H = 1080, 1920
BUB = '推しの発売、見逃さないで'
OP = sys.argv[1] if len(sys.argv) > 1 else 's07'
JP = sys.argv[2] if len(sys.argv) > 2 else 's07'
CFG = [
    dict(k='owarai', D=V + 'matome1222o/', pose=OP, l1='12/22(火) 発売', l2='お笑い', l3='朝10時の発売', l4='こたつでねこと大あばれ！',
         names=['タカアンドトシ', 'ミキ', '立川志らく', '柳亭市馬', '林家正蔵'],
         STROKE=(110, 20, 20), GLOW=(255, 200, 90), HL=(255, 225, 90), CHIP=(30, 30, 30)),
    dict(k='jpop', D=V + 'matome1222p/', pose=JP, l1='12/22(火) 発売', l2='J-POP・アイドル', l3='夜中0時〜夜10時', l4='赤いリボンの先に運命の人！',
         names=['UA', '坂本美雨', 'マシコタツロウ', 'ナナクロニクル', '東京アイドル劇場'],
         STROKE=(20, 35, 90), GLOW=(255, 210, 120), HL=(255, 230, 120), CHIP=(150, 25, 35)),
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
    im = Image.open(c['D'] + 'bgt.png').convert('RGBA').resize((W, H))
    pn = Image.open(c['D'] + 'poses/%s.png' % c['pose']).convert('RGBA')
    pw = 1000; ph = int(pn.height * pw / pn.width)
    if ph > 800:
        ph = 800; pw = int(pn.width * ph / pn.height)
    pn = pn.resize((pw, ph), Image.LANCZOS)
    if False:
        fr = pn.crop(pn.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())
        s = min(1060 / fr.width, 780 / fr.height)
        fr = fr.resize((int(fr.width * s), int(fr.height * s)), Image.LANCZOS)
    else:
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
    for row in [chips[:2], chips[2:]] if c['k'] == 'owarai' else [chips[:3], chips[3:]]:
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
    out = 'C:/Users/user/Downloads/oshinavi_1222_%s_thumb.jpg' % c['k']
    im.convert('RGB').save(out, quality=92)
    outs.append(im.convert('RGB'))
sheet = Image.new('RGB', (540 * 2 + 20, 960), (20, 20, 30))
for i, o in enumerate(outs):
    sheet.paste(o.resize((540, 960)), (i * 560, 0))
sheet.save('C:/Users/user/oshinavi/tmp/x1218/vid/thumb_1222.jpg', quality=88)
print('ok')
