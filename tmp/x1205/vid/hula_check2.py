# -*- coding: utf-8 -*-
# 半透明が多い＝もやか、人の中が半透明かを見る
import io
from PIL import Image
import numpy as np
a = np.array(Image.open('C:/Users/user/oshinavi/tmp/video/matome1209p/hula5.png').convert('RGBA'))[:, :, 3].astype(int)
o = io.open('C:/Users/user/oshinavi/tmp/x1205/vid/hula_check2.txt', 'w', encoding='utf-8')
h = np.histogram(a, bins=[0, 1, 10, 50, 128, 200, 250, 255, 256])[0]
o.write('alpha の分布 0/1-9/10-49/50-127/128-199/200-249/250-254/255 = %s\n' % list(h))
# 人の真ん中（x200-300,y300-500）
o.write('人の中 %s\n' % np.percentile(a[300:500, 220:320], [5, 50, 95]))
o.write('人の間 x500-530 %s\n' % np.percentile(a[:, 500:530], [50, 95, 100]))
o.close()
