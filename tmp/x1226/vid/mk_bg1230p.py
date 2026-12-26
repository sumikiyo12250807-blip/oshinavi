# 12/30 J-POP の背景＝夜の大きなステンドグラスの窓（藍〜紫〜あかね・黒い鉛の線）。光がゆっくり波のように通る・24秒でつなぎ目なし
import math, subprocess, sys
import numpy as np, imageio_ffmpeg
from PIL import Image
D = 'C:/Users/user/oshinavi/tmp/video/matome1230p/'; W, H, FPS = 720, 1280, 30; N = FPS * 24
r = np.random.RandomState(31); n = 260
px, py = r.uniform(0, W, n), r.uniform(0, H, n)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
d1 = np.full((H, W), 1e9, np.float32); d2 = d1.copy(); lb = np.zeros((H, W), np.int32)
for i in range(n):
    d = np.hypot(xx - px[i], yy - py[i]); m = d < d1
    d2 = np.where(m, d1, np.minimum(d2, d)); lb = np.where(m, i, lb); d1 = np.where(m, d, d1)
lead = np.clip((d2 - d1 - 2.5) / 2.5, 0, 1)[..., None]
q = py / H
stops = np.array([(26, 34, 96), (58, 38, 120), (112, 42, 110), (150, 62, 72), (60, 34, 84)], float); at = [0, .3, .58, .78, 1]
col = np.stack([np.interp(q, at, stops[:, c]) for c in range(3)], 1) * r.uniform(.6, 1.15, n)[:, None]
sun = np.exp(-(((px - 360) / 240) ** 2 + ((py - 1010) / 150) ** 2)); col += sun[:, None] * np.array([70, 34, 4])
tex = (1 + .06 * np.sin(xx / 9 + yy / 23) * np.sin(yy / 13))[..., None]
ph = r.uniform(0, 6.28, n)
def frame(f):
    u = 2 * math.pi * f / N
    w = .82 + .2 * np.sin(2 * u - (px + py) / 260) + .1 * np.sin(3 * u + ph)
    g = np.exp(-((((px + py * .6) / 1500 - f / N * 1.0) % 1 - .5) / .07) ** 2)      # 通りすぎる光の帯
    c = col * w[:, None] + g[:, None] * np.array([46, 40, 30])
    x = c[lb] * tex * lead + (1 - lead) * np.array([8, 6, 16])
    return Image.fromarray(np.clip(x, 0, 255).astype(np.uint8))
frame(100).save(D + 'bg_f.png')
if len(sys.argv) < 2:
    p = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'bg_glass.mp4'], stdin=subprocess.PIPE)
    for f in range(N): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); p.wait(); print('ok', N)
