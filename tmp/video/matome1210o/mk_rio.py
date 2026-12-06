# -*- coding: utf-8 -*-
# 12/10 お笑い（ボサノバ）の背景：夕暮れのリオの海辺 → 曲の終わりに夜（街灯がともる・星）
#  奥にとんがった岩山の影・海に夕日の光の道・ヤシの影（ゆれる）・手前は波の模様の石畳の遊歩道（遠近）
#  曲の長さぶん通しで描く（ループしない）720x1280・30fps → rio.mp4 ／ 見本 rio_f*.png
import math, random, subprocess, re, sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
D = 'C:/Users/user/oshinavi/tmp/video/matome1210o/'
W, H, FPS = 720, 1280, 30
r = subprocess.run([FF, '-hide_banner', '-i', D + 'song.mp3'], capture_output=True, text=True, encoding='utf-8', errors='replace')
m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', r.stderr)
DUR = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
SEC = DUR + 1.0
N = int(FPS * SEC)
PREVIEW = len(sys.argv) > 1
random.seed(1210)
HOR = 260          # 水平線
SAND = 300         # 砂浜の始まり
PROM = 335         # 遊歩道の始まり


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def vgrad(stops, h0, h1):
    im = Image.new('RGB', (W, h1 - h0))
    d = ImageDraw.Draw(im)
    for y in range(h1 - h0):
        t = y / max(1, h1 - h0 - 1)
        for i in range(len(stops) - 1):
            if stops[i][0] <= t <= stops[i + 1][0]:
                u = (t - stops[i][0]) / (stops[i + 1][0] - stops[i][0])
                c = lerp(stops[i][1], stops[i + 1][1], u)
        d.line([(0, y), (W, y)], fill=c)
    return im


# 空（夕暮れ／夜）
SKY_D = vgrad([(0, (88, 52, 130)), (0.45, (232, 110, 120)), (0.8, (255, 170, 96)), (1, (255, 214, 140))], 0, HOR)
SKY_N = vgrad([(0, (8, 10, 34)), (0.6, (26, 30, 78)), (1, (70, 50, 110))], 0, HOR)
SEA_D = vgrad([(0, (200, 110, 120)), (0.4, (120, 70, 120)), (1, (40, 50, 100))], HOR, SAND)
SEA_N = vgrad([(0, (40, 40, 90)), (1, (10, 14, 40))], HOR, SAND)
SAND_D = vgrad([(0, (226, 170, 130)), (1, (196, 140, 110))], SAND, PROM)
SAND_N = vgrad([(0, (70, 60, 90)), (1, (50, 44, 70))], SAND, PROM)

# 岩山の影（左奥にとんがった山・右に低い山並み）
MT = Image.new('L', (W, H), 0)
dm = ImageDraw.Draw(MT)
dm.polygon([(30, HOR), (70, HOR - 78), (105, HOR - 162), (135, HOR - 188), (165, HOR - 166), (200, HOR - 84), (250, HOR - 39), (300, HOR)], fill=255)
dm.polygon([(230, HOR), (280, HOR - 46), (320, HOR - 62), (360, HOR - 39), (400, HOR)], fill=255)
dm.polygon([(470, HOR), (540, HOR - 32), (620, HOR - 52), (690, HOR - 36), (W, HOR - 26), (W, HOR)], fill=255)
MT = MT.filter(ImageFilter.GaussianBlur(1))

# 遊歩道：波の模様（白と黒の波線）を平らに描いて遠近にのせる
TW, TH = 1800, 1400
tex = Image.new('RGB', (TW, TH), (236, 224, 206))
dt = ImageDraw.Draw(tex)
for k in range(-2, 30):
    pts = []
    for x in range(0, TW + 10, 10):
        y = k * 56 + 18 * math.sin(x / 90.0 * math.pi)
        pts.append((x, y))
    poly = pts + [(x, y + 26) for x, y in reversed(pts)]
    dt.polygon(poly, fill=(190, 160, 140))
