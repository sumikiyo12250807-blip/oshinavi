# -*- coding: utf-8 -*-
# 12/28 J-POP（月のかけらの切符）の背景＝紺の紙・星・下に街の灯り・月のかけらがゆっくり降る
#   720x1280・30fps → bg_moon.mp4（24秒でつなぎ目なし）／ 引数ありで見本 moon_f.png だけ
import math, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
D = 'C:/Users/user/oshinavi/tmp/video/matome1228p/'
W, H, FPS = 720, 1280, 30
N = FPS * 24
rnd = random.Random(12281)
B = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(B)
for y in range(H):
    q = y / H
    d.line((0, y, W, y), fill=(int(20 + 26 * q), int(24 + 14 * q), int(78 + 20 * q), 255))
for _ in range(5200):                                         # パステルの粉
    x, y = rnd.randrange(W), rnd.randrange(H)
    p = B.getpixel((x, y)); c = rnd.randint(3, 14)
    a = -0.7 + rnd.uniform(-0.2, 0.2)
    d.line((x, y, x + 7 * math.cos(a), y + 7 * math.sin(a)), fill=(p[0] + c, p[1] + c, p[2] + c, 255))
for yb, c, n in ((1090, (30, 30, 84), 26), (1160, (22, 22, 62), 18)):   # 街（字幕のじゃまにならない下のほう）
    x = -10
    while x < W:
        w, h = rnd.randint(34, 76), rnd.randint(20, 90)
        d.rectangle((x, yb - h, x + w, H), fill=c + (255,))
        for wy in range(yb - h + 10, yb + 70, 22):
            for wx in range(x + 8, x + w - 10, 18):
                if rnd.random() < 0.3:
                    d.rectangle((wx, wy, wx + 7, wy + 9), fill=(246, 206, 116, 255))
        x += w + rnd.randint(0, 8)


def shard(r):
    S = 3; n = int(r * 5); g = Image.new('RGBA', (n * S, n * S), (0, 0, 0, 0)); c = n * S / 2
    a0 = rnd.uniform(0, 6.28)
    pts = [(c + r * S * z * math.cos(a0 + v), c + r * S * z * math.sin(a0 + v)) for v, z in ((0, 1.0), (1.4, 0.6), (2.7, 0.9), (4.4, 0.65))]
    ImageDraw.Draw(g).polygon(pts, fill=(255, 232, 150, 255))
    gl = g.filter(ImageFilter.GaussianBlur(r * S * 0.7)); gl.alpha_composite(g)
    return gl.resize((n, n), Image.LANCZOS)


STARS = [(rnd.uniform(0, W), rnd.uniform(0, 1000), rnd.uniform(1.0, 2.8), rnd.uniform(0, 6.28), rnd.randint(4, 9)) for _ in range(110)]
SH = [(shard(rnd.uniform(4, 10)), rnd.uniform(0, W), rnd.uniform(0, H + 80), rnd.choice((1, 1, 2)), rnd.uniform(0, 6.28)) for _ in range(30)]


def frame(f):
    u = f / N
    im = B.copy(); dr = ImageDraw.Draw(im, 'RGBA')
    for x, y, r, ph, k in STARS:
        a = int(150 + 90 * math.sin(2 * math.pi * k * u + ph))
        dr.ellipse((x - r, y - r, x + r, y + r), fill=(255, 246, 214, a))
    for g, x, y, k, ph in SH:
        yy = (y + k * (H + 80) * u) % (H + 80) - 40
        xx = x + 24 * math.sin(2 * math.pi * 2 * u + ph)
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lay.paste(g, (int(xx - g.width / 2), int(yy - g.height / 2))); im.alpha_composite(lay)
    return im.convert('RGB')


if len(sys.argv) > 1:
    frame(100).save(D + 'moon_f.png'); print('preview')
else:
    p = subprocess.Popen([FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'bg_moon.mp4'], stdin=subprocess.PIPE)
    for f in range(N):
        p.stdin.write(frame(f).tobytes())
    p.stdin.close(); p.wait(); print('ok', N)
