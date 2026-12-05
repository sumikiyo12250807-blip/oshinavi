# -*- coding: utf-8 -*-
# ダウンロードしたフラ5人の絵を tmp/video/matome1209p に写し、透明か・人ごとに切れるかを見る
import shutil, io
from PIL import Image
import numpy as np
src = 'C:/Users/user/Downloads/hula5_1205.png'
dst = 'C:/Users/user/oshinavi/tmp/video/matome1209p/hula5.png'
shutil.copy(src, dst)
im = Image.open(dst)
o = io.open('C:/Users/user/oshinavi/tmp/x1205/vid/hula_check.txt', 'w', encoding='utf-8')
o.write('%s %s\n' % (im.size, im.mode))
a = np.array(im.convert('RGBA'))[:, :, 3]
o.write('透明の割合 %.3f  半透明 %.4f\n' % ((a == 0).mean(), ((a > 0) & (a < 255)).mean()))
col = (a > 20).any(axis=0)
runs = []; st = None
for x, v in enumerate(col):
    if v and st is None: st = x
    if not v and st is not None:
        runs.append((st, x)); st = None
if st is not None: runs.append((st, len(col)))
runs = [r for r in runs if r[1] - r[0] > 30]
o.write('人のかたまり %d 個 %s\n' % (len(runs), runs))
for x0, x1 in runs:
    rows = np.where((a[:, x0:x1] > 20).any(axis=1))[0]
    o.write('  x%d-%d y%d-%d 上の端に接する=%s 下の端=%s\n' % (x0, x1, rows[0], rows[-1], rows[0] == 0, rows[-1] == a.shape[0] - 1))
o.close()
