# -*- coding: utf-8 -*-
# 12/5 すちこ「ハワイアンはハワイっぽいイラストで波がゆらゆら揺れてるみたいな」（12/9 J-POP・リロアンドスティッチみたいな世界観）
#  夕焼けの浜辺のイラスト：空のグラデーション・沈む太陽・海の波の層が上下にゆらゆら・きらきら・砂浜に寄せる波の泡・左右のヤシがそよぐ
#  12秒でちょうど1周（全部の揺れが12秒の整数分の1の周期）＝つなぎ目なし（720x1280・30fps）
import math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
D = 'C:/Users/user/oshinavi/tmp/video/matome1209p/'
W, H, FPS, SEC = 720, 1280, 30, 12
N = FPS * SEC
random.seed(9)
HOR = 250          # 水平線
SAND = 420        # 砂浜の始まり（波打ち際の平均）


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


# 空：上の紫 → ピンク → オレンジ → 水平線の金
sky = Image.new('RGB', (W, HOR))
dsk = ImageDraw.Draw(sky)
STOPS = [(0.0, (88, 60, 140)), (0.35, (226, 104, 150)), (0.7, (255, 150, 90)), (1.0, (255, 210, 120))]
for y in range(HOR):
    t = y / HOR
    for (a, ca), (b, cb) in zip(STOPS, STOPS[1:]):
        if a <= t <= b:
            dsk.line([(0, y), (W, y)], fill=lerp(ca, cb, (t - a) / (b - a))); break
# 太陽（水平線に半分沈む）＋ぼかした光
sun = Image.new('RGBA', (W, HOR), (0, 0, 0, 0))
ds = ImageDraw.Draw(sun)
ds.ellipse([W / 2 - 230, HOR - 170, W / 2 + 230, HOR + 290], fill=(255, 225, 140, 140))
sun = sun.filter(ImageFilter.GaussianBlur(40))
ds = ImageDraw.Draw(sun)
ds.ellipse([W / 2 - 110, HOR - 110, W / 2 + 110, HOR + 110], fill=(255, 236, 170, 255))
sky = sky.convert('RGBA'); sky.alpha_composite(sun)
# 雲（イラストの丸い雲を2つ）
cl = Image.new('RGBA', (W, HOR), (0, 0, 0, 0))
dc = ImageDraw.Draw(cl)
for cx, cy, s in ((150, 80, 0.8), (560, 150, 0.6)):
    for dx, dy, r in ((0, 0, 48), (50, -18, 58), (105, 0, 44), (50, 14, 50)):
        dc.ellipse([cx + dx * s - r * s, cy + dy * s - r * s, cx + dx * s + r * s, cy + dy * s + r * s], fill=(255, 214, 200, 210))
sky.alpha_composite(cl)

SEA = [(255, 170, 110), (70, 150, 200), (40, 110, 175), (30, 95, 160)]   # 水平線の照り返し → 手前の濃い青


