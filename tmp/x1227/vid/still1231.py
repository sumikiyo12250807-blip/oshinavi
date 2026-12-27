# 12/31 の止め絵：python still1231.py o|p 秒,秒,…（背景の動画ができるまで待ってから）
import os, subprocess, sys, time
K, T = sys.argv[1], sys.argv[2]; V = 'C:/Users/user/oshinavi/tmp/video/'; D = V + 'matome1231%s/' % K
import imageio_ffmpeg
for _ in range(50):
    try:
        if imageio_ffmpeg.count_frames_and_secs(D + 'bg_1231.mp4')[0] >= 720: break
    except Exception: pass
    time.sleep(2)
r = subprocess.run([sys.executable, '-X', 'utf8', V + 'render1231%s.py' % K, K, 'still'], env=dict(os.environ, STILL_TS=T), capture_output=True, text=True, encoding='utf-8', errors='replace')
print('rc', r.returncode, r.stderr[-1500:])
from PIL import Image
ts = [float(v) for v in T.split(',')]
sh = Image.new('RGB', (540 * len(ts), 960))
for i, t in enumerate(ts): sh.paste(Image.open(D + 'board_%05.1f.png' % t).convert('RGB').resize((540, 960), Image.LANCZOS), (540 * i, 0))
sh.save(D + 'still.jpg', quality=88)
