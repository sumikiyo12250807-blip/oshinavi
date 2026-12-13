# -*- coding: utf-8 -*-
# 12/18 お笑い（演歌・紙芝居の寄席の話）の背景：夜の寄席の中（あたしが描く）
#   こげ茶の板の壁・うっすら金の七宝の模様・上と下に赤白の提灯の列が風にゆれる・窓の外から雪がちらちら舞い込む
#   上の紙芝居の舞台のまわりと、下の流れる字幕の後ろの地になる＝明るすぎない・字が読める暗さ
#   720x1280・30fps・曲の長さぶん → bg_yose.mp4 ／ 引数ありで見本 yose_f*.png だけ
import math, random, subprocess, re, sys
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
D = 'C:/Users/user/oshinavi/tmp/video/matome1218o/'
W, H, FPS = 720, 1280, 30
r = subprocess.run([FF, '-hide_banner', '-i', D + 'song.mp3'], capture_output=True, text=True, encoding='utf-8', errors='replace')
m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', r.stderr)
DUR = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
N = int(FPS * (DUR + 1.0))
PREVIEW = len(sys.argv) > 1


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


BASE = Image.new('RGBA', (W, H), (0, 0, 0, 255))
d = ImageDraw.Draw(BASE)
for y in range(H):
    d.line([(0, y), (W, y)], fill=lerp((58, 32, 18), (22, 12, 8), y / H) + (255,))
for x in range(0, W, 48):                                   # 板の継ぎ目
    d.line([(x, 0), (x, H)], fill=(40, 22, 12, 255), width=2)
pat = Image.new('RGBA', (W, H), (0, 0, 0, 0))               # 金の七宝（うっすら）
dp = ImageDraw.Draw(pat)
for yy in range(0, H + 60, 60):
    for xx in range(0, W + 60, 60):
        dp.ellipse([xx - 30, yy - 30, xx + 30, yy + 30], outline=(210, 170, 90, 26), width=2)
BASE.alpha_composite(pat)
rnd = random.Random(1218)
LAN = []
for row, y in ((0, 70), (1, 1210)):
    for k in range(7):
        LAN.append((60 + k * 100, y, (k + row) % 2, rnd.uniform(0, 6.28)))
SNOW = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 3.5), rnd.uniform(20, 45), rnd.uniform(0, 6.28)) for _ in range(70)]


def lantern(col):
    L = Image.new('RGBA', (70, 100), (0, 0, 0, 0))
    dl = ImageDraw.Draw(L)
    body = (200, 30, 30) if col == 0 else (245, 235, 210)
    dl.rectangle([25, 0, 45, 10], fill=(30, 20, 10, 255))
    dl.ellipse([5, 10, 65, 90], fill=body + (255,))
    for k in range(5):
        dl.arc([5, 14 + k * 14, 65, 30 + k * 14], 0, 180, fill=lerp(body, (0, 0, 0), 0.35) + (255,), width=2)
    dl.rectangle([25, 88, 45, 98], fill=(30, 20, 10, 255))
    return L


LAMP = [lantern(0), lantern(1)]


def frame(f):
    ts = f / FPS
    im = BASE.copy()
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dg = ImageDraw.Draw(g)
    for x, y, col, ph in LAN:
        a = 0.75 + 0.25 * math.sin(ts * 1.7 + ph)
        dg.ellipse([x - 70, y - 50, x + 70, y + 110], fill=(255, 170, 80, int(70 * a)))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(24)))
    for x, y, col, ph in LAN:
        ang = 5 * math.sin(ts * 0.9 + ph)
        L = LAMP[col].rotate(ang, resample=Image.BICUBIC, expand=True, center=(35, 0))
        im.alpha_composite(L, (int(x - L.width / 2), int(y - 10)))
    s = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ds = ImageDraw.Draw(s)
    for x, y, rr, sp, ph in SNOW:
        yy = (y + ts * sp) % H
        xx = x + 14 * math.sin(ts * 0.6 + ph)
        ds.ellipse([xx - rr, yy - rr, xx + rr, yy + rr], fill=(255, 255, 255, 120))
    im.alpha_composite(s.filter(ImageFilter.GaussianBlur(0.8)))
    return im.convert('RGB')


if PREVIEW:
    for t in (0, 40):
        frame(int(t * FPS)).save(D + 'yose_f%03d.png' % t)
    print('preview', round(DUR, 1))
else:
    cmd = [FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', D + 'bg_yose.mp4']
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(N):
        pr.stdin.write(frame(f).tobytes())
    pr.stdin.close()
    pr.wait()
    print('ok', N, round(DUR, 1))