# 遠近（奥が狭い台形）
def persp(src, top_w):
    # src の矩形を、画面の下 PROM..H の台形（上の幅 top_w・下は 2.2W）へ
    coeffs = find_coeffs([(W / 2 - top_w / 2, 0), (W / 2 + top_w / 2, 0), (W / 2 + W * 1.1, H - PROM), (W / 2 - W * 1.1, H - PROM)],
                         [(0, 0), (TW, 0), (TW, TH), (0, TH)])
    return src.transform((W, H - PROM), Image.PERSPECTIVE, coeffs, Image.BICUBIC)


def find_coeffs(pa, pb):
    import numpy as np
    mtx = []
    for p1, p2 in zip(pa, pb):
        mtx.append([p1[0], p1[1], 1, 0, 0, 0, -p2[0] * p1[0], -p2[0] * p1[1]])
        mtx.append([0, 0, 0, p1[0], p1[1], 1, -p2[1] * p1[0], -p2[1] * p1[1]])
    A = np.matrix(mtx, dtype=float)
    B = np.array(pb).reshape(8)
    res = np.dot(np.linalg.inv(A.T * A) * A.T, B)
    return np.array(res).reshape(8)


PROM_D = persp(tex, 900)
PROM_N = Image.blend(PROM_D, Image.new('RGB', PROM_D.size, (20, 18, 40)), 0.62)
DARK = Image.new('L', (W, H - PROM), 0)
_dd = ImageDraw.Draw(DARK)
for _y in range(H - PROM):
    _dd.line([(0, _y), (W, _y)], fill=int(150 * min(1.0, max(0.0, (_y - 90) / 160))))
# 遊歩道の奥のふち（縁石）
# ヤシの木（左右・影）
def palm(h, lean):
    im = Image.new('RGBA', (360, h + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    bx = 180
    pts = [(bx + lean * (1 - (y / h)) ** 2 * 60, y + 40) for y in range(0, h, 8)]
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i + 1]], fill=(30, 22, 40, 255), width=int(10 + 8 * i / len(pts)))
    top = pts[0]
    for a in (-170, -140, -110, -70, -40, -10, 20, 200, 160):
        ang = math.radians(a)
        L = 150
        P = []
        for i in range(13):                  # 垂れ下がる葉の芯
            u = i / 12
            x = top[0] + L * u * math.cos(ang)
            y = top[1] + L * u * math.sin(ang) * 0.5 + 70 * u * u
            P.append((x, y))
        d.line(P, fill=(30, 22, 40, 255), width=5, joint='curve')
        for i in range(2, 12):               # 小さな葉
            x, y = P[i]
            nx, ny = P[i + 1][0] - x, P[i + 1][1] - y
            ln = math.hypot(nx, ny) or 1
            px, py = -ny / ln, nx / ln
            k = 26 * (1 - i / 13)
            for sg in (1, -1):
                d.line([(x, y), (x + sg * px * k + nx * 0.6, y + sg * py * k + ny * 0.6 + 8)], fill=(30, 22, 40, 255), width=4)
    return im


PALM_L = palm(760, 1)
PALM_R = palm(640, -1).transpose(Image.FLIP_LEFT_RIGHT)
LAMPS = [(250, PROM - 10, 0.55), (470, PROM - 10, 0.55), (90, PROM + 60, 0.8), (630, PROM + 60, 0.8)]
STARS = [(random.uniform(0, W), random.uniform(0, HOR * 0.7), random.uniform(1, 2.6), random.uniform(0, 1)) for _ in range(90)]


def glow(r, col, a):
    s = int(r * 10)
    g = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([s / 2 - r * 1.8, s / 2 - r * 1.8, s / 2 + r * 1.8, s / 2 + r * 1.8], fill=col + (int(120 * a),))
    g = g.filter(ImageFilter.GaussianBlur(r * 1.2))
    ImageDraw.Draw(g).ellipse([s / 2 - r * 0.5, s / 2 - r * 0.5, s / 2 + r * 0.5, s / 2 + r * 0.5], fill=lerp(col, (255, 255, 255), 0.6) + (int(255 * a),))
    return g


