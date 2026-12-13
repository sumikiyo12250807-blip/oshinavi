# -*- coding: utf-8 -*-
# 届いた絵の透明（半透明の割合）と人数・すき間を見る：python chk_img.py <png> <人数>
import sys, subprocess
from PIL import Image
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
p, n = sys.argv[1], sys.argv[2]
a = np.array(Image.open(p).convert('RGBA'))[:, :, 3]
print('size', a.shape, '透明', round((a == 0).mean() * 100, 1), '% 半透明', round(((a > 0) & (a < 250)).mean() * 100, 2), '%')
r = subprocess.run([sys.executable, 'C:/Users/user/oshinavi/tmp/video/matome1206p/check_gap.py', p, n], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.stdout[-1500:], r.stderr[-500:])
