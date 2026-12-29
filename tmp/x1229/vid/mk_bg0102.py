# 1/2 の背景（24秒でつなぎ目なし・720x1280）o＝墨色の水墨の雲と舞う朱色の花びら／p＝夜のおふろの青いタイル・のぼる湯気・浮かぶゆず
import math, subprocess, sys
import numpy as np, cv2, imageio_ffmpeg
cv2.setNumThreads(2)
K = sys.argv[1]; D = 'C:/Users/user/oshinavi/tmp/video/matome0102%s/' % K; W, H, FPS = 720, 1280, 30; N = FPS * 24
r = np.random.RandomState(12); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def noise(sx, sy, p):
    n = r.normal(size=(H, W)); fy, fx = np.fft.fftfreq(H)[:, None], np.fft.fftfreq(W)[None]
    g = np.fft.ifft2(np.fft.fft2(n) / (.004 + np.hypot(fx * sx, fy * sy)) ** p).real; return ((g - g.mean()) / g.std()).astype(np.float32)
C1, C2 = noise(2.0, .45, 2.4) if K == 'o' else noise(1.3, .6, 2.2), noise(1.7, .5, 2.4) if K == 'o' else noise(1.2, .7, 2.4)
if K == 'o': base = np.stack([134 - 44 * yy / H, 26 - 8 * yy / H, 34 - 8 * yy / H], 2)
else:
    T = 90; gx, gy = np.minimum(xx % T, T - xx % T), np.minimum(yy % T, T - yy % T); g = np.minimum(gx, gy); tone = r.uniform(.88, 1.1, (H // T + 1, W // T + 1))[(yy // T).astype(int), (xx // T).astype(int)][..., None]
    base = np.float32([22, 76, 112]) * tone * (1.12 - .4 * yy / H)[..., None]; base = base * (1 + .16 * np.clip((8 - np.minimum(xx % T, yy % T)) / 5, 0, 1))[..., None]; ln = np.clip(2.6 - g, 0, 1)[..., None]; base = base * (1 - ln) + np.float32([12, 48, 76]) * ln
side = lambda: r.uniform(4, 26) if r.uniform() < .5 else r.uniform(658, 716)
P = [(side(), r.uniform(0, H), r.randint(1, 3), r.uniform(5, 11) if K == 'o' else r.uniform(16, 32), r.uniform(0, 6.28), r.choice([-1, 1])) for _ in range(34 if K == 'o' else 13)]
def frame(f):
    u = f / N; w = 2 * math.pi * u
    if K == 'o': n = .5 * np.roll(C1, -int(u * W), 1) + .5 * np.roll(C2, -int(2 * u * W) % W, 1); x = base + np.clip(n - .3, 0, 2)[..., None] * np.float32([46, 26, 12])
    else: n = .5 * np.roll(C1, -int(2 * u * H) % H, 0) + .5 * np.roll(C2, -int(3 * u * H) % H, 0); x = base + (np.clip(n - .5, 0, 2) * 30)[..., None]
    x = np.ascontiguousarray(x.astype(np.float32))
    for X, Y, k, z, p, sg in P:
        if K == 'o':
            y_ = (Y + k * u * H) % H; x_ = X + 12 * math.sin(2 * w + p); cv2.ellipse(x, (int(x_ * 8), int(y_ * 8)), (int(z * 8), int(z * 8 * (.35 + .3 * abs(math.cos(3 * w + p))))), math.degrees(sg * 2 * w + p), 0, 360, (238, 188, 92) if k == 1 else (244, 170, 176), -1, cv2.LINE_AA, 3)
        else:
            y_ = (Y - k * u * (H + 80)) % (H + 80) - 40; x_ = X + 6 * math.sin(2 * w + p); c = (int(x_ * 8), int(y_ * 8))
            cv2.circle(x, c, int(z * 8), (196, 146, 34), -1, cv2.LINE_AA, 3); cv2.circle(x, (c[0] - int(z * .6), c[1] - int(z * .6)), int(z * 6.9), (224, 178, 52), -1, cv2.LINE_AA, 3); cv2.circle(x, (c[0] - int(z * 2.6), c[1] - int(z * 2.8)), int(z * 1.8), (240, 210, 120), -1, cv2.LINE_AA, 3)
    return np.clip(x, 0, 255).astype(np.uint8)
p = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '3', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'bg_0102.mp4'], stdin=subprocess.PIPE)
for f in range(N): p.stdin.write(frame(f).tobytes())
p.stdin.close(); p.wait(); print('ok', K)
