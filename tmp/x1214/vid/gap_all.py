# -*- coding: utf-8 -*-
# ジャズの姐さんのコマを全部 check_gap に通し、くっついている所（どの2人の間か）を x の位置で出す
import glob, subprocess, sys
import numpy as np
from PIL import Image
from scipy import ndimage
sys.stdout.reconfigure(encoding='utf-8')
for f in sorted(glob.glob('C:/Users/user/Downloads/jazz_1218_[0-9].png')):
    a = np.asarray(Image.open(f).convert('RGBA'))[:, :, 3] > 128
    lab, n = ndimage.label(a)
    sizes = ndimage.sum(a, lab, range(1, n + 1))
    big = [i + 1 for i, s in enumerate(sizes) if s > 8000]
    spans = []
    for i in big:
        ys, xs = np.where(lab == i)
        spans.append((xs.min(), xs.max(), int(sizes[i - 1])))
    spans.sort()
    print(f.rsplit('/', 1)[1], 'かたまり', len(big), ' '.join('%d-%d' % (x0, x1) for x0, x1, _ in spans))
