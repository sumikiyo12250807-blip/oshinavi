# 12/30 お笑いの背景＝深い緑の千代紙（麻の葉もよう）に、雪と小さなカレンダーの紙がゆっくり舞う・24秒でつなぎ目なし
import math, subprocess, sys
import numpy as np, imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFilter
D = 'C:/Users/user/oshinavi/tmp/video/matome1230o/'; W, H, FPS = 720, 1280, 30; N = FPS * 24
import os; os.makedirs(D, exist_ok=True)
S = 2; g = Image.new('RGB', (W * S, H * S), (22, 92, 84)); d = ImageDraw.Draw(g)
a = 60 * S; h = a * math.sqrt(3) / 2; col = (44, 124, 110)
for j in range(-1, int(H * S / h) + 2):                    # 三角を敷きつめて、まん中へ線＝麻の葉
    for i in range(-1, int(W * S / a) + 2):
        x = i * a + (a / 2 if j % 2 else 0); y = j * h
        for tri in (((x, y), (x + a, y), (x + a / 2, y + h)), ((x + a / 2, y + h), (x + a * 1.5, y + h), (x + a, y))):
            c = (sum(p[0] for p in tri) / 3, sum(p[1] for p in tri) / 3)
            d.line(tri + (tri[0],), fill=col, width=3 * S // 2)
            for p in tri: d.line((p, c), fill=col, width=3 * S // 2)
base = np.asarray(g.resize((W, H), Image.LANCZOS), np.float32)
v = np.linspace(0, 1, H)[:, None, None]; base = base * (1.12 - .5 * np.abs(v - .45)) + np.array([24, 8, -6]) * np.clip(v - .6, 0, 1) * 2
r = np.random.RandomState(9)
SN = [(r.uniform(0, W), r.uniform(0, H), r.randint(1, 4), r.uniform(2, 5), r.uniform(0, 6.28)) for _ in range(90)]
PA = []
for i in range(16):
    w = int(r.uniform(26, 46)); p = Image.new('RGBA', (w, int(w * 1.2)), (250, 246, 232, 96)); q = ImageDraw.Draw(p)
    q.rectangle((0, 0, w, w * .24), fill=[(206, 66, 54, 120), (236, 172, 60, 120)][i % 2])
    PA.append((p, r.uniform(0, W), r.uniform(0, H + 120), r.randint(1, 3), r.uniform(0, 6.28), r.choice([-1, 1])))
def frame(f):
    u = f / N; im = Image.fromarray(np.clip(base * (1 + .04 * math.sin(2 * math.pi * u)), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im, 'RGBA')
    for x, y, k, z, p in SN:
        yy = (y + k * u * H) % H; xx = x + 14 * math.sin(2 * math.pi * 2 * u + p); d.ellipse((xx - z, yy - z, xx + z, yy + z), fill=(236, 248, 242, 120))
    for p, x, y, k, ph, s in PA:
        yy = (y + k * u * (H + 120)) % (H + 120) - 60; q = p.resize((max(3, int(p.width * (.4 + .6 * abs(math.cos(2 * math.pi * 3 * u + ph))))), p.height)).rotate(s * 360 * u + ph * 57, expand=True, resample=Image.BILINEAR)
        im.paste(q, (int(x + 20 * math.sin(2 * math.pi * u + ph)), int(yy)), q)
    return im
if len(sys.argv) < 2:
    p = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'bg_koyomi.mp4'], stdin=subprocess.PIPE)
    for f in range(N): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); p.wait(); print('ok', N)
