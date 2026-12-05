# -*- coding: utf-8 -*-
# 12/5 すちこ「お笑いのかしのほうは、韓流スターな姐さんのファッションショー」（12/9 お笑い・曲は夜の交差点と信号のシンセポップ）
#  雨上がりの夜の街のイラスト：ビルの灯り・街灯の光・濡れた道路に信号と灯りがにじんで映る・手前の横断歩道が花道
#  信号は 6 秒ごとに 赤→青（12秒で2回＝姐さんが1人ずつ歩き出す合図に使える）・照り返しがゆらめく・つなぎ目なし（720x1280・30fps）
import math, random, subprocess
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
D = 'C:/Users/user/oshinavi/tmp/video/matome1209o/'
W, H, FPS, SEC = 720, 1280, 30, 12
N = FPS * SEC
random.seed(12)
HOR = 640   # 道路の奥（消失点の高さ）


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


# 空とビル（動かない地）
base = Image.new('RGBA', (W, H))
d = ImageDraw.Draw(base)
for y in range(HOR):
    d.line([(0, y), (W, y)], fill=lerp((18, 16, 48), (70, 40, 90), y / HOR) + (255,))
WIN = []
for side in (0, 1):
    x = 0 if side == 0 else W
    for b in range(4):
        bw = random.randint(110, 170)
        top = random.randint(120, 360)
        x0 = x if side == 0 else x - bw
        d.rectangle([x0, top, x0 + bw, HOR + 40], fill=lerp((28, 26, 60), (40, 34, 70), b / 3) + (255,))
        for wy in range(top + 20, HOR, 34):
            for wx in range(x0 + 12, x0 + bw - 20, 26):
                if random.random() < 0.55:
                    WIN.append((wx, wy, random.choice([(255, 214, 140), (255, 180, 220), (150, 220, 255)]), random.uniform(0, 1)))
        x = x0 + bw + 8 if side == 0 else x0 - 8
        if (side == 0 and x > W * 0.33) or (side == 1 and x < W * 0.67):
            break
# 看板のネオン（ハングル風でなく形だけ＝文字は描かない）
NEON = [(60, 300, 130, 40, (255, 70, 160)), (560, 260, 110, 36, (70, 220, 255)), (90, 470, 90, 30, (255, 200, 60)), (590, 430, 90, 30, (180, 110, 255))]
# 道路（下）：濡れた濃い紫
for y in range(HOR, H):
    d.line([(0, y), (W, y)], fill=lerp((40, 30, 70), (14, 12, 28), (y - HOR) / (H - HOR)) + (255,))
# 道路の端の線（遠近）
d.line([(W / 2 - 40, HOR), (-200, H)], fill=(90, 80, 120, 255), width=4)
d.line([(W / 2 + 40, HOR), (W + 200, H)], fill=(90, 80, 120, 255), width=4)


def crosswalk(im, t):
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(o)
    for k in range(7):          # 手前の横断歩道（遠近の台形）
        y1 = 930 + k * 50
        y2 = y1 + 28
        sh = 1 + (y1 - 930) / 400
        dd.polygon([(W / 2 - 230 * sh, y1), (W / 2 + 230 * sh, y1), (W / 2 + 240 * sh, y2), (W / 2 - 240 * sh, y2)], fill=(230, 230, 245, 150))
    im.alpha_composite(o)


def light(cx, cy, r, col, a):
    s = int(r * 6)
    g = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([s / 2 - r * 2, s / 2 - r * 2, s / 2 + r * 2, s / 2 + r * 2], fill=col + (int(110 * a),))
    g = g.filter(ImageFilter.GaussianBlur(r))
    ImageDraw.Draw(g).ellipse([s / 2 - r * 0.6, s / 2 - r * 0.6, s / 2 + r * 0.6, s / 2 + r * 0.6], fill=lerp(col, (255, 255, 255), 0.5) + (int(255 * a),))
    return g, (int(cx - s / 2), int(cy - s / 2))


LAMPS = [(150, 560), (570, 560), (40, 700), (680, 700)]
RAIN = [(random.uniform(0, W), random.uniform(0, 1), random.uniform(18, 34)) for _ in range(70)]

cmd = [FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
       '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'seoul.mp4']
pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for f in range(N):
    t = f / N
    im = base.copy()
    dw = ImageDraw.Draw(im)
    for wx, wy, c, p in WIN:      # 窓の灯りがゆっくり明滅（12秒で1回）
        a = 0.55 + 0.45 * math.sin(2 * math.pi * (t + p))
        dw.rectangle([wx, wy, wx + 14, wy + 18], fill=c + (int(120 + 135 * a),))
    for x, y, w, h, c in NEON:
        a = 0.6 + 0.4 * abs(math.sin(2 * math.pi * 3 * t + x))
        g, pos = light(x + w / 2, y + h / 2, h * 0.9, c, a)
        im.alpha_composite(g, pos)
        dw.rounded_rectangle([x, y, x + w, y + h], radius=10, outline=c + (255,), width=5)
    # 信号：0〜6秒 赤・6〜12秒 青（切り替えの0.3秒は両方うすく）
    green = (t * SEC) % 12 >= 6
    sig = (60, 230, 160) if green else (255, 60, 70)
    dw.rectangle([W / 2 - 22, 470, W / 2 + 22, 560], fill=(20, 20, 30, 255))
    dw.line([(W / 2, 560), (W / 2, 640)], fill=(20, 20, 30, 255), width=8)
    g, pos = light(W / 2, 492 if not green else 538, 14, sig, 1.0)
    im.alpha_composite(g, pos)
    for lx, ly in LAMPS:
        g, pos = light(lx, ly, 18, (255, 220, 150), 0.95)
        im.alpha_composite(g, pos)
    # 濡れた道路の照り返し（縦に伸びてゆらめく）
    rf = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(rf)
    for lx, ly, c, L in [(W / 2, 515, sig, 520)] + [(x + w / 2, y + h / 2, c, 380) for x, y, w, h, c in NEON] + [(lx, ly, (255, 220, 150), 420) for lx, ly in LAMPS]:
        for s in range(0, int(L), 10):
            yy = HOR + 20 + s * (1 if ly < HOR else 0.8)
            wob = 10 * math.sin(2 * math.pi * (2 * t) + s / 40)
            wdt = 10 + s / 18
            dr.line([(lx + wob - wdt, yy), (lx + wob + wdt, yy)], fill=c + (int(120 * (1 - s / L)),), width=5)
    im.alpha_composite(rf.filter(ImageFilter.GaussianBlur(3)))
    crosswalk(im, t)
    # 小雨（12秒で2周）
    dr2 = ImageDraw.Draw(im)
    for x, p, L in RAIN:
        y = ((p + 2 * t) % 1) * (H + 60) - 30
        dr2.line([(x, y), (x - 4, y + L)], fill=(200, 210, 255, 90), width=2)
    pr.stdin.write(im.convert('RGB').tobytes())
    if f in (60, 240):
        im.convert('RGB').save(D + 'seoul_f%03d.png' % f)
pr.stdin.close(); pr.wait()
print('ok')
