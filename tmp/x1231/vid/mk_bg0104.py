# 1/4 の背景（720x1280・24秒でつなぎ目なし）o＝冬の青空にふる雪／p＝星のまたたく紺の夜空と、ゆっくりゆれるオーロラ
import math, os, subprocess, sys
import numpy as np, cv2, imageio_ffmpeg
cv2.setNumThreads(2)
K = sys.argv[1]; D = 'C:/Users/user/oshinavi/tmp/video/matome0104%s/' % K; os.makedirs(D, exist_ok=True); W, H, FPS = 720, 1280, 30; N = FPS * 24; w2, h2 = W // 2, H // 2; C = np.float32
r = np.random.RandomState(14); yy = np.linspace(0, 1, h2, dtype=np.float32)[:, None, None]; xx = np.linspace(0, 1, w2, dtype=np.float32)[None]
def noise(sx, sy, p):
    n = r.normal(size=(h2, w2)); fy, fx = np.fft.fftfreq(h2)[:, None], np.fft.fftfreq(w2)[None]
    g = np.fft.ifft2(np.fft.fft2(n) / (.006 + np.hypot(fx * sx, fy * sy)) ** p).real; return ((g - g.mean()) / g.std()).astype(np.float32)
C1, C2 = noise(.8, 1.4, 2.4), noise(.8, 1.2, 2.2)
SN = [(r.uniform(0, W), r.uniform(0, H), int(r.randint(2, 5)), r.uniform(2, 6.5), r.uniform(0, 6.28), int(r.randint(1, 3))) for _ in range(110)]
ST = [(r.uniform(0, W), r.uniform(0, H), r.uniform(1, 2.9), r.uniform(0, 6.28), int(r.randint(3, 11))) for _ in range(170)]
def frame(f):
    u = f / N; w = 2 * math.pi * u
    if K == 'o':
        x = C([34, 104, 178]) * (1 - yy) + C([112, 160, 206]) * yy; n = .55 * np.roll(C1, int(u * w2), 1) + .45 * np.roll(C2, int(2 * u * w2), 1); m = np.clip(n * .7 - .3, 0, 1)[..., None] * .42; x = x * (1 - m) + C([214, 230, 244]) * m
    else:
        x = C([10, 16, 52]) * (1 - yy) + C([40, 40, 100]) * yy; Y = yy[..., 0]; v = 0
        for i, (c0, a, k, col) in enumerate(((.22, .06, 1, (40, 150, 150)), (.38, .08, 2, (110, 70, 190)), (.62, .07, 1, (40, 110, 190)))):
            y0 = c0 + a * np.sin(2 * math.pi * (xx * (1 + .4 * i)) + k * w + i * 2) + .02 * np.sin(9 * xx + 2 * w); d = Y - y0; g = np.where(d < 0, np.exp(d / .13), np.exp(-d / .025)) * (.55 + .2 * np.sin(14 * xx + i + w)); x = x + (g * .55)[..., None] * C(col)
    x = cv2.resize(np.broadcast_to(x, (h2, w2, 3)).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
    if K == 'o':
        for X, Y, k, z, p, q in SN: cv2.circle(x, (int((X + 22 * math.sin(q * w + p)) * 8), int(((Y + k * u * H) % H) * 8)), int(z * 8), (250, 252, 255), -1, cv2.LINE_AA, 3)
    else:
        for X, Y, z, p, k in ST: a = .35 + .65 * (.5 + .5 * math.sin(k * w + p)); cv2.circle(x, (int(X * 8), int(Y * 8)), int(z * 8), tuple(float(c) for c in C([255, 246, 214]) * a + x[int(Y), int(X)] * (1 - a)), -1, cv2.LINE_AA, 3)
    return np.clip(x, 0, 255).astype(np.uint8)
p = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '3', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'bg_0104.mp4'], stdin=subprocess.PIPE)
for f in range(N): p.stdin.write(frame(f).tobytes())
p.stdin.close(); p.wait(); cv2.imwrite(D + 'bg_chk.jpg', cv2.resize(np.concatenate([frame(0), frame(N // 2)], 1), None, fx=.4, fy=.4)[..., ::-1]); print('ok', K, p.returncode)
