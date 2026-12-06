# -*- coding: utf-8 -*-
# 試し動画から 8 コマを抜いて横に並べる（引数: フォルダ名）
import sys, subprocess, io, os
import imageio_ffmpeg
from PIL import Image
D = 'C:/Users/user/oshinavi/tmp/video/' + sys.argv[1] + '/'
src = D + 'trial.mp4'
ff = imageio_ffmpeg.get_ffmpeg_exe()
r = subprocess.run([ff, '-i', src], capture_output=True, text=True, encoding='utf-8', errors='replace')
import re
m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', r.stderr)
dur = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
ts = [dur * (i + 0.5) / 8 for i in range(8)]
ims = []
for t in ts:
    p = subprocess.run([ff, '-ss', '%.2f' % t, '-i', src, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True)
    im = Image.open(io.BytesIO(p.stdout)).convert('RGB')
    im = im.resize((im.width * 360 // im.height * 1, 360)) if False else im.resize((int(im.width * 640 / im.height), 640))
    ims.append(im)
W = sum(i.width for i in ims) + 6 * 7
out = Image.new('RGB', (W, 640), (255, 255, 255))
x = 0
for i in ims:
    out.paste(i, (x, 0))
    x += i.width + 6
out.save(D + 'peek.png')
print('dur %.1f' % dur, ['%.1f' % t for t in ts])
