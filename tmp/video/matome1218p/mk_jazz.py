# -*- coding: utf-8 -*-
# 12/18 J-POP（スウィングジャズ）の背景：1940年代のジャズクラブ（mk_disco.py の形を写した）
#   奥にアールデコの金の放射の飾り・左右に赤いビロードの幕・金の譜面台が並ぶバンドの段・
#   上に電球の看板の枠（電球が追いかけっこ）・煙ったスポットの筋がゆっくり振れる・床は艶のある板＝床の線 y450
#   白黒の古い映画→サビでカラー は書き出しの側（render）で行う。ここは色つきで描く
#   曲の長さぶん通しで 720x1280・30fps → jazz.mp4 ／ 引数ありで見本 jazz_f*.png だけ
import math, random, subprocess, re, sys, shutil, os
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
D = 'C:/Users/user/oshinavi/tmp/video/matome1218p/'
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


BASE = Image.new('RGBA', (W, H), (0, 0, 0, 255))
d = ImageDraw.Draw(BASE)
# 奥の壁（深い緑がかった紺）
for y in range(FL):
    d.line([(0, y), (W, y)], fill=lerp((14, 22, 34), (34, 44, 58), y / FL) + (255,))
# アールデコの金の放射（舞台の奥・半円）
CX, CY = 360, FL - 40
for k in range(29):
    a = math.pi + k / 28 * math.pi
    col = (214, 170, 80) if k % 2 == 0 else (120, 90, 40)
    a0, a1 = a - math.pi / 56, a + math.pi / 56
    d.polygon([(CX, CY), (CX + 330 * math.cos(a0), CY + 330 * math.sin(a0)), (CX + 330 * math.cos(a1), CY + 330 * math.sin(a1))], fill=col + (255,))
for rr, col in ((120, (40, 30, 20)), (112, (230, 190, 100)), (96, (30, 24, 18))):
    d.pieslice([CX - rr, CY - rr, CX + rr, CY + rr], 180, 360, fill=col + (255,))
# バンドの段（2段）と金の譜面台
d.rectangle([60, FL - 70, 660, FL - 40], fill=(70, 30, 30, 255))
d.rectangle([20, FL - 40, 700, FL], fill=(90, 40, 36, 255))
for k in range(7):
    x = 110 + k * 84
    d.polygon([(x - 26, FL - 110), (x + 26, FL - 110), (x + 20, FL - 74), (x - 20, FL - 74)], fill=(230, 190, 90, 255))
    d.line([(x, FL - 74), (x, FL - 44)], fill=(200, 160, 70, 255), width=3)
    d.rectangle([x - 22, FL - 104, x + 22, FL - 96], fill=(120, 30, 40, 255))
# 左右の赤いビロードの幕（ひだ）
for side in (0, 1):
    for i in range(14):
        x = i * 8 if side == 0 else W - 1 - i * 8
        b = 0.55 + 0.45 * math.sin(i * 1.3)
        d.line([(x, 0), (x + (30 if side == 0 else -30) * (i / 14), FL)], fill=lerp((80, 6, 16), (190, 24, 40), b) + (255,), width=9)
d.rectangle([0, 0, W, 34], fill=(120, 10, 24, 255))
# 床（艶のある板）
for y in range(FL, H):
    d.line([(0, y), (W, y)], fill=lerp((70, 40, 26), (20, 12, 8), (y - FL) / (H - FL)) + (255,))
for k in range(-12, 13):
    d.line([(360 + k * 32, FL), (360 + k * 150, H)], fill=(50, 28, 18, 255), width=2)
d.rectangle([0, FL - 3, W, FL + 3], fill=(230, 190, 100, 255))
# 電球の看板の枠（上・y 40〜150）＝名前が灯る場所は render の側で字を足す
BX0, BY0, BX1, BY1 = 70, 44, 650, 150
d.rounded_rectangle([BX0, BY0, BX1, BY1], 12, fill=(26, 18, 14, 255), outline=(200, 160, 70, 255), width=5)
BULBS = []
for i in range(30):
    BULBS.append((BX0 + 10 + i * (BX1 - BX0 - 20) / 29, BY0 - 2))
    BULBS.append((BX0 + 10 + i * (BX1 - BX0 - 20) / 29, BY1 + 2))
for j in range(1, 5):
    BULBS.append((BX0 - 2, BY0 + j * (BY1 - BY0) / 5))
    BULBS.append((BX1 + 2, BY0 + j * (BY1 - BY0) / 5))
rnd = random.Random(1218)
SMOKE = [(rnd.uniform(0, W), rnd.uniform(160, FL + 200), rnd.uniform(60, 140), rnd.uniform(0, 6.28)) for _ in range(14)]


def frame(f):
    ts = f / FPS
    im = BASE.copy()
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    do = ImageDraw.Draw(o)
    # 電球の追いかけっこ（3つに1つが明るい・左から右へ流れる）
    step = int(ts * 8)
    for i, (x, y) in enumerate(BULBS):
        on = (i // 2 + step) % 3 == 0
        do.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(255, 230, 150, 255) if on else (120, 90, 50, 255))
    # スポットの筋（上から舞台へ・ゆっくり振れる）
    for k, ph in enumerate((0.0, 2.1, 4.0)):
        sx = 160 + k * 200
        ang = math.pi / 2 + 0.28 * math.sin(ts * 0.45 + ph)
        L = 1300
        a0, a1 = ang - 0.09, ang + 0.09
        do.polygon([(sx, 30), (sx + L * math.cos(a0), 30 + L * math.sin(a0)), (sx + L * math.cos(a1), 30 + L * math.sin(a1))], fill=(255, 240, 200, 26))
    # 煙（ゆっくり流れる）
    for x, y, rr, ph in SMOKE:
        xx = (x + ts * 9) % (W + 200) - 100
        yy = y + 12 * math.sin(ts * 0.3 + ph)
        do.ellipse([xx - rr, yy - rr * 0.5, xx + rr, yy + rr * 0.5], fill=(220, 220, 230, 14))
    o2 = o.filter(ImageFilter.GaussianBlur(2))
    im.alpha_composite(o2)
    # 電球の光のにじみ
    g = Image.new('RGBA', (W, 200), (0, 0, 0, 0))
    dg = ImageDraw.Draw(g)
    for i, (x, y) in enumerate(BULBS):
        if (i // 2 + step) % 3 == 0:
            dg.ellipse([x - 14, y - 14, x + 14, y + 14], fill=(255, 210, 120, 90))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(7)))
    # 床の映り込み
    rf = Image.new('RGBA', (W, H - FL), (0, 0, 0, 0))
    dr = ImageDraw.Draw(rf)
    for k in range(3):
        x = 160 + k * 200 + 80 * math.sin(ts * 0.45 + k)
        dr.ellipse([x - 70, 20, x + 70, 120], fill=(255, 230, 180, 34))
    im.alpha_composite(rf.filter(ImageFilter.GaussianBlur(16)), (0, FL))
    return im.convert('RGB')


if PREVIEW:
    for t in (0, 30, int(DUR) - 2):
        frame(int(t * FPS)).save(D + 'jazz_f%03d.png' % int(t))
    print('preview', round(DUR, 1))
else:
    cmd = [FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'jazz.mp4']
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(N):
        pr.stdin.write(frame(f).tobytes())
    pr.stdin.close()
    pr.wait()
    print('ok', N, round(DUR, 1))
