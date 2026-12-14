# -*- coding: utf-8 -*-
# 12/18 まとめ2本の表紙（tmp/x1213/vid/thumb1217.py の形）
#   お笑い＝動画の背景 bgt.png の上に、紙芝居の最後の絵（鶴と oshinavi.jp の札 s12.png）を大きく
#   J-POP＝動画の背景 bgt.png（ジャズクラブの舞台）の上に、ビッグバンドの姐さん5人（j6.png）
#   件数・名前＝字幕の行 rows_pick.json にあるものだけ（sns_facts1218.txt）
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V = 'C:/Users/user/oshinavi/tmp/video/'
FB = 'C:/Windows/Fonts/BIZ-UDGothicB.ttc'
f = lambda s: ImageFont.truetype(FB, s)
W, H = 1080, 1920
BUB = '推しの発売、見逃さないで'
CFG = [
    dict(k='owarai', D=V + 'matome1218o/', l1='12/18(金) 発売', l2='お笑い・落語', l3='チケット15件', l4='演歌の紙芝居よ！',
         names=['春風亭一之輔', '柳家喬太郎', '柳家三三', '林家たい平', '桂宮治'],
         STROKE=(90, 20, 40), GLOW=(255, 120, 170), HL=(255, 225, 60), CHIP=(140, 30, 70)),
    dict(k='jpop', D=V + 'matome1218p/', l1='12/18(金) 発売', l2='J-POP・アイドル', l3='発売20件以上', l4='スウィングジャズよ！',
         names=['沢田研二', '氷川きよし', '黒夢', '原田真二', '半崎美子'],
         STROKE=(70, 40, 10), GLOW=(255, 190, 80), HL=(255, 230, 120), CHIP=(120, 70, 20)),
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
        pn = Image.open(c['D'] + 'poses/s12.png').convert('RGBA')
        pw = 1050; ph = int(pn.height * pw / pn.width)
        pn = pn.resize((pw, ph), Image.LANCZOS)
        fr = Image.new('RGBA', (pw + 16, ph + 16), (255, 255, 255, 255))
        fr.alpha_composite(pn, (8, 8))
        fr = fr.rotate(-2, expand=True, resample=Image.BICUBIC)
        top = 1440 - fr.height
        im.alpha_composite(fr, ((W - fr.width) // 2, top))
    else:
        p = cut(c['D'] + 'poses/j6.png')
        s = min(1060 / p.width, 820 / p.height)
        p = p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS)
        top = 1440 - p.height
        im.alpha_composite(p, ((W - p.width) // 2, top))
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
    out = 'C:/Users/user/Downloads/oshinavi_1218_%s_thumb.jpg' % c['k']
    im.convert('RGB').save(out, quality=92)
    outs.append(im.convert('RGB'))
sheet = Image.new('RGB', (540 * 2 + 20, 960), (20, 20, 30))
for i, o in enumerate(outs):
    sheet.paste(o.resize((540, 960)), (i * 560, 0))
sheet.save('C:/Users/user/oshinavi/tmp/x1214/vid/thumb_1218.jpg', quality=88)
print('ok')
