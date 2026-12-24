# -*- coding: utf-8 -*-
# 試し動画から 2.9秒おきに24コマ抜いて1枚に並べる（長さも出す）
import subprocess, imageio_ffmpeg, sys
from PIL import Image, ImageDraw
V = 'C:/Users/user/oshinavi/tmp/video/matome1228o/'
n, sec = imageio_ffmpeg.count_frames_and_secs(V + 'trial.mp4')
FF = imageio_ffmpeg.get_ffmpeg_exe()
raw = subprocess.run([FF, '-v', 'error', '-i', V + 'trial.mp4', '-vf', 'fps=1/2.9,scale=270:480', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
k = len(raw) // (270 * 480 * 3)
o = Image.new('RGB', (270 * 8, 480 * ((k + 7) // 8)))
for i in range(k):
    im = Image.frombytes('RGB', (270, 480), raw[i * 270 * 480 * 3:(i + 1) * 270 * 480 * 3])
    ImageDraw.Draw(im).text((6, 460), '%.1f' % (i * 2.9 + 1.45), fill=(255, 255, 0))
    o.paste(im, (i % 8 * 270, i // 8 * 480))
o.save(V + 'peek_all.png')
a = subprocess.run([FF, '-i', V + 'trial.mp4'], capture_output=True, text=True, encoding='utf-8', errors='replace').stderr
print('秒 %.1f コマ %d 並べた %d 音 %s' % (sec, n, k, 'Audio:' in a))
