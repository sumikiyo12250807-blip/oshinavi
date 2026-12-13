# -*- coding: utf-8 -*-
# ジャズの姐さんの絵の透明の具合（半透明の割合）と、ジャズクラブの背景に重ねた見本 → tmp/x1214/vid/look_jazz_<n>.png
import sys
import numpy as np
from PIL import Image
n = sys.argv[1]
g = Image.open('C:/Users/user/Downloads/jazz_1218_%s.png' % n).convert('RGBA')
a = np.asarray(g)[:, :, 3]
semi = ((a > 10) & (a < 200)).sum() / max(1, (a > 10).sum())
print('透明 %.1f%%・半透明 %.1f%%' % ((a <= 10).mean() * 100, semi * 100))
bg = Image.open('C:/Users/user/oshinavi/tmp/video/matome1218p/jazz_f030.png').convert('RGBA').resize((1080, 1920))
bb = g.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()
c = g.crop(bb)
s = min(980 / c.width, 430 / c.height)
c = c.resize((int(c.width * s), int(c.height * s)))
bg.alpha_composite(c, ((1080 - c.width) // 2, 675 - c.height))
bg.crop((0, 0, 1080, 1000)).convert('RGB').save('C:/Users/user/oshinavi/tmp/x1214/vid/look_jazz_%s.png' % n)
