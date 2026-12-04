# -*- coding: utf-8 -*-
# 12/7・12/8 まとめ4本の表紙（縦 1080×1920・mk_thumb1206.py の写し）＝すちこ 12/4夜「予約しないとないから表紙を出して」
#   件数＝動画の字幕の行の数（render1208.txt の「字幕の行」）・名前＝その字幕に出る名前だけ
#   出来＝Downloads/oshinavi_<1207|1208>_<owarai|jpop>_thumb.jpg ＋ 並べた見本 thumb_1207_1208.jpg
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
V = 'C:/Users/user/oshinavi/tmp/video/'
FB = 'C:/Windows/Fonts/BIZ-UDGothicB.ttc'
f = lambda s: ImageFont.truetype(FB, s)
W, H = 1080, 1920
BUB = '推しの発売、見逃さないで'
CFG = [
    dict(day='1207', k='owarai', D=V + 'matome1207b/', BG='bg_18362.mp4', ss=5, pose='poses/a1_1.png',
         l1='12/7(月) 発売', l2='お笑い・落語', l3='チケット10件', l4='ブルースでまとめたわ！',
         names=['アキ', '間寛平', '山里亮太', 'かが屋', '林家彦いち'],
         STROKE=(30, 12, 50), GLOW=(120, 120, 255), HL=(255, 215, 0), CHIP=(60, 30, 110)),
    dict(day='1207', k='jpop', D=V + 'matome1207x/', BG='bg_141688.mp4', ss=5, pose='poses/a1_1.png',
         l1='12/7(月) 発売', l2='J-POP', l3='チケット7件', l4='宇宙からまとめたわ！',
         names=['凛として時雨', 'BENI', 'タデクイ', 'ハンブレッダーズ', 'ideal peco'],
         STROKE=(8, 10, 40), GLOW=(150, 110, 255), HL=(255, 230, 40), CHIP=(40, 30, 110)),
    dict(day='1208', k='owarai', D=V + 'matome1208o/', BG='bg_97366.mp4', ss=5, pose='poses/a3_1.png',
         l1='12/8(火) 発売', l2='お笑い・落語', l3='チケット36件', l4='歌でまとめたわ！',
         names=['千鳥', '中川家', '銀シャリ', 'さや香', '囲碁将棋'],
         STROKE=(40, 6, 12), GLOW=(255, 90, 100), HL=(255, 215, 0), CHIP=(150, 20, 35)),
    dict(day='1208', k='jpop', D=V + 'matome1208p/', BG='goldsnow.mp4', ss=5, pose='poses/s1_1.png',
         l1='12/8(火) 発売', l2='J-POP・アイドル', l3='チケット11件', l4='サンタ姐さんがまとめたわ！',
         names=['林部智史', 'iON!', '夜咲蘭', 'ベロティカ', 'フューチャーサイダー'],
         STROKE=(60, 8, 12), GLOW=(255, 200, 80), HL=(255, 230, 40), CHIP=(150, 20, 30)),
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
    bgp = c['D'] + 'thumb_bg.png'
    subprocess.run([FF, '-y', '-v', 'error', '-ss', str(c['ss']), '-i', c['D'] + c['BG'], '-frames:v', '1', '-vf', 'scale=-2:%d,crop=%d:%d' % (H, W, H), bgp])
    im = Image.open(bgp).convert('RGBA')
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
sheet = Image.new('RGB', (540 * 4 + 60, 960), (20, 20, 30))
for i, o in enumerate(outs):
    sheet.paste(o.resize((540, 960)), (i * 560, 0))
sheet.save('C:/Users/user/oshinavi/tmp/x1204/vid/thumb_1207_1208.jpg', quality=88)
print('ok')
