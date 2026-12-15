# 試し動画から決めた秒の絵を抜いて横に並べる：python peek1219.py o|p 0.3,20,50,82
import sys, subprocess, imageio_ffmpeg
from PIL import Image
k = sys.argv[1]
ts = [float(x) for x in sys.argv[2].split(',')]
D = 'C:/Users/user/oshinavi/tmp/video/matome1219%s/' % k
ff = imageio_ffmpeg.get_ffmpeg_exe()
ims = []
for i, t in enumerate(ts):
    p = D + 'peek_%d.png' % i
    src = sys.argv[3] if len(sys.argv) > 3 else D + 'trial.mp4'      # 3つ目に本番の動画を渡せる
    subprocess.run([ff, '-y', '-loglevel', 'error', '-ss', str(t), '-i', src, '-frames:v', '1', '-vf', 'scale=540:960', p], check=True)
    ims.append(Image.open(p).convert('RGB'))
w, h = ims[0].size
S = Image.new('RGB', (w * len(ims), h))
for i, im in enumerate(ims):
    S.paste(im, (i * w, 0))
S.save(D + 'peek.png')
print('ok', w, h)
