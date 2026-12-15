# -*- coding: utf-8 -*-
# 12/20 お笑い（アイリッシュ）の背景：暖炉の部屋のテーブル（タータンのクロス・木の板・暖炉の火の明かりが揺れる・クローバーの葉がふわふわ舞う）
#   絵本はこの上に render の側で置く（AREA 40〜1040×36〜684 → 背景 720 幅では 27〜693×24〜456）
#   曲の長さぶん通しで 720x1280・30fps → bg_book.mp4 ／ 引数ありで見本 book_f*.png だけ
import math, random, subprocess, re, sys
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
D = 'C:/Users/user/oshinavi/tmp/video/matome1220o/'
SONG = D + 'song.mp3'
W, H, FPS = 720, 1280, 30
r = subprocess.run([FF, '-hide_banner', '-i', SONG], capture_output=True, text=True, encoding='utf-8', errors='replace')
m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', r.stderr)
DUR = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
N = int(FPS * (DUR + 1.0))
PREVIEW = len(sys.argv) > 1
rnd = random.Random(1220)

BASE = Image.new('RGBA', (W, H), (0, 0, 0, 255))
d = ImageDraw.Draw(BASE)
# タータンのクロス（深緑の地に赤と黄の線）
d.rectangle([0, 0, W, H], fill=(30, 70, 48, 255))
for x in range(0, W, 120):
    d.rectangle([x, 0, x + 46, H], fill=(22, 52, 36, 255))
    d.rectangle([x + 70, 0, x + 76, H], fill=(170, 40, 40, 255))
    d.rectangle([x + 96, 0, x + 98, H], fill=(220, 190, 80, 255))
for y in range(0, H, 120):
    d.rectangle([0, y, W, y + 46], fill=(22, 52, 36, 170))
    d.rectangle([0, y + 70, W, y + 76], fill=(170, 40, 40, 200))
    d.rectangle([0, y + 96, W, y + 98], fill=(220, 190, 80, 200))
BASE = BASE.filter(ImageFilter.GaussianBlur(1.2))
# 下の方は木のテーブルの縁（字幕の場所＝タータンが途切れて落ち着いた木の色）
d = ImageDraw.Draw(BASE)
for y in range(560, H):
    u = (y - 560) / (H - 560)
    d.line([(0, y), (W, y)], fill=(int(70 - 40 * u), int(44 - 26 * u), int(26 - 16 * u), 255))
for k in range(0, W, 90):
    d.line([(k, 560), (k + 30, H)], fill=(50, 30, 16, 255), width=2)
d.rectangle([0, 556, W, 566], fill=(110, 70, 36, 255))
# 四隅を暗く
vg = Image.new('L', (W, H), 0)
dv = ImageDraw.Draw(vg)
dv.ellipse([-260, -200, W + 260, H + 200], fill=255)
vg = vg.filter(ImageFilter.GaussianBlur(120))
dark = Image.new('RGBA', (W, H), (0, 0, 0, 200))
dark.putalpha(vg.point(lambda v: 200 - int(v * 200 / 255)))
BASE.alpha_composite(dark)
LEAVES = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(9, 16), rnd.uniform(0, 6.28), rnd.uniform(14, 30)) for _ in range(16)]


def clover(dr, x, y, s, a, col):
    for k in range(3):
        aa = a + k * 2 * math.pi / 3
        cx, cy = x + s * 0.55 * math.cos(aa), y + s * 0.55 * math.sin(aa)
        dr.ellipse([cx - s * 0.5, cy - s * 0.5, cx + s * 0.5, cy + s * 0.5], fill=col)
    dr.line([(x, y), (x + s * 0.2, y + s * 1.1)], fill=col, width=2)


def frame(f):
    ts = f / FPS
    im = BASE.copy()
    # 暖炉の明かり（右下から・ゆらぐ）
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dg = ImageDraw.Draw(gl)
    fl = 1 + 0.12 * math.sin(ts * 5.3) + 0.07 * math.sin(ts * 11.7)
    dg.ellipse([W - 420 * fl, H - 700 * fl, W + 300, H + 200], fill=(255, 150, 60, int(46 * fl)))
    im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(80)))
    # 舞うクローバーの葉
    lf = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lf)
    for x, y, s, ph, sp in LEAVES:
        yy = (y + ts * sp) % (H + 60) - 30
        xx = x + 26 * math.sin(ts * 0.7 + ph)
        clover(dl, xx, yy, s, ts * 0.8 + ph, (120, 200, 110, 150))
    im.alpha_composite(lf)
    return im.convert('RGB')


if PREVIEW:
    for t in (0, 30):
        frame(int(t * FPS)).save(D + 'book_f%03d.png' % int(t))
    print('preview', round(DUR, 1))
else:
    cmd = [FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'bg_book.mp4']
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(N):
        pr.stdin.write(frame(f).tobytes())
    pr.stdin.close()
    pr.wait()
    print('ok', N, round(DUR, 1))
