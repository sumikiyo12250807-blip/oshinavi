# -*- coding: utf-8 -*-
# 試し動画2本から、場面ごとに1コマずつ抜いて1枚に並べる（見せる前にあたしが見る）
import subprocess, json, io, imageio_ffmpeg
from PIL import Image
FF = imageio_ffmpeg.get_ffmpeg_exe()
X = 'C:/Users/user/oshinavi/tmp/x1221/vid/'
OUT = 'C:/Users/user/AppData/Local/Temp/claude/s/357093093519/scratchpad/'
c = json.load(io.open(X + 'chorus1225.json', encoding='utf-8'))
for k, n in (('o', 'owarai'), ('p', 'jpop')):
    ts = [t + 1.2 for t in c['stt_' + k]] + [c[k][0][0] + 3]
    ims = []
    for t in ts:
        f = OUT + 'f_%s_%05.1f.png' % (k, t)
        subprocess.run([FF, '-y', '-loglevel', 'error', '-ss', str(t), '-i', 'C:/Users/user/Downloads/trial_1225_%s.mp4' % n, '-frames:v', '1', f])
        ims.append(Image.open(f).convert('RGB'))
    w, h = ims[0].size
    sc = 220 / w
    tw, th = int(w * sc), int(h * sc)
    cols = 5
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * tw, rows * th), 'white')
    for i, im in enumerate(ims):
        sheet.paste(im.resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
    sheet.save(OUT + 'sheet_%s.jpg' % k, quality=80)
    print(k, len(ims), sheet.size)
