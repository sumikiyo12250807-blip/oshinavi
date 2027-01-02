# 1/4 の背景（720x1280・24秒でつなぎ目なし）o＝冬の青空にふる雪／p＝星のまたたく紺の夜空と、ゆっくりゆれるオーロラ
import math, os, subprocess, sys
import numpy as np, cv2, imageio_ffmpeg
cv2.setNumThreads(2)
K = sys.argv[1]; D = 'C:/Users/user/oshinavi/tmp/video/matome0106%s/' % K; os.makedirs(D, exist_ok=True); W, H, FPS = 720, 1280, 30; N = FPS * 24; w2, h2 = W // 2, H // 2; C = np.float32
r = np.random.RandomState(16); yy = np.linspace(0, 1, h2, dtype=np.float32)[:, None, None]; xx = np.linspace(0, 1, w2, dtype=np.float32)[None]
def noise(sx, sy, p):
    n = r.normal(size=(h2, w2)); fy, fx = np.fft.fftfreq(h2)[:, None], np.fft.fftfreq(w2)[None]
    g = np.fft.ifft2(np.fft.fft2(n) / (.006 + np.hypot(fx * sx, fy * sy)) ** p).real; return ((g - g.mean()) / g.std()).astype(np.float32)
C1, C2 = noise(.8, 1.4, 2.4), noise(.8, 1.2, 2.2)
SN = [(r.uniform(0, W), r.uniform(0, H), int(r.randint(2, 5)), r.uniform(2, 6.5), r.uniform(0, 6.28), int(r.randint(1, 3))) for _ in range(110)]
ST = [(r.uniform(0, W), r.uniform(0, H), r.uniform(1, 2.9), r.uniform(0, 6.28), int(r.randint(3, 11))) for _ in range(170)]
PE = [(r.uniform(0, W), r.uniform(0, H), r.uniform(7, 16), r.uniform(0, 6.28), int(r.randint(1, 3)), int(r.randint(0, 3))) for _ in range(54)]
BK = [(r.uniform(0, W), r.uniform(H * .45, H), r.uniform(14, 46), r.uniform(0, 6.28), int(r.randint(1, 5)), int(r.randint(0, 3))) for _ in range(46)]
def frame(f):
    u = f / N; w = 2 * math.pi * u
    if K == 'o':                                          # 若草の春の光に、梅の花びら
        x = C([72, 190, 214]) * (1 - yy) + C([10, 62, 128]) * yy; n = .55 * np.roll(C1, int(u * w2), 1) + .45 * np.roll(C2, int(2 * u * w2), 1); x = x + (np.clip(n, -1.5, 2) * 10)[..., None] * C([.7, 1, 1])
    else:                                                 # 紫の雪の夜と、遠くの町の灯り
        x = C([46, 26, 84]) * (1 - yy) + C([128, 62, 120]) * yy; n = .5 * np.roll(C1, int(u * w2), 1) + .5 * np.roll(C2, int(u * w2), 1); x = x + (np.clip(n, -1.5, 2) * 7)[..., None] * C([1, .8, 1.2])
    x = cv2.resize(np.broadcast_to(x, (h2, w2, 3)).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
    if K == 'o':
        q = np.arange(W)[None, :] - np.arange(H)[:, None] * .35                                     # 上からさす光のすじ
        b = sum(np.exp(-(((q - X0 - 46 * math.sin(k_ * w + X0)) % 900 - 450) / s_) ** 2) * a_ for X0, k_, s_, a_ in ((60, 1, 46, 20), (330, 2, 30, 14), (560, 1, 60, 16)))
        x = x + (b * np.linspace(1, .1, H)[:, None])[..., None].astype(np.float32)
        for X, Y, z, p, k, c in PE:                                                                 # のぼる泡
            X_, Y_ = X + 24 * math.sin(2 * k * w + p), (Y - k * u * H) % H; o = (int(X_ * 8), int(Y_ * 8)); cv2.circle(x, o, int(z * 8), (190, 240, 250), 2, cv2.LINE_AA, 3); cv2.circle(x, (int((X_ - z * .38) * 8), int((Y_ - z * .38) * 8)), int(z * .2 * 8), (250, 255, 255), -1, cv2.LINE_AA, 3)
    else:
        g = np.zeros((h2, w2, 3), np.float32)
        for X, Y, z, p, k, c in BK: cv2.circle(g, (int(X / 2), int(Y / 2)), int(z / 2), tuple(float(v) * (.24 + .16 * math.sin(k * w + p)) for v in ((255, 190, 90), (255, 150, 120), (255, 224, 150))[c]), -1, cv2.LINE_AA)
        x = x + cv2.resize(cv2.GaussianBlur(g, (0, 0), 1.6), (W, H))
        for X, Y, k, z, p, q in SN: cv2.circle(x, (int((X + 22 * math.sin(q * w + p)) * 8), int(((Y + k * u * H) % H) * 8)), int(z * 8), (250, 246, 255), -1, cv2.LINE_AA, 3)
    return np.clip(x, 0, 255).astype(np.uint8)
p = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '3', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'bg_0106.mp4'], stdin=subprocess.PIPE)
for f in range(N): p.stdin.write(frame(f).tobytes())
p.stdin.close(); p.wait(); cv2.imwrite(D + 'bg_chk.jpg', cv2.resize(np.concatenate([frame(0), frame(N // 2)], 1), None, fx=.4, fy=.4)[..., ::-1]); print('ok', K, p.returncode)
