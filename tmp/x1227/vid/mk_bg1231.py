# 12/31 の背景（24秒でつなぎ目なし・720x1280）o＝深い赤の緞帳と金の光／p＝雪の降る星空とオーロラ。上は舞台の絵の上のふち、下は絵の下のふちの色につなげる
import math, subprocess, sys
import numpy as np, cv2, imageio_ffmpeg
from PIL import Image
K = sys.argv[1]; D = 'C:/Users/user/oshinavi/tmp/video/matome1231%s/' % K
W, H, FPS = 720, 1280, 30; N = FPS * 24
pic = np.asarray(Image.open('C:/Users/user/Downloads/daiku_%s_1231_bg.png' % {'o': 'owarai', 'p': 'jpop'}[K]).convert('RGB')).astype(np.float32)
top, bot = pic[:50].mean((0, 1)), pic[-60:].mean((0, 1))
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
at = [0, 330, 470, 760, 1279]
cols = {'o': [top, bot * .8, bot * .62, (112, 20, 30), (60, 8, 20)], 'p': [top, (24, 60, 110), bot * .55, (22, 48, 104), (12, 18, 60)]}[K]
base = np.stack([np.interp(yy[:, 0], at, [float(c[i]) for c in cols]) for i in range(3)], 1)[:, None, :].repeat(W, 1).astype(np.float32)
r = np.random.RandomState(1231); n = 70 if K == 'o' else 150
px, py, ps, pp, sp = r.uniform(0, W, n), r.uniform(0, H, n), r.uniform(1.5, 9 if K == 'o' else 4.2, n), r.uniform(0, 6.28, n), r.randint(1, 4, n)
def frame(f):
    u = 2 * math.pi * f / N
    if K == 'o':
        fold = .84 + .2 * np.sin(xx[0] / 15 + .5 * np.sin(xx[0] / 60) + .35 * math.sin(u))
        w = np.clip((yy[:, :1] - 440) / 120, 0, 1)
        x = base * (1 - w + w * fold[None, :])[..., None]
    else:
        a = np.exp(-((yy - 760 - 60 * np.sin(xx / 150 + u) - 26 * np.sin(xx / 61 - 2 * u)) / 95) ** 2) * (.6 + .4 * np.sin(xx / 90 - u))
        x = base + a[..., None] * np.array([18, 78, 74], np.float32)
    g = np.zeros((H, W), np.float32)
    for i in range(n):
        if K == 'o': X, Y, al = px[i] + 14 * math.sin(u + pp[i]), (py[i] - H * sp[i] * f / N) % H, .35 + .3 * math.sin(2 * u + pp[i])     # 金の光は上へ
        else: X, Y, al = px[i] + 16 * math.sin(2 * u + pp[i]), (py[i] + H * sp[i] * f / N) % H, .8                                      # 雪は下へ
        cv2.circle(g, (int(X * 8), int(Y * 8)), int(ps[i] * 8), al, -1, cv2.LINE_AA, 3)
    g = cv2.GaussianBlur(g, (0, 0), 2.2 if K == 'o' else 1.1)
    x = x + g[..., None] * np.array((235, 170, 70) if K == 'o' else (200, 215, 235), np.float32) * .8
    return np.clip(x, 0, 255).astype(np.uint8)
Image.fromarray(frame(100)).save(D + 'bg_f.png')
p = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-threads', '3', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'bg_1231.mp4'], stdin=subprocess.PIPE)
for f in range(N): p.stdin.write(frame(f).tobytes())
p.stdin.close(); p.wait(); print('ok', K, N)
