# -*- coding: utf-8 -*-
# 12/8 J-POP：トナカイのそりに乗ったサンタの姐さん（1枚）を切り詰めて poses/sleigh.png へ・もやの割合と緑の背景に置いた見本
import numpy as np
from PIL import Image
D = 'C:/Users/user/oshinavi/tmp/video/matome1208p/'
im = Image.open('C:/Users/user/Downloads/sleigh_1208.png').convert('RGBA')
a = np.asarray(im)[:, :, 3]
print('size', im.size, '透明', round((a == 0).mean() * 100, 1), '% 半透明(1-199)', round(((a > 0) & (a < 200)).mean() * 100, 2), '%')
bb = Image.fromarray((a > 40).astype(np.uint8) * 255).getbbox()
im = im.crop((max(0, bb[0] - 6), max(0, bb[1] - 6), min(im.width, bb[2] + 6), min(im.height, bb[3] + 6)))
im.save(D + 'poses/sleigh.png')
bg = Image.new('RGBA', im.size, (30, 90, 60, 255))
bg.alpha_composite(im)
bg.convert('RGB').save(D + 'sleigh_on_bg.jpg')
print('crop', im.size)
