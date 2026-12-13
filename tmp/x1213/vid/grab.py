# -*- coding: utf-8 -*-
# 試し動画から時刻のコマを取り出して横に並べる：python grab.py <mp4> <out.png> t1 t2 ...
import sys, subprocess, os
from PIL import Image
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
src, out = sys.argv[1], sys.argv[2]
ims = []
for i, t in enumerate(sys.argv[3:]):
    p = out + '_%d.png' % i
    subprocess.run([FF, '-y', '-v', 'error', '-ss', t, '-i', src, '-frames:v', '1', p])
    im = Image.open(p).convert('RGB'); im.thumbnail((360, 640)); ims.append(im); os.remove(p)
sheet = Image.new('RGB', (sum(i.width for i in ims) + 10 * len(ims), max(i.height for i in ims)), (255, 255, 255))
x = 0
for i in ims:
    sheet.paste(i, (x, 0)); x += i.width + 10
sheet.save(out)
print(subprocess.run([FF, '-hide_banner', '-i', src], capture_output=True, text=True, errors='replace').stderr.split('Duration:')[1][:12] if 'Duration' in subprocess.run([FF, '-hide_banner', '-i', src], capture_output=True, text=True, errors='replace').stderr else 'no')
