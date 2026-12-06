# -*- coding: utf-8 -*-
# 試し動画の決めた時刻のコマを、舞台の部分だけ切って横に並べる（引数: フォルダ 開始秒 間隔 枚数）
import sys, subprocess, io
import imageio_ffmpeg
from PIL import Image
D = 'C:/Users/user/oshinavi/tmp/video/' + sys.argv[1] + '/'
t0, dt, n = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
ff = imageio_ffmpeg.get_ffmpeg_exe()
ims = []
for i in range(n):
    t = t0 + dt * i
    p = subprocess.run([ff, '-ss', '%.3f' % t, '-i', D + 'trial.mp4', '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True)
    im = Image.open(io.BytesIO(p.stdout)).convert('RGB')
    im = im.crop((0, 0, im.width, int(im.height * 0.38)))
    ims.append(im)
W = sum(i.width for i in ims) + 4 * (n - 1)
out = Image.new('RGB', (W, ims[0].height), (255, 255, 255))
x = 0
for i in ims:
    out.paste(i, (x, 0)); x += i.width + 4
out.save(D + 'peek_t.png')
print(out.size)
