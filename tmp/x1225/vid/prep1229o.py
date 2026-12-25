# -*- coding: utf-8 -*-
# お笑い「こたつの海」の描き直しを pics/ の o_sNN_q|q2|q3 に置きかえる（12/25 夜・見本に OK）。s05 は前の絵のまま
import os
from PIL import Image, ImageDraw
D = 'C:/Users/user/Downloads/kotatsu_owarai_1229_'
O = 'C:/Users/user/oshinavi/tmp/x1225/vid/pics/'
N = {'s%02d' % i: ('a', 'b', 'c') for i in range(1, 9) if i != 5}
N['s04'] = ('a2', 'b', 'c')
W, H = 640, 427
S = Image.new('RGB', (W * 3, H * 7), 'white')
for r, (s, t) in enumerate(N.items()):
    for c, (a, b) in enumerate(zip(t, ('q', 'q2', 'q3'))):
        im = Image.open('%s%s_%s.png' % (D, s, a)).convert('RGB')
        assert im.size == (1248, 832), (s, a, im.size)
        im.save('%so_%s_%s.png' % (O, s, b))
        S.paste(im.resize((W, H), Image.LANCZOS), (c * W, r * H))
        ImageDraw.Draw(S).text((c * W + 6, r * H + 6), s + '_' + a, fill='white')
S.crop((0, 0, W * 3, H * 4)).save('C:/Users/user/oshinavi/tmp/x1225/vid/o21_a.jpg', quality=88)
S.crop((0, H * 4, W * 3, H * 7)).save('C:/Users/user/oshinavi/tmp/x1225/vid/o21_b.jpg', quality=88)
print(len(os.listdir(O)))
