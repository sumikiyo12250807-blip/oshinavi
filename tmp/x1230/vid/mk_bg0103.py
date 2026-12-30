# 1/3 の背景（720x1280）o＝曲と同じ長さの空（青空 → 夜空 → 夕焼け → 青空・雲が下へ流れ、お月さまのあとは上へ）／p＝春の野原のやわらかい光と舞う黄色い花びら（24秒でつなぎ目なし）
import math, subprocess, sys
import numpy as np, cv2, imageio_ffmpeg
cv2.setNumThreads(2)
K = sys.argv[1]; D = 'C:/Users/user/oshinavi/tmp/video/matome0103%s/' % K; W, H, FPS = 720, 1280, 30; N = int(FPS * (79 if K == 'o' else 24)); G = 2; w2, h2 = W // G, H // G   # 雲は半分の大きさで作って広げる
r = np.random.RandomState(13); yy = np.linspace(0, 1, h2, dtype=np.float32)[:, None, None]
def noise(sx, sy, p):
    n = r.normal(size=(h2, w2)); fy, fx = np.fft.fftfreq(h2)[:, None], np.fft.fftfreq(w2)[None]
    g = np.fft.ifft2(np.fft.fft2(n) / (.006 + np.hypot(fx * sx, fy * sy)) ** p).real; return ((g - g.mean()) / g.std()).astype(np.float32)
C1, C2 = noise(.8, 1.3, 2.4), noise(.8, 1.2, 2.2); C = np.float32
SKY = [(0, (38, 112, 190), (96, 168, 220)), (14, (30, 96, 186), (84, 156, 216)), (24, (22, 62, 140), (56, 110, 178)), (28, (12, 18, 58), (34, 40, 98)), (37.5, (12, 18, 58), (34, 40, 98)), (41, (104, 66, 128), (214, 120, 84)), (46, (140, 82, 140), (206, 120, 120)), (50, (34, 100, 186), (90, 160, 216)), (59, (34, 100, 186), (90, 160, 216)), (64, (112, 72, 128), (206, 116, 88)), (90, (112, 72, 128), (206, 116, 88))]
def sky(t):
    for (a, p, q), (b, p2, q2) in zip(SKY, SKY[1:]):
        if a <= t <= b: u = (t - a) / (b - a); u = u * u * (3 - 2 * u); return C(p) * (1 - u) + C(p2) * u, C(q) * (1 - u) + C(q2) * u
ST = [(r.uniform(0, W), r.uniform(0, H), r.uniform(1, 2.6), r.uniform(0, 6.28)) for _ in range(120)]
PT = [(r.uniform(4, 40) if r.uniform() < .5 else r.uniform(650, 716), r.uniform(0, H), r.randint(1, 3), r.uniform(6, 12), r.uniform(0, 6.28), r.choice([-1, 1])) for _ in range(30)]
def frame(f):
    t = f / FPS
    if K == 'o':
        v = 95 * t if t < 38.1 else 95 * 38.1 - 190 * (t - 38.1); a, b = sky(t); ng = float(np.clip(min((t - 24) / 4, (40.5 - t) / 2.5), 0, 1))
        n = .6 * np.roll(C1, int(v / G) % h2, 0) + .4 * np.roll(np.roll(C2, int(v * 1.5 / G) % h2, 0), 60, 1)
        x = a * (1 - yy) + b * yy; m = np.clip(n * .8 - .35, 0, 1)[..., None] * (.55 - .42 * ng); x = x * (1 - m) + (C([236, 240, 248]) * (1 - .4 * ng)) * m
        x = cv2.resize(np.broadcast_to(x, (h2, w2, 3)).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
        if ng > 0:
            for X, Y, z, p in ST: cv2.circle(x, (int(X * 8), int(((Y + v * .25) % H) * 8)), int(z * 8), tuple(float(c) for c in C([255, 246, 210]) * ng * (.55 + .45 * math.sin(3 * t + p)) + x[int((Y + v * .25) % H), int(X)] * (1 - ng)), -1, cv2.LINE_AA, 3)
    else:
        u = f / N; w = 2 * math.pi * u; n = .5 * np.roll(C1, int(u * w2), 1) + .5 * np.roll(C2, -int(u * w2), 1)
        x = C([70, 150, 150]) * (1 - yy) + C([96, 152, 62]) * yy; x = x + (np.clip(n, -1.5, 2) * 13)[..., None] * C([1.2, 1.1, .5]); x = cv2.resize(np.broadcast_to(x, (h2, w2, 3)).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
        for X, Y, k, z, p, sg in PT:
            y_ = (Y + k * u * H) % H; x_ = X + 14 * math.sin(2 * w + p); cv2.ellipse(x, (int(x_ * 8), int(y_ * 8)), (int(z * 8), int(z * 8 * (.35 + .35 * abs(math.cos(3 * w + p))))), math.degrees(sg * 2 * w + p), 0, 360, (255, 222, 60) if k == 1 else (255, 240, 150), -1, cv2.LINE_AA, 3)
    return np.clip(x, 0, 255).astype(np.uint8)
if len(sys.argv) > 2:                                     # 見本だけ
    ts = [float(v) for v in sys.argv[2].split(',')]; cv2.imwrite(D + 'bg_chk.jpg', cv2.resize(np.concatenate([frame(int(t * FPS)) for t in ts], 1), None, fx=.4, fy=.4)[..., ::-1]); sys.exit(0)
p = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '3', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'bg_0103.mp4'], stdin=subprocess.PIPE)
for f in range(N): p.stdin.write(frame(f).tobytes())
p.stdin.close(); p.wait(); print('ok', K)
