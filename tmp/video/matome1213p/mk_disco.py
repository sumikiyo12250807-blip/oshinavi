# -*- coding: utf-8 -*-
# 12/13 J-POP（男性の声のゆったりしたディスコ）の背景：夜のディスコ
#   紫〜群青の壁・上にミラーボール（回る光の粒が壁と床を流れる）・奥に金のふさのカーテンの舞台・左右から色のスポット
#   床は黒く艶のある床に光の映り込み＝描く台で床の線 y=680 → 出すとき OFF だけ上へ＝画面 y450（動画 1.5倍で y675）
#   曲の長さぶん通しで描く 720x1280・30fps → disco.mp4 ／ 見本 disco_f*.png（引数ありで見本だけ）
import math, random, subprocess, re, sys, shutil, os
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
D = 'C:/Users/user/oshinavi/tmp/video/matome1213p/'
SONG = D + 'jpop_song.mp3'
if not os.path.exists(SONG):
    shutil.copyfile('C:/Users/user/oshinavi/tmp/x1209/vid/song_jpop_1213.mp3', SONG)
W, H, FPS = 720, 1280, 30
r = subprocess.run([FF, '-hide_banner', '-i', SONG], capture_output=True, text=True, encoding='utf-8', errors='replace')
m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', r.stderr)
DUR = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
SEC = DUR + 1.0
N = int(FPS * SEC)
PREVIEW = len(sys.argv) > 1
FL = 450            # 画面の床の線
BALL = (360, 95, 58)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


# 壁（上）と床（下）の土台
BASE = Image.new('RGBA', (W, H), (0, 0, 0, 255))
d = ImageDraw.Draw(BASE)
for y in range(FL):
    t = y / FL
    d.line([(0, y), (W, y)], fill=lerp((20, 8, 50), (70, 20, 90), t) + (255,))
# 舞台の金のふさのカーテン（奥）
for x in range(140, 581, 6):
    a = 0.6 + 0.4 * math.sin(x * 0.21)
    d.line([(x, 210), (x, FL - 40)], fill=lerp((120, 80, 20), (255, 210, 90), a) + (255,), width=4)
d.rectangle([120, 196, 600, 214], fill=(160, 40, 120, 255))
d.rectangle([120, FL - 40, 600, FL], fill=(40, 20, 60, 255))
for k in range(9):
    d.rectangle([140 + k * 50, FL - 34, 160 + k * 50, FL - 6], fill=(255, 220, 120, 255) if k % 2 else (255, 120, 200, 255))
# 床（黒く艶のある板）
for y in range(FL, H):
    t = (y - FL) / (H - FL)
    d.line([(0, y), (W, y)], fill=lerp((30, 16, 46), (8, 6, 16), t) + (255,))
for k in range(-10, 11):
    d.line([(360 + k * 30, FL), (360 + k * 140, H)], fill=(55, 35, 75, 255), width=2)
d.rectangle([0, FL - 3, W, FL + 3], fill=(255, 200, 90, 255))
rnd = random.Random(1213)
DOTS = [(rnd.uniform(0, 2 * math.pi), rnd.uniform(-1.2, 1.2), rnd.choice([(255, 255, 255), (255, 220, 120), (150, 220, 255), (255, 150, 220)]),
         rnd.uniform(3, 7)) for _ in range(90)]
STARS = [(rnd.uniform(0, W), rnd.uniform(0, 190), rnd.uniform(0.8, 1.6), rnd.random()) for _ in range(40)]


def ball_img(ts):
    R = BALL[2]
    s = Image.new('RGBA', (R * 2 + 4, R * 2 + 4), (0, 0, 0, 0))
    ds = ImageDraw.Draw(s)
    c = R + 2
    ds.ellipse([c - R, c - R, c + R, c + R], fill=(150, 150, 170, 255))
    for j in range(-6, 7):
        lat = j / 7 * math.pi / 2
        yy = c + R * math.sin(lat)
        rw = R * math.cos(lat)
        n = max(4, int(16 * math.cos(lat)))
        for i in range(n):
            lon = i / n * 2 * math.pi + ts * 0.6
            if math.cos(lon) < 0:
                continue
            xx = c + rw * math.sin(lon)
            b = 0.5 + 0.5 * math.sin(lon * 3 + j + ts * 4)
            ds.rectangle([xx - 3, yy - 3, xx + 3, yy + 3], fill=lerp((120, 120, 150), (255, 255, 255), b) + (255,))
    return s


def frame(f):
    ts = f / FPS
    im = BASE.copy()
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    do = ImageDraw.Draw(o)
    for x, y, rr, ph in STARS:
        a = 0.4 + 0.6 * abs(math.sin(ts * 1.5 + ph * 6.28))
        do.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 240, 255, int(200 * a)))
    # 左右からのスポット（ゆっくり振れる・色が変わる）
    for side, ph in ((0, 0.0), (1, 1.7)):
        sx = -20 if side == 0 else W + 20
        ang = (0.95 if side == 0 else math.pi - 0.95) + 0.35 * math.sin(ts * 0.5 + ph)
        col = [(255, 80, 200), (80, 160, 255), (255, 210, 80)][int(ts / 6 + side) % 3]
        L = 1500
        a0, a1 = ang - 0.08, ang + 0.08
        do.polygon([(sx, 0), (sx + L * math.cos(a0), L * math.sin(a0)), (sx + L * math.cos(a1), L * math.sin(a1))], fill=col + (38,))
    # ミラーボールの光の粒（壁と床を流れる）
    for th, el, col, sz in DOTS:
        a = th + ts * 0.35
        x = 360 + 520 * math.sin(a)
        y = 300 + el * 420 + 60 * math.cos(a)
        if math.cos(a) < -0.2 or y < 0 or y > H:
            continue
        do.ellipse([x - sz, y - sz * 0.7, x + sz, y + sz * 0.7], fill=col + (int(150 + 80 * math.cos(a)),))
    o = o.filter(ImageFilter.GaussianBlur(1.2))
    im.alpha_composite(o)
    # ミラーボールの光の輪とつり糸
    dd = ImageDraw.Draw(im)
    dd.line([(360, 0), (360, BALL[1] - BALL[2])], fill=(200, 200, 220, 255), width=2)
    g = Image.new('RGBA', (300, 300), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([60, 60, 240, 240], fill=(255, 255, 255, int(60 + 30 * math.sin(ts * 2))))
    g = g.filter(ImageFilter.GaussianBlur(30))
    im.alpha_composite(g, (360 - 150, BALL[1] - 150))
    b = ball_img(ts)
    im.alpha_composite(b, (360 - b.width // 2, BALL[1] - b.height // 2))
    # 床の映り込み（ボールの光の筋）
    rf = Image.new('RGBA', (W, H - FL), (0, 0, 0, 0))
    dr = ImageDraw.Draw(rf)
    for k in range(5):
        x = 360 + 260 * math.sin(ts * 0.35 + k * 1.3)
        dr.ellipse([x - 40, 40 + k * 120, x + 40, 70 + k * 120], fill=(255, 220, 255, 40))
    rf = rf.filter(ImageFilter.GaussianBlur(12))
    im.alpha_composite(rf, (0, FL))
    return im.convert('RGB')


if PREVIEW:
    for t in (0, 50, int(DUR) - 2):
        frame(int(t * FPS)).save(D + 'disco_f%03d.png' % int(t))
    print('preview', round(DUR, 1))
else:
    cmd = [FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'disco.mp4']
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(N):
        pr.stdin.write(frame(f).tobytes())
    pr.stdin.close()
    pr.wait()
    print('ok', N, round(DUR, 1))