def frame(f):
    ts = f / FPS
    p = min(1.0, max(0.0, (ts - 3) / max(1, DUR - 18)))      # 0＝夕暮れ → 1＝夜（終わり15秒は夜）
    pe = p * p * (3 - 2 * p)
    im = Image.new('RGB', (W, H))
    im.paste(Image.blend(SKY_D, SKY_N, pe), (0, 0))
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    # 星
    if pe > 0.35:
        ds = ImageDraw.Draw(o)
        for x, y, rr, ph in STARS:
            a = (pe - 0.35) / 0.65 * (0.6 + 0.4 * math.sin(ts * 2 + ph * 6.28))
            ds.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 250, 230, int(255 * a)))
    # 夕日（沈んでいく）
    sy = HOR - 110 + 260 * pe
    if sy < HOR + 60:
        g = glow(46, (255, 190, 110), max(0.0, 1 - pe * 1.1))
        o.alpha_composite(g, (int(470 - g.width / 2), int(sy - g.height / 2)))
    im.paste(o.convert('RGB'), (0, 0), o)
    # 夕日が水平線の下へ隠れる＝海を上からのせる
    sea = Image.blend(SEA_D, SEA_N, pe)
    ds2 = ImageDraw.Draw(sea)
    for k in range(26):                                   # 光の道・波のきらめき
        y = 6 + k * 6 + k * k * 0.12
        w = 20 + k * 6
        sh = 30 * math.sin(ts * 1.6 + k * 0.9)
        a = (1 - pe * 0.7) * (0.5 + 0.5 * math.sin(ts * 3 + k))
        c = lerp((255, 220, 160), (180, 190, 255), pe)
        if a > 0.15 and y < SAND - HOR:
            ds2.line([(470 - w + sh, y), (470 + w + sh, y)], fill=lerp(sea.getpixel((470, int(y))), c, a * 0.8), width=2)
    for k in range(5):                                    # 打ち寄せる白い波の線
        y = (SAND - HOR) - 8 - k * 26 + 6 * math.sin(ts * 1.2 + k)
        ds2.line([(0, y), (W, y + 4 * math.sin(ts + k))], fill=lerp((250, 230, 220), (120, 130, 170), pe), width=2)
    im.paste(sea, (0, HOR))
    mtc = lerp((70, 40, 90), (14, 12, 34), pe)
    im.paste(Image.new('RGB', (W, H), mtc), (0, 0), MT)
    im.paste(Image.blend(SAND_D, SAND_N, pe), (0, SAND))
    im.paste(Image.blend(PROM_D, PROM_N, pe), (0, PROM))
    im.paste((14, 10, 26), (0, PROM), DARK)
    ImageDraw.Draw(im).rectangle([0, PROM - 6, W, PROM + 2], fill=lerp((200, 160, 140), (60, 54, 80), pe))
    # ヤシ（ゆっくりゆれる）
    rgba = im.convert('RGBA')
    for pm, x, y, ph in ((PALM_L, -150, -300, 0), (PALM_R, W - 210, -200, 1.7)):
        rot = pm.rotate(2.0 * math.sin(ts * 0.9 + ph), resample=Image.BICUBIC, center=(180, pm.height))
        rgba.alpha_composite(rot, (x, y))
    # 街灯（夜に向けてともる）
    la = min(1.0, max(0.0, (pe - 0.55) / 0.3))
    dl = ImageDraw.Draw(rgba)
    for x, y, s in LAMPS:
        h = 230 * s
        dl.line([(x, y), (x, y - h)], fill=(40, 34, 56, 255), width=max(3, int(7 * s)))
        if la > 0:
            g = glow(18 * s, (255, 210, 130), la * (0.9 + 0.1 * math.sin(ts * 7 + x)))
            rgba.alpha_composite(g, (int(x - g.width / 2), int(y - h - g.height / 2)))
        else:
            dl.ellipse([x - 8 * s, y - h - 8 * s, x + 8 * s, y - h + 8 * s], fill=(90, 80, 100, 255))
    return rgba.convert('RGB')


if PREVIEW:
    for t in (0, DUR * 0.4, DUR * 0.7, DUR - 2):
        frame(int(t * FPS)).save(D + 'rio_f%03d.png' % int(t))
    print('preview', round(DUR, 1))
else:
    cmd = [FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'rio.mp4']
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(N):
        pr.stdin.write(frame(f).tobytes())
    pr.stdin.close()
    pr.wait()
    print('ok', N, round(DUR, 1))
