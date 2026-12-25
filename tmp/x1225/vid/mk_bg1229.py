# -*- coding: utf-8 -*-
# 12/29 の背景2つ（引数 o|p・720x1280・24秒でつなぎ目なし）
#  o＝えんじの布に、毛糸の波が下でゆっくりゆれる・みかんが浮かぶ・金の星の縫い目 → matome1229o/bg_umi.mp4
#  p＝藍の木目の夜空・雪の丘と小さな町の灯り・雪・金の小鳥が遠くを飛ぶ → matome1229p/bg_eki.mp4
import math, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg
K = sys.argv[1]
FF = imageio_ffmpeg.get_ffmpeg_exe()
D = 'C:/Users/user/oshinavi/tmp/video/matome1229%s/' % K
W, H, FPS = 720, 1280, 30
N = FPS * 24
rnd = random.Random(1229)
B = Image.new('RGB', (W, H)); d = ImageDraw.Draw(B)
top, bot = ((104, 30, 66), (58, 16, 42)) if K == 'o' else ((22, 34, 82), (10, 16, 44))
for y in range(H):
    q = y / H
    d.line((0, y, W, y), fill=tuple(int(a + (b - a) * q) for a, b in zip(top, bot)))
if K == 'o':
    for y in range(0, H, 4):                              # 布の織り目
        for x in range((y // 4 % 2) * 4, W, 8):
            p = B.getpixel((x, y)); c = rnd.randint(3, 11)
            d.line((x, y, x + 3, y), fill=(p[0] + c, p[1] + c, p[2] + c))
    for _ in range(26):                                   # 縫った星
        x, y, r = rnd.uniform(20, W - 20), rnd.uniform(20, 455), rnd.uniform(5, 12)
        for a in (0, math.pi / 2, math.pi / 4, -math.pi / 4):
            z = r if a in (0, math.pi / 2) else r * .55
            d.line((x - z * math.cos(a), y - z * math.sin(a), x + z * math.cos(a), y + z * math.sin(a)), fill=(196, 146, 84), width=2)
else:
    for y in range(0, H, 5):                              # 木目
        c = rnd.randint(2, 10)
        p = B.getpixel((0, y)); ph, am = rnd.uniform(0, 6), rnd.uniform(2, 7)
        d.line([(x, y + am * math.sin(x / 120 + ph)) for x in range(0, W + 12, 12)], fill=(p[0] + c, p[1] + c, p[2] + c + 4), width=1)
    for _ in range(60):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, 455), rnd.uniform(.8, 2.2)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(206, 190, 140))
    for i, (yb, c) in enumerate(((1010, (30, 44, 92)), (1090, (22, 34, 76)), (1180, (14, 22, 56)))):
        d.polygon([(x, yb + 26 * math.sin(x / (110 + 20 * i) + i * 2.1)) for x in range(0, W + 8, 8)] + [(W, H), (0, H)], fill=c)
        for _ in range(9):                                # 家の灯り
            x = rnd.uniform(20, W - 40); y = yb + 26 * math.sin(x / (110 + 20 * i) + i * 2.1)
            d.polygon([(x - 14, y - 4), (x, y - 17), (x + 14, y - 4)], fill=(68, 84, 134)); d.rectangle((x - 11, y - 4, x + 11, y + 12), fill=(10, 16, 40)); d.rectangle((x - 4, y, x + 4, y + 7), fill=(196, 146, 70))
SNOW = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.4, 3.4), rnd.choice((1, 1, 2)), rnd.uniform(0, 6.28)) for _ in range(54)]
COLS = [(150, 56, 40), (178, 78, 46), (132, 42, 40), (164, 66, 42)]
MK = [(90, 0, 1), (330, 1, 1), (560, 2, 1), (210, 2, 1), (650, 0, 1)]


def frame(f):
    u = 2 * math.pi * f / N
    im = B.copy(); dr = ImageDraw.Draw(im, 'RGBA')
    if K == 'o':
        for i in range(27):                               # 毛糸の波（下）
            yb = 960 + i * 13
            pts = [(x, yb + 15 * math.sin(x / 74 + i * .45 + (2 if i % 2 else -2) * u) + 5 * math.sin(x / 27 + i - 3 * u)) for x in range(-8, W + 16, 8)]
            if i == 0:
                dr.polygon(pts + [(W, H), (0, H)], fill=(120, 40, 40))
            dr.line(pts, fill=COLS[i % 4], width=9)
        for x, i, k in MK:                                # みかん
            y = 985 + i * 90 + 11 * math.sin(3 * u + x); xx = x + 16 * math.sin(2 * u + x)
            dr.ellipse((xx - 19, y - 17, xx + 19, y + 17), fill=(214, 122, 38), outline=(238, 178, 98), width=2)
            dr.ellipse((xx - 1, y - 18, xx + 9, y - 12), fill=(92, 116, 52))
    else:
        for x, y, r, k, ph in SNOW:
            yy = (y + k * (H + 40) * f / N) % (H + 40) - 20; xx = x + 12 * math.sin(3 * u + ph)
            dr.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(226, 232, 246, 170))
        for i in range(4):                                # 遠くの小鳥
            x = ((f / N + i * .27) % 1) * (W + 120) - 60; y = 1075 + 30 * i + 12 * math.sin(4 * u + i); w = 9 * math.sin(24 * u + i * 2)
            dr.line((x - 13, y - w, x, y, x + 13, y - w), fill=(236, 192, 96, 220), width=3)
    return im


if len(sys.argv) > 2:
    frame(100).save(D + 'bg_f.png')
else:
    p = subprocess.Popen([FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', D + ('bg_umi.mp4' if K == 'o' else 'bg_eki.mp4')], stdin=subprocess.PIPE)
    for f in range(N):
        p.stdin.write(frame(f).tobytes())
    p.stdin.close(); p.wait(); print('ok', N)
