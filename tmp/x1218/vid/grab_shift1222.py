# 書き出し直した2本から18秒のコマを並べる（130下がったかの確かめ）
import subprocess, imageio_ffmpeg
from PIL import Image
FF = imageio_ffmpeg.get_ffmpeg_exe()
D = 'C:/Users/user/Downloads/'
O = 'C:/Users/user/oshinavi/tmp/x1218/vid/'
ims = []
for k in ('owarai', 'jpop'):
    p = O + 'g_%s.png' % k
    subprocess.run([FF, '-y', '-v', 'error', '-ss', '18', '-i', D + 'oshinavi_1222_%s_matome.mp4' % k, '-frames:v', '1', p], check=True)
    ims.append(Image.open(p).convert('RGB').resize((540, 960)))
s = Image.new('RGB', (1100, 960), (20, 20, 30))
for i, im in enumerate(ims):
    s.paste(im, (i * 560, 0))
s.save(O + 'shift_check1222.jpg', quality=85)
print('ok')
