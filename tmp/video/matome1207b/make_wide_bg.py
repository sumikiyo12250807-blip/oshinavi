# -*- coding: utf-8 -*-
# 12/4 すちこ「背景は遠くから上から見た感じがいいからアップにしないでね」
# ＝夜景の動画を切り詰めず横幅いっぱいに全体を見せ、上下はぼかした同じ夜景で埋め、境目はなだらかに溶かした縦の背景 bg_wide.mp4 を作る
import subprocess, sys
import numpy as np, imageio_ffmpeg
from PIL import Image
sys.stdout.reconfigure(encoding='utf-8')
FF = imageio_ffmpeg.get_ffmpeg_exe()
D = 'C:/Users/user/oshinavi/tmp/video/matome1207b/'
W, H, BH, Y, FADE = 1080, 1920, 608, 110, 120  # 夜景は舞台（足もと y=680）の後ろ＝屋上から見下ろす形・下は歌詞と字幕の暗いぼかし
m = np.full((BH, W), 255, np.float32)
for i in range(FADE):
    v = 255 * (i / FADE) ** 1.5
    m[i, :] = np.minimum(m[i, :], v); m[BH - 1 - i, :] = np.minimum(m[BH - 1 - i, :], v)
Image.fromarray(m.astype(np.uint8), 'L').save(D + 'wide_mask.png')
F = ('[0:v]split[a][c];[a]scale=-2:%d,crop=%d:%d,boxblur=24:2,eq=brightness=-0.18[bb];'
     '[c]scale=%d:%d,format=rgba[fg];[1:v]format=gray,scale=%d:%d[m];[fg][m]alphamerge[fga];'
     '[bb][fga]overlay=0:%d:shortest=1,format=yuv420p[v]' % (H, W, H, W, BH, W, BH, Y))
r = subprocess.run([FF, '-y', '-v', 'error', '-i', D + 'bg_18362.mp4', '-loop', '1', '-i', D + 'wide_mask.png',
                    '-filter_complex', F, '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', D + 'bg_wide.mp4'],
                   capture_output=True, text=True, encoding='utf-8', errors='replace')
print('rc', r.returncode, r.stderr[-300:])
subprocess.run([FF, '-y', '-v', 'error', '-ss', '4', '-i', D + 'bg_wide.mp4', '-frames:v', '1', D + 'wide_bg.png'])
bg = Image.open(D + 'wide_bg.png').convert('RGBA')
im = Image.open('C:/Users/user/Downloads/blues_1207_1.png').convert('RGBA')
im = im.crop(im.getbbox()); im = im.resize((940, int(im.height * 940 / im.width)))
bg.alpha_composite(im, (20, 690 - im.height))
bg.convert('RGB').save(D + 'page/wide.jpg', quality=85)
print('ok')
