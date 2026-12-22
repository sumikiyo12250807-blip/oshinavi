# -*- coding: utf-8 -*-
# 試し動画から決めた秒のコマを抜いて横に並べる（動きの確かめ）＝ python peek1226.py o|p 秒,秒,…
import subprocess, sys, io
from PIL import Image
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
k = sys.argv[1]
ts = [float(x) for x in sys.argv[2].split(',')]
D = 'C:/Users/user/oshinavi/tmp/video/matome1226%s/' % k
ims = []
for t in ts:
    out = D + 'peek_%.2f.png' % t
    subprocess.run([FF, '-y', '-v', 'error', '-ss', str(t), '-i', D + 'trial.mp4', '-frames:v', '1', out])
    im = Image.open(out); ims.append(im.resize((im.width // 3, im.height // 3)))
W = sum(i.width for i in ims)
tile = Image.new('RGB', (W, ims[0].height))
x = 0
for i in ims:
    tile.paste(i, (x, 0)); x += i.width
tile.save(D + 'peek.png')
print(D + 'peek.png')
