# -*- coding: utf-8 -*-
# J-POP の描き直し24枚（12/25 夜・すちこ「これが姐さんだわ」の顔）を pics/ の p_sNN_q|q2|q3 に置きかえる。色は足さない。前の絵は Downloads にそのまま残っている
import os
from PIL import Image, ImageDraw
D = 'C:/Users/user/Downloads/tori_jpop_1229_'
O = 'C:/Users/user/oshinavi/tmp/x1225/vid/pics/'
N = {'s%02d' % i: ('r', 'r2', 'r3') for i in range(1, 9)}
N['s03'] = ('r', 'rb2', 'rb3')
N['s07'] = ('rg', 'r2', 'r3')
W, H = 640, 427
S = Image.new('RGB', (W * 3, H * 8), 'white')
for r, (s, t) in enumerate(N.items()):
    for c, (a, b) in enumerate(zip(t, ('q', 'q2', 'q3'))):
        im = Image.open('%s%s_%s.png' % (D, s, a)).convert('RGB')
        assert im.size == (1248, 832), (s, a, im.size)
        im.save('%sp_%s_%s.png' % (O, s, b))
        S.paste(im.resize((W, H), Image.LANCZOS), (c * W, r * H))
        ImageDraw.Draw(S).text((c * W + 6, r * H + 6), s + '_' + a, fill='red')
S.crop((0, 0, W * 3, H * 4)).save('C:/Users/user/oshinavi/tmp/x1225/vid/r24_a.jpg', quality=88)
S.crop((0, H * 4, W * 3, H * 8)).save('C:/Users/user/oshinavi/tmp/x1225/vid/r24_b.jpg', quality=88)
print(len(os.listdir(O)))
