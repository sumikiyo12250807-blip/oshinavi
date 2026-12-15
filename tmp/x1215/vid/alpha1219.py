import sys, numpy as np
from PIL import Image
for p in sys.argv[1:]:
    im = Image.open(p)
    a = np.asarray(im.convert('RGBA'))[:, :, 3]
    print(p.split('/')[-1], im.mode, im.size, '透明%.1f%%' % (100 * (a == 0).mean()), '半透明%.1f%%' % (100 * ((a > 0) & (a < 250)).mean()))
