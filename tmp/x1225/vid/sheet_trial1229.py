# 書き出した試し（trial.mp4）を、場面の変わり目は細かく・ほかは等間隔で並べて見る：sheet_trial1229.py o|p
import subprocess, sys
import imageio_ffmpeg
from PIL import Image, ImageDraw
k = sys.argv[1]
D = 'C:/Users/user/oshinavi/tmp/video/matome1229%s/' % k
cut = {'o': [31.4, 42.5], 'p': [29.5, 51.7]}[k]
T = [c + d for c in cut for d in (-.7, -.4, -.1, .2, .5, .8)] + [{'o': 61.9, 'p': 77.0}[k] + d for d in (0, .4, .7, 1.0, 1.8, 2.8)]
sh = Image.new('RGB', (6 * 300, 3 * 300))
for i, t in enumerate(T):
    r = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-v', 'error', '-ss', '%.2f' % t, '-i', D + 'trial.mp4', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True)
    if len(r.stdout) < 540 * 960 * 3:
        continue
    im = Image.frombytes('RGB', (540, 960), r.stdout[:540 * 960 * 3]).crop((30, 70, 510, 550)).resize((300, 300))
    ImageDraw.Draw(im).text((4, 4), '%.1f' % t, fill='white'); sh.paste(im, (300 * (i % 6), 300 * (i // 6)))
sh.save('C:/Users/user/oshinavi/tmp/x1225/vid/trial_%s.jpg' % k, quality=88)
