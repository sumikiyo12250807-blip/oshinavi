# -*- coding: utf-8 -*-
# 本番のお笑い動画を2.9秒おきに抜いて1枚に並べる（長さ・大きさ・音も出す）
import subprocess, imageio_ffmpeg, os
from PIL import Image
D = 'C:/Users/user/Downloads/oshinavi_1229_owarai_matome'
FF = imageio_ffmpeg.get_ffmpeg_exe()
for f in (D + '.mp4', D + '_x.mp4'):
    n, sec = imageio_ffmpeg.count_frames_and_secs(f)
    a = subprocess.run([FF, '-i', f], capture_output=True, text=True, encoding='utf-8', errors='replace').stderr
    print(f, '%.1f秒' % sec, n, 'コマ', '%.1fMB' % (os.path.getsize(f) / 1e6), '音', 'Audio:' in a, [l.strip()[:110] for l in a.splitlines() if 'Video:' in l])
raw = subprocess.run([FF, '-v', 'error', '-i', D + '.mp4', '-vf', 'fps=1/2.72,scale=270:480', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
k = len(raw) // (270 * 480 * 3)
o = Image.new('RGB', (270 * 8, 480 * ((k + 7) // 8)))
for i in range(k):
    o.paste(Image.frombytes('RGB', (270, 480), raw[i * 388800:(i + 1) * 388800]), (i % 8 * 270, i // 8 * 480))
o.save('C:/Users/user/oshinavi/tmp/video/matome1229o/peek_full.png')
print('並べた', k)
