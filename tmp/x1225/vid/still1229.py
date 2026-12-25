# 止め絵を出して1枚に並べる：still1229.py o|p 秒,秒,…  → tmp/x1225/vid/still_<k>.jpg
import os, subprocess, sys
from PIL import Image
k, ts = sys.argv[1], sys.argv[2]
V = 'C:/Users/user/oshinavi/tmp/video/'
r = subprocess.run([sys.executable, '-X', 'utf8', V + 'render1229.py', k, 'still'], env=dict(os.environ, STILL_TS=ts), capture_output=True, text=True, encoding='utf-8')
print(r.returncode, r.stderr[-1500:])
L = [float(v) for v in ts.split(',')]
sh = Image.new('RGB', (480 * 5, 853 * ((len(L) + 4) // 5)))
for i, t in enumerate(L):
    sh.paste(Image.open(V + 'matome1229%s/board_%05.1f.png' % (k, t)).resize((480, 853)), (480 * (i % 5), 853 * (i // 5)))
sh.save('C:/Users/user/oshinavi/tmp/x1225/vid/still_%s.jpg' % k, quality=88)
