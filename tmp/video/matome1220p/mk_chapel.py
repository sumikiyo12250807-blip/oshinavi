# -*- coding: utf-8 -*-
# 12/20 J-POP（すちこ作のゴスペル）の背景：雪の夜の小さな礼拝堂（mk_jazz.py の形を写した）
#   奥にとがったアーチのステンドグラス（琥珀・ばら色・空色のかけら＝ゆっくり息をするように明るさが揺れる）・
#   左右の細い窓の外に雪・石の壁・左右に燭台（ろうそくの火がゆらぐ）・聖歌隊のひな壇（木の2段）＝床の線 y450
#   サビでステンドグラスが明るくなるのは書き出しの側（render）で足す。ここは通しの背景
#   曲の長さぶん通しで 720x1280・30fps → chapel.mp4 ／ 引数ありで見本 chapel_f*.png だけ
import math, random, subprocess, re, sys
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
D = 'C:/Users/user/oshinavi/tmp/video/matome1220p/'
SONG = D + 'song.mp3'
W, H, FPS = 720, 1280, 30
r = subprocess.run([FF, '-hide_banner', '-i', SONG], capture_output=True, text=True, encoding='utf-8', errors='replace')
m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', r.stderr)
DUR = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
SEC = DUR + 1.0
N = int(FPS * SEC)
PREVIEW = len(sys.argv) > 1
FL = 450


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


rnd = random.Random(1220)
BASE = Image.new('RGBA', (W, H), (0, 0, 0, 255))
d = ImageDraw.Draw(BASE)
# 石の壁（暗い青灰・石積みの線）
for y in range(FL):
    d.line([(0, y), (W, y)], fill=lerp((26, 28, 44), (52, 50, 66), y / FL) + (255,))
