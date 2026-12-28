# 1/1 の背景（24秒でつなぎ目なし・720x1280）o＝紺地に金の青海波と舞う金箔／p＝夜明け前から朝焼けの空と海・きらめき
import math, subprocess, sys
import numpy as np, cv2, imageio_ffmpeg
from PIL import Image, ImageDraw
cv2.setNumThreads(2)
K = sys.argv[1]; D = 'C:/Users/user/oshinavi/tmp/video/matome0101%s/' % K; W, H, FPS = 720, 1280, 30; N = FPS * 24
r = np.random.RandomState(7); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
if K == 'o':
    S = 2; g = Image.new('RGB', (W * S, H * S), (20, 30, 84)); d = ImageDraw.Draw(g); R = 60 * S
    for j in range(0, H * S // (R // 2) + 3):
        for i in range(-1, W * S // (2 * R) + 2):
            x = i * 2 * R + (R if j % 2 else 0); y = j * R // 2
            for q, c in ((1, (24, 36, 96)), (.97, (92, 86, 100)), (.92, (24, 36, 96)), (.68, (72, 72, 100)), (.64, (24, 36, 96)), (.38, (72, 72, 100)), (.34, (24, 36, 96))): d.ellipse((x - R * q, y - R * q, x + R * q, y + R * q), fill=c)
    base = np.asarray(g.resize((W, H), Image.LANCZOS), np.float32) * (1.1 - .45 * np.abs(yy / H - .4))[..., None]
else:
    st = [(20, 30, 90), (58, 60, 140), (196, 104, 130), (250, 168, 104), (30, 120, 150), (12, 62, 110)]; at = [0, .2, .42, .52, .56, 1]
    base = np.stack([np.interp(yy / H, at, [c[i] for c in st]) for i in range(3)], 2).astype(np.float32) * .82
n = 90; P = [(r.uniform(0, W), r.uniform(0, H), r.randint(1, 4), r.uniform(2, 7), r.uniform(0, 6.28), r.choice([-1, 1])) for _ in range(n)]
def frame(f):
    u = f / N; w = 2 * math.pi * u
    x = base * (1 + .05 * math.sin(w))
    if K == 'p':
        s = np.sin(yy / 9 + 1.6 * np.sin(xx / 70 + 2 * w) - 4 * w) * np.sin(xx / 53 + 3 * w + yy / 41); x = x + (np.clip(s - .55, 0, 1) * np.clip((yy / H - .56) * 12, 0, 1))[..., None] * np.float32([170, 130, 90])
    g = np.zeros((H, W), np.float32)
    for X, Y, k, z, p, sg in P:
        if K == 'o':
            y_ = (Y + k * u * H) % H; x_ = X + 18 * math.sin(2 * w + p); a = sg * 2 * w + p; q = abs(math.cos(3 * w + p)) * .8 + .2
            cv2.fillConvexPoly(g, np.array([((x_ + z * (math.cos(a) * i - q * math.sin(a) * j)) * 8, (y_ + z * (math.sin(a) * i + q * math.cos(a) * j)) * 8) for i, j in ((1, 1), (1, -1), (-1, -1), (-1, 1))], np.int32), .75, cv2.LINE_AA, 3)
        elif Y < H * .4: cv2.circle(g, (int(X * 8), int(Y * 8)), int(z * 3), .35 + .35 * math.sin(k * 2 * w + p), -1, cv2.LINE_AA, 3)
    x = x * (1 - g[..., None]) + np.float32([244, 196, 92] if K == 'o' else [255, 246, 220]) * g[..., None]
    return np.clip(x, 0, 255).astype(np.uint8)
p = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '3', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'bg_0101.mp4'], stdin=subprocess.PIPE)
for f in range(N): p.stdin.write(frame(f).tobytes())
p.stdin.close(); p.wait(); print('ok', K)
