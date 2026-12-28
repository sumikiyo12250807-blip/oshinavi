# 1/1 の止め絵：python still0101.py o|p 秒,秒,…（切ったあとの秒）→ matome0101?/still.jpg
import os, subprocess, sys
from PIL import Image
K, T = sys.argv[1], sys.argv[2]; V = 'C:/Users/user/oshinavi/tmp/video/'; D = V + 'matome0101%s/' % K
r = subprocess.run([sys.executable, '-X', 'utf8', V + 'render0101%s.py' % K, K, 'still'], env=dict(os.environ, STILL_TS=T), capture_output=True, text=True, encoding='utf-8', errors='replace')
print('rc', r.returncode, r.stderr[-1500:])
ts = [float(v) for v in T.split(',')]; sh = Image.new('RGB', (540 * len(ts), 960))
for i, t in enumerate(ts): sh.paste(Image.open(D + 'board_%05.1f.png' % t).convert('RGB').resize((540, 960), Image.LANCZOS), (540 * i, 0))
sh.save(D + 'still.jpg', quality=88); print(open(D + 'render0101.txt', encoding='utf-8').read())
