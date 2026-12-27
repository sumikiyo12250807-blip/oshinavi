# 動きの確かめ：python motion1231.py o|p 秒,秒,… ＝その時刻から0.2秒おきに6コマ（舞台の所だけ）を横に並べる
import subprocess, sys, imageio_ffmpeg
from PIL import Image
K, T = sys.argv[1], [float(v) for v in sys.argv[2].split(',')]; D = 'C:/Users/user/oshinavi/tmp/video/matome1231%s/' % K
R = []
for i, t in enumerate(T):
    f = D + 'mo%d.png' % i
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-v', 'error', '-ss', str(t), '-i', D + 'trial.mp4', '-vf', 'fps=5,crop=540:360:0:65,scale=420:-2,tile=6x1', '-frames:v', '1', f], check=True); R.append(Image.open(f).convert('RGB'))
s = Image.new('RGB', (R[0].width, sum(r.height for r in R))); y = 0
for r in R: s.paste(r, (0, y)); y += r.height
s.save(D + 'motion.jpg', quality=88)