def sea_frame(t):
    im = Image.new('RGBA', (W, H - HOR), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # 海の地（上ほど夕日の色が混ざる）
    for y in range(H - HOR):
        u = y / (SAND - HOR)
        c = lerp((250, 170, 120), (40, 120, 185), min(1, u * 1.6)) if u < 1 else (40, 110, 175)
        d.line([(0, y), (W, y)], fill=c + (255,))
    # 波の層：奥は細く小さく・手前ほど太く大きく揺れる（周期 12/k 秒）
    for i in range(9):
        y0 = 20 + i * (SAND - HOR - 40) / 9
        amp = 3 + i * 1.6
        lam = 120 + i * 30
        k = 1 + (i % 3)
        ph = 2 * math.pi * k * t + i
        col = lerp((255, 220, 190), (150, 210, 235), i / 8) + (170,)
        pts = [(x, y0 + amp * math.sin(2 * math.pi * x / lam + ph)) for x in range(-10, W + 11, 6)]
        d.line(pts, fill=col, width=2 + i // 3)
    # 太陽の照り返しの帯（揺れるきらきら）
    for j in range(26):
        yy = 10 + j * 14
        half = max(8, 140 - j * 5) * (0.75 + 0.25 * math.sin(2 * math.pi * 2 * t + j))
        d.line([(W / 2 - half, yy), (W / 2 + half, yy)], fill=(255, 235, 180, 150), width=3)
    return im


# きらきら（12秒で2回ずつ瞬く）
SP = [(random.uniform(0, W), random.uniform(HOR + 20, SAND - 20), random.uniform(0, 1), random.uniform(4, 9)) for _ in range(40)]


def sparkle(d, x, y, r, a):
    c = (255, 255, 230, int(255 * a))
    d.line([(x - r, y), (x + r, y)], fill=c, width=2)
    d.line([(x, y - r), (x, y + r)], fill=c, width=2)


# 砂浜
sand = Image.new('RGBA', (W, H), (0, 0, 0, 0))


def shore(t):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lift = 22 * math.sin(2 * math.pi * 2 * t)           # 波が寄せて引く（6秒で1回）
    base = SAND + lift
    pts = [(x, base + 10 * math.sin(2 * math.pi * x / 260 + 2 * math.pi * t)) for x in range(-10, W + 11, 8)]
    d.polygon(pts + [(W + 10, H), (-10, H)], fill=(246, 214, 160, 255))
    # 濡れた砂の帯と白い泡
    pts2 = [(x, y + 16) for x, y in pts]
    d.line(pts2, fill=(220, 180, 130, 200), width=14)
    d.line(pts, fill=(255, 255, 255, 235), width=9)
    for x, y in pts[::5]:
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(255, 255, 255, 210))
    # 貝とヒトデ（動かない飾り）
    for (x, y, s) in ((110, 1120, 1.0), (600, 1060, 0.8)):
        star = [(x + s * 26 * math.cos(math.pi / 2 + k * math.pi / 5) * (1 if k % 2 == 0 else 0.45),
                 y - s * 26 * math.sin(math.pi / 2 + k * math.pi / 5) * (1 if k % 2 == 0 else 0.45)) for k in range(10)]
        d.polygon(star, fill=(240, 120, 90, 255))
    return im


def palm(sway, flip):
    im = Image.new('RGBA', (360, 1400), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.line([(60, 890), (60, 1400)], fill=(70, 40, 60, 255), width=26)
    # 幹（ゆるいカーブ）
    trunk = [(60 + 70 * (1 - (y / 900)) ** 2 + sway * 0.3 * (1 - y / 900), y) for y in range(900, 120, -20)]
    for (x1, y1), (x2, y2) in zip(trunk, trunk[1:]):
        d.line([(x1, y1), (x2, y2)], fill=(70, 40, 60, 255), width=26)
    tx, ty = trunk[-1]
    # 葉（7枚・先が少し揺れる）
    for k in range(7):
        a = math.radians(-160 + k * 30 + sway * (0.6 if k % 2 else 0.9))
        L = 190 + 20 * (k % 2)
        pts = []
        for s in range(0, 11):
            u = s / 10
            px = tx + L * u * math.cos(a)
            py = ty + L * u * math.sin(a) + 70 * u * u
            pts.append((px, py))
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            d.line([(x1, y1), (x2, y2)], fill=(50, 90, 70, 255), width=int(22 * (1 - (y2 - ty) / 400)) if y2 > ty else 20)
        d.line(pts, fill=(40, 70, 55, 255), width=6)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im


def hibiscus(cx, cy, r, rot):
    im = Image.new('RGBA', (int(r * 3), int(r * 3)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = r * 1.5
    for k in range(5):
        a = math.radians(rot + k * 72)
        px, py = c + r * 0.6 * math.cos(a), c + r * 0.6 * math.sin(a)
        d.ellipse([px - r * 0.62, py - r * 0.62, px + r * 0.62, py + r * 0.62], fill=(235, 60, 110, 255))
    d.ellipse([c - r * 0.22, c - r * 0.22, c + r * 0.22, c + r * 0.22], fill=(255, 220, 90, 255))
    return im, (int(cx - c), int(cy - c))


cmd = [FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
       '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'hawaii2.mp4']
pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for f in range(N):
    t = f / N
    im = Image.new('RGBA', (W, H))
    im.alpha_composite(sky, (0, 0))
    im.alpha_composite(sea_frame(t), (0, HOR))
    d = ImageDraw.Draw(im)
    for x, y, p, r in SP:
        a = max(0, math.sin(2 * math.pi * (2 * t + p))) ** 3
        if a > 0.05:
            sparkle(d, x, y, r, a)
    im.alpha_composite(shore(t))
    sw = 8 * math.sin(2 * math.pi * t)
    im.alpha_composite(palm(sw, False), (-70, -20))
    im.alpha_composite(palm(-sw, True), (W - 290, -50))
    for cx, cy, r, ph in ((70, 1240, 34, 0), (660, 1180, 28, 2)):
        h, pos = hibiscus(cx, cy, r, 6 * math.sin(2 * math.pi * t + ph))
        im.alpha_composite(h, pos)
    pr.stdin.write(im.convert('RGB').tobytes())
    if f in (0, 90, 180):
        im.convert('RGB').save(D + 'hawaii2_f%03d.png' % f)
pr.stdin.close(); pr.wait()
print('ok')
