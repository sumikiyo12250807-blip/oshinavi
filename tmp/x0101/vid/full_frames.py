# 試し動画から指定の秒の全体の絵を横に並べる：python full_frames.py <mp4> <out.jpg> 秒,秒,…
import subprocess, sys, io
from PIL import Image
try:
    import imageio_ffmpeg; F = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    import glob; F = (glob.glob('C:/Users/user/**/ffmpeg*.exe', recursive=True) or sys.exit('ffmpeg が見つからない'))[0]
im = []
for t in sys.argv[3].split(','):
    b = subprocess.run([F, '-v', 'error', '-ss', t, '-i', sys.argv[1], '-frames:v', '1', '-f', 'image2pipe', '-c:v', 'png', '-'], capture_output=True).stdout
    x = Image.open(io.BytesIO(b)).convert('RGB'); print(t, x.size); im.append(x.resize((480, int(x.height * 480 / x.width))))
o = Image.new('RGB', (490 * len(im), im[0].height))
for i, x in enumerate(im): o.paste(x, (490 * i, 0))
o.save(sys.argv[2], quality=88)
