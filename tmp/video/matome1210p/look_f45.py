# -*- coding: utf-8 -*-
# 右足（f4）・左足（f5）の絵を暗い地にのせて縦に並べる＋半透明の画素の割合（もや確かめ）
import numpy as np
from PIL import Image
DL = 'C:/Users/user/Downloads/'
outs = []
for f in ('showa_f4_1210', 'showa_f5_1210'):
    im = Image.open(DL + f + '.png').convert('RGBA')
    A = np.asarray(im)[:, :, 3]
    semi = ((A > 10) & (A < 245)).mean() * 100
    print(f, im.size, '透明 %.1f%%' % ((A <= 10).mean() * 100), '半透明 %.2f%%' % semi)
    bg = Image.new('RGBA', im.size, (20, 10, 30, 255))
    bg.alpha_composite(im)
    outs.append(bg.convert('RGB').resize((im.width // 2, im.height // 2)))
W = max(o.width for o in outs); H = sum(o.height for o in outs) + 10
c = Image.new('RGB', (W, H), (255, 255, 255))
y = 0
for o in outs:
    c.paste(o, (0, y)); y += o.height + 10
c.save('C:/Users/user/oshinavi/tmp/video/matome1210p/look_f45.png')