for row in range(0, FL, 36):
    off = 0 if (row // 36) % 2 == 0 else 40
    d.line([(0, row), (W, row)], fill=(22, 22, 34, 255), width=2)
    for x in range(-off, W, 80):
        d.line([(x, row), (x, row + 36)], fill=(22, 22, 34, 255), width=2)
# 左右の細いアーチ窓（外は夜の雪＝窓の中は render の前にここで描く地の色だけ）
SIDE = [(70, 120, 150, 380), (570, 120, 650, 380)]
for x0, y0, x1, y1 in SIDE:
    d.rectangle([x0, y0 + 40, x1, y1], fill=(16, 28, 60, 255))
    d.pieslice([x0, y0, x1, y0 + 80], 180, 360, fill=(16, 28, 60, 255))
    d.rectangle([x0 - 6, y1, x1 + 6, y1 + 10], fill=(90, 86, 100, 255))
# まん中のステンドグラス（とがったアーチ）＝かけらの位置と色を持っておく
GX0, GX1, GY0, GY1 = 230, 490, 40, 400
GL = Image.new('L', (W, H), 0)
dg = ImageDraw.Draw(GL)
# とがったアーチ＝肩の高さ SH から上は、左右の縁を中心にした半径＝幅の円2つの重なり
SH = GY0 + 200
RW = GX1 - GX0
px = GL.load()
for yy in range(GY0, GY1):
    for xx in range(GX0, GX1):
        if yy >= SH or ((xx - GX0) ** 2 + (yy - SH) ** 2 <= RW * RW and (xx - GX1) ** 2 + (yy - SH) ** 2 <= RW * RW):
            px[xx, yy] = 255
GY0 = SH - int(RW * math.sqrt(3) / 2)
PAL = [(200, 225, 245), (230, 236, 250), (175, 205, 235), (215, 230, 240), (190, 215, 250), (240, 244, 252)]  # 🆕12/16 服の5色（赤・緑・青・黄・紫）とかぶらないよう、月明かりの淡い水色と白だけ
PANES = []
for gy in range(GY0, GY1, 34):
    for gx in range(GX0, GX1, 34):
        PANES.append((gx, gy, rnd.choice(PAL), rnd.uniform(0, 6.28)))
d.rectangle([GX0 - 14, GY1, GX1 + 14, GY1 + 14], fill=(100, 96, 110, 255))
# ひな壇（木の2段）
d.rectangle([40, FL - 60, 680, FL - 30], fill=(96, 60, 36, 255))
d.rectangle([10, FL - 30, 710, FL], fill=(120, 76, 44, 255))
d.line([(40, FL - 60), (680, FL - 60)], fill=(170, 120, 70, 255), width=3)
d.line([(10, FL - 30), (710, FL - 30)], fill=(170, 120, 70, 255), width=3)
# 床（石のタイル）
for y in range(FL, H):
    d.line([(0, y), (W, y)], fill=lerp((60, 56, 70), (18, 16, 24), (y - FL) / (H - FL)) + (255,))
for k in range(-12, 13):
    d.line([(360 + k * 40, FL), (360 + k * 170, H)], fill=(40, 38, 50, 255), width=2)
d.rectangle([0, FL - 2, W, FL + 2], fill=(200, 170, 110, 255))
# 燭台（左右・3本ずつのろうそく）
CANDLES = []
for cx in (40, 680):
    d.rectangle([cx - 4, 250, cx + 4, FL - 60], fill=(180, 140, 60, 255))
    d.rectangle([cx - 34, 246, cx + 34, 254], fill=(200, 160, 70, 255))
    for dx in (-26, 0, 26):
        d.rectangle([cx + dx - 5, 212, cx + dx + 5, 246], fill=(245, 238, 220, 255))
        CANDLES.append((cx + dx, 206, rnd.uniform(0, 6.28)))
SNOW = [(rnd.uniform(0, 1), rnd.uniform(0, 1), rnd.uniform(1.2, 2.6), rnd.uniform(20, 45)) for _ in range(22)]


def frame(f):
    ts = f / FPS
    im = BASE.copy()
    # ステンドグラス（かけらごとにゆっくり明るさが揺れる）
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(gl)
    for gx, gy, col, ph in PANES:
        b = 0.78 + 0.22 * math.sin(ts * 0.8 + ph)
        dd.rectangle([gx + 2, gy + 2, gx + 32, gy + 32], fill=tuple(int(c * b) for c in col) + (255,))
    for gx in range(GX0, GX1 + 1, 34):
        dd.line([(gx, GY0), (gx, GY1)], fill=(30, 26, 30, 255), width=3)
    for gy in range(GY0, GY1 + 1, 34):
        dd.line([(GX0, gy), (GX1, gy)], fill=(30, 26, 30, 255), width=3)
    im.paste(gl, (0, 0), Image.composite(gl, Image.new('RGBA', (W, H)), GL).split()[3])
    # 光のにじみ（窓の前）
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dw = ImageDraw.Draw(glow)
    a = int(40 + 14 * math.sin(ts * 0.6))
    dw.ellipse([GX0 - 60, GY0 + 20, GX1 + 60, GY1 + 60], fill=(255, 210, 150, a))
    # ろうそくの火（ゆらぐ）と光の輪
    for x, y, ph in CANDLES:
        fl = 1 + 0.18 * math.sin(ts * 9 + ph) + 0.1 * math.sin(ts * 23 + ph * 2)
        dw.ellipse([x - 30 * fl, y - 30 * fl, x + 30 * fl, y + 30 * fl], fill=(255, 190, 90, 60))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(18)))
    df = ImageDraw.Draw(im)
    for x, y, ph in CANDLES:
        sw = 2 * math.sin(ts * 7 + ph)
        h = 12 + 2 * math.sin(ts * 11 + ph)
        df.polygon([(x - 5, y + 4), (x + 5, y + 4), (x + sw, y - h)], fill=(255, 200, 90))
        df.ellipse([x - 2, y - 2, x + 2, y + 3], fill=(255, 250, 220))
    # 窓の外の雪
    for x0, y0, x1, y1 in SIDE:
        for sx, sy, rr, sp in SNOW:
            x = x0 + 4 + sx * (x1 - x0 - 8) + 4 * math.sin(ts + sy * 6)
            y = y0 + 20 + ((sy * (y1 - y0) + ts * sp) % (y1 - y0 - 24))
            df.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(235, 240, 255))
    return im.convert('RGB')


if PREVIEW:
    for t in (0, 30, int(DUR) - 2):
        frame(int(t * FPS)).save(D + 'chapel_f%03d.png' % int(t))
    print('preview', round(DUR, 1))
else:
    cmd = [FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'chapel.mp4']
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(N):
        pr.stdin.write(frame(f).tobytes())
    pr.stdin.close()
    pr.wait()
    print('ok', N, round(DUR, 1))
