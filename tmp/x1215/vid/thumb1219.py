# -*- coding: utf-8 -*-
# 12/19 まとめ2本の表紙（tmp/x1214/vid/thumb1218.py の形）
#   お笑い＝動画の背景 bgt.png（ラジオのブースの壁）の上に、ラジカセから飛び出す姐さんと三毛猫（s07.png）を写真の枠で
#   J-POP＝動画の背景 bgt.png（光るタイルの床）の上に、ディスコの姐さん3人（s04・s14・s12）
#   件数・名前＝字幕の行 rows_pick.json にあるものだけ（sns_facts1219.txt）
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V = 'C:/Users/user/oshinavi/tmp/video/'
FB = 'C:/Windows/Fonts/BIZ-UDGothicB.ttc'
f = lambda s: ImageFont.truetype(FB, s)
W, H = 1080, 1920
BUB = '推しの発売、見逃さないで'
CFG = [
    dict(k='owarai', D=V + 'matome1219o/', l1='12/19(土) 発売', l2='お笑い・落語', l3='チケット38件', l4='深夜ラジオのブルースロックよ！',
         names=['中川家', '博多華丸・大吉', 'かまいたち', '空気階段', '春風亭一之輔'],
         STROKE=(80, 30, 10), GLOW=(255, 150, 60), HL=(255, 215, 90), CHIP=(130, 50, 20)),
    dict(k='jpop', D=V + 'matome1219p/', l1='12/19(土) 発売', l2='J-POP', l3='発売60件以上', l4='ディスコファンクよ！',
         names=['ORANGE RANGE', 'ウルフルズ', 'UVERworld', 'スキマスイッチ', '相川七瀬'],
         STROKE=(70, 20, 90), GLOW=(255, 90, 220), HL=(255, 235, 90), CHIP=(110, 30, 130)),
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
outs = []
for c in CFG:
    im = Image.open(c['D'] + 'bgt.png').convert('RGBA').resize((W, H))
    if c['k'] == 'owarai':
        pn = Image.open(c['D'] + 'poses/s07.png').convert('RGBA')
        pw = 1000; ph = int(pn.height * pw / pn.width)
        if ph > 800:
            ph = 800; pw = int(pn.width * ph / pn.height)
        pn = pn.resize((pw, ph), Image.LANCZOS)
        fr = Image.new('RGBA', (pw + 16, ph + 16), (255, 255, 255, 255))
        fr.alpha_composite(pn, (8, 8))
        fr = fr.rotate(-2, expand=True, resample=Image.BICUBIC)
        top = 1440 - fr.height
        im.alpha_composite(fr, ((W - fr.width) // 2, top))
    else:
        ps = [cut(c['D'] + 'poses/%s.png' % n) for n in ('s04', 's14', 's12')]
        hs = [640, 820, 640]
        ps = [p.resize((int(p.width * h / p.height), h), Image.LANCZOS) for p, h in zip(ps, hs)]
        tot = sum(p.width for p in ps) - 140
        s = min(1.0, 1060 / tot)
        if s < 1.0:
            ps = [p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS) for p in ps]
        tot = sum(p.width for p in ps) - int(140 * s)
        x = (W - tot) // 2
        xs = [x, x + ps[0].width - int(70 * s), x + ps[0].width + ps[1].width - int(140 * s)]
        for i in (0, 2, 1):
            im.alpha_composite(ps[i], (xs[i], 1440 - ps[i].height))
        top = 1440 - max(p.height for p in ps)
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
    out = 'C:/Users/user/Downloads/oshinavi_1219_%s_thumb.jpg' % c['k']
    im.convert('RGB').save(out, quality=92)
    outs.append(im.convert('RGB'))
sheet = Image.new('RGB', (540 * 2 + 20, 960), (20, 20, 30))
for i, o in enumerate(outs):
    sheet.paste(o.resize((540, 960)), (i * 560, 0))
sheet.save('C:/Users/user/oshinavi/tmp/x1215/vid/thumb_1219.jpg', quality=88)
print('ok')
