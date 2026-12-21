# -*- coding: utf-8 -*-
# 12/24 まとめ2本の背景（あたしが描く・720x1280・30fps・曲の長さぶん）＝tmp/x1219/vid/mk_bg1223.py の写し
#   o＝「サンタを待つ夜」：子ども部屋の夜（あたたかいオレンジの壁・暖炉の火のゆらぎ・下は木の床）＋雪
#   p＝「片方の手袋」：雪の夜空（紺から青のグラデーション・遠くの街の金の灯り・ゆっくり降る雪）
#   使い方： python mk_bg1225.py o|p [prev]
import math, random, subprocess, re, sys
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
KEY = sys.argv[1]
D = 'C:/Users/user/oshinavi/tmp/video/matome1225%s/' % KEY
SONG = D + 'song.mp3'
W, H, FPS = 720, 1280, 30
r = subprocess.run([FF, '-hide_banner', '-i', SONG], capture_output=True, text=True, encoding='utf-8', errors='replace')
m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', r.stderr)
DUR = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
N = int(FPS * (DUR + 1.0))
PREVIEW = len(sys.argv) > 2
rnd = random.Random(1225)
FLOOR = 470

BASE = Image.new('RGBA', (W, H), (0, 0, 0, 255))
d = ImageDraw.Draw(BASE)
if KEY == 'o':
    for y in range(FLOOR):                                                     # オレンジの壁（上は暗め）
        k = y / FLOOR
        d.line([(0, y), (W, y)], fill=(int(120 + 70 * k), int(56 + 40 * k), int(28 + 14 * k), 255))
    for i in range(0, W + 48, 48):                                             # 壁紙の縦じま
        d.line([(i, 0), (i, FLOOR)], fill=(160, 84, 40, 255), width=2)
    d.rectangle([0, FLOOR, W, H], fill=(64, 36, 20, 255))                     # 木の床（暗め＝字幕が読める）
    for y in range(FLOOR + 30, H, 60):
        d.line([(0, y), (W, y)], fill=(48, 26, 14, 255), width=3)
    d.rectangle([0, FLOOR - 10, W, FLOOR + 4], fill=(140, 92, 48, 255))
    SNOW_C = (255, 245, 230, 120)
else:
    for y in range(H):                                                         # 夜空のグラデーション
        k = y / H
        d.line([(0, y), (W, y)], fill=(int(10 + 20 * k), int(18 + 40 * k), int(50 + 70 * k), 255))
    for _ in range(90):                                                        # 星
        x, y = rnd.uniform(0, W), rnd.uniform(0, FLOOR)
        s = rnd.uniform(0.8, 2.0)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(255, 255, 240, 200))
    for i in range(0, W, 14):                                                  # 遠くの街の灯り（下のほう）
        hgt = rnd.randint(30, 120)
        d.rectangle([i, H - 380 - hgt, i + 12, H - 380], fill=(22, 30, 60, 255))
    d.rectangle([0, H - 380, W, H], fill=(18, 24, 48, 255))
    SNOW_C = (255, 255, 255, 190)
BASE = BASE.filter(ImageFilter.GaussianBlur(0.8))
vg = Image.new('L', (W, H), 0)
ImageDraw.Draw(vg).ellipse([-260, -200, W + 260, H + 200], fill=255)
vg = vg.filter(ImageFilter.GaussianBlur(120))
dark = Image.new('RGBA', (W, H), (10, 8, 14, 170))
dark.putalpha(vg.point(lambda v: 170 - int(v * 170 / 255)))
BASE.alpha_composite(dark)
FL = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 4.5), rnd.uniform(0, 6.28), rnd.uniform(30, 80)) for _ in range(140)]
LIGHTS = [(rnd.uniform(0, W), rnd.uniform(H - 500, H - 380), rnd.uniform(0, 6.28)) for _ in range(60)]


def frame(f):
    ts = f / FPS
    im = BASE.copy()
    lf = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lf)
    if KEY == 'o':                                                             # 暖炉の火のゆらぎ（下から明るく）
        a = 0.5 + 0.25 * math.sin(ts * 5.3) + 0.15 * math.sin(ts * 8.1 + 1.0)
        dl.ellipse([-200, FLOOR - 260, W + 200, FLOOR + 260], fill=(255, 150, 60, int(50 * a)))
    else:                                                                      # 街の金の灯り（またたく）
        for x, y, ph in LIGHTS:
            a = 0.5 + 0.5 * math.sin(ts * 1.6 + ph)
            dl.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 210, 120, int(60 * a)))
            dl.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(255, 226, 150, int(150 + 100 * a)))
    for x, y, s, ph, sp in FL:
        yy = (y + ts * sp) % (H + 20) - 10
        xx = x + 18 * math.sin(ts * 0.7 + ph)
        dl.ellipse([xx - s, yy - s, xx + s, yy + s], fill=SNOW_C)
    im.alpha_composite(lf)
    return im.convert('RGB')


if PREVIEW:
    for t in (0, 30):
        frame(int(t * FPS)).save(D + 'bg_f%03d.png' % int(t))
    print('preview', round(DUR, 1))
else:
    cmd = [FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', D + ('bg_room.mp4' if KEY == 'o' else 'bg_nightsky.mp4')]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(N):
        pr.stdin.write(frame(f).tobytes())
    pr.stdin.close()
    pr.wait()
    print('ok', N, round(DUR, 1))
