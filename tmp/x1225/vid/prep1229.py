# -*- coding: utf-8 -*-
# 12/29 の絵の下ごしらえ：J-POP のあごの先にだけ薄い水色をぼかして足す（肌の色の所だけ）・s01 の白いふちを切る → tmp/x1225/vid/pics/
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
D = 'C:/Users/user/Downloads/'; O = 'C:/Users/user/oshinavi/tmp/x1225/vid/pics/'
os.makedirs(O, exist_ok=True)
CH = {'s02n': (872, 398, 17), 's04': (402, 349, 13), 's05': (407, 364, 12), 's06': (823, 345, 12), 's07': (703, 532, 32), 's08': (655, 441, 12)}
W = 300
sh = Image.new('RGB', (W * 3, W * len(CH)), 'white')
for s in ('s01', 's02n', 's03', 's04', 's05', 's06', 's07', 's08'):
    for c, k in enumerate(('q', 'q2', 'q3')):
        im = Image.open('%stori_jpop_1229_%s_%s.png' % (D, s, k)).convert('RGB')
        if s == 's01':
            im = im.crop((48, 32, 1200, 800)).resize((1248, 832), Image.LANCZOS)
        if s in CH:
            x, y, r = CH[s]
            m = Image.new('L', im.size, 0)
            ImageDraw.Draw(m).ellipse((x - r * 1.35, y - r * .75, x + r * 1.35, y + r * .75), fill=255)
            m = np.asarray(m.filter(ImageFilter.GaussianBlur(r * .45)), float) / 255
            a = np.asarray(im, float)
            R, G, B = a[..., 0], a[..., 1], a[..., 2]
            skin = np.clip((R - 170) / 30, 0, 1) * np.clip((R - B - 8) / 14, 0, 1) * np.clip((G - 135) / 25, 0, 1)
            skin = np.asarray(Image.fromarray((skin * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)), float) / 255
            w = (m * skin * .62)[..., None]
            lum = (a.mean(2, keepdims=True) / 225)
            im = Image.fromarray(np.clip(a * (1 - w) + np.array([168, 214, 236.]) * lum * w, 0, 255).astype('uint8'))
            z = r * 5
            sh.paste(im.crop((x - z, y - z, x + z, y + z)).resize((W, W)), (W * c, W * list(CH).index(s)))
        im.save('%sp_%s_%s.png' % (O, s.replace('n', ''), k))
for s in ('s01', 's02', 's03', 's04', 's05n', 's06', 's07', 's08'):
    for k in ('q', 'q2', 'q3'):
        Image.open('%skotatsu_owarai_1229_%s_%s.png' % (D, s, k)).convert('RGB').save('%so_%s_%s.png' % (O, s.replace('n', ''), k))
sh.save('C:/Users/user/oshinavi/tmp/x1225/vid/chin1229.jpg', quality=92)
print(len(os.listdir(O)))
